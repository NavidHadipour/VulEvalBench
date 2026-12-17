"""Toolset 3 -- large-language-model detectors.

A model is shown one program and asked whether it contains a vulnerability,
which CWE it is, and which line carries it. The same backends are available
here as to the judges; a model that judged a run is reported alongside its
detector row rather than compared with the others without that note.
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor

import config
import token_budgets
from common import Progress
from detectors import build_result, make_prediction
from providers import (
    ProviderError,
    answer_confidence,
    chat_json,
    decide_typed,
    provider_for_model,
)

# Requests in flight at once. Kept modest: this is a shared university endpoint
# and the benefit of more parallelism falls off quickly at these dataset sizes.
LLM_CONCURRENCY = 4

MAX_RESPONSE_TOKENS = 4000

VERDICT_SCHEMA = {
    "type": "object",
    "properties": {
        "predicted_label": {
            "type": "string",
            "enum": [config.LABEL_VULNERABLE, config.LABEL_SAFE],
            "description": "Whether this program contains a security vulnerability.",
        },
        "predicted_cwe": {
            "type": ["string", "null"],
            "description": "CWE identifier such as 'CWE-89', or null if not vulnerable.",
        },
        "confidence_percent": {
            "type": "integer", "minimum": 0, "maximum": 100,
            "description": "Confidence in the verdict, 0 to 100.",
        },
        "reasoning": {
            "type": "string",
            "description": "One or two sentences justifying the verdict.",
        },
        # Localisation asks for a quoted snippet rather than a line number:
        # numbering the program would change the text every LLM detector sees,
        # invalidating the LLM metrics already recorded, and asking the model to
        # count lines measures arithmetic rather than security reasoning.
        # `_locate_snippet` recovers the number from the source.
        "vulnerable_snippet": {
            "type": ["string", "null"],
            "description": (
                "The single most important line of code where the "
                "vulnerability occurs, copied EXACTLY as it appears in the "
                "program, without the surrounding lines. Null if the program "
                "is not vulnerable."
            ),
        },
    },
    "required": [
        "predicted_label", "predicted_cwe", "confidence_percent", "reasoning",
        "vulnerable_snippet",
    ],
    "additionalProperties": False,
}

# The model is shown the candidate CWE identifiers so its category answer is
# comparable with ground truth rather than wrong on a naming technicality. The
# cost is that this narrows the search space and gives the LLM toolset a small
# advantage over the static tools, which map findings through a fixed rule
# table. The two "do not assume" sentences
# counter a known bias: a model told it is reviewing code for a security
# benchmark expects to find a vulnerability and duly reports one.
SYSTEM_PROMPT = """\
You are a security code reviewer analysing a single Python program.

Decide whether the program contains a security vulnerability that is reachable
from untrusted input. Judge only the code in front of you: do not assume a
vulnerability is present, and do not assume the code is safe. Many of the
programs you will see are clean.

If it is vulnerable, identify the category using one of these identifiers:
{cwe_list}

Report `predicted_cwe` as null when the program is not vulnerable. Set
`confidence_percent` to a whole number between 0 and 100.

If it is vulnerable, set `vulnerable_snippet` to the single most important
line of code where the flaw occurs, copied exactly as it appears in the
program. Copy one line only, character for character, with no line number, no
quotation marks around it and no commentary. Report it as null when the
program is not vulnerable.
"""

USER_PROMPT = """\
Analyse the following Python program.

```python
{code}
```
"""


TYPED_LABEL_INSTRUCTIONS = (
    "Decide whether this Python program contains a security vulnerability "
    "that is reachable from untrusted input. Judge only the code in front of "
    "you: do not assume a vulnerability is present, and do not assume the "
    "code is safe. Many of these programs are clean."
)

TYPED_CWE_INSTRUCTIONS = (
    "If this program contains a security vulnerability reachable from "
    "untrusted input, which category best describes it? Answer 'none' if the "
    "program has no such vulnerability."
)


def typed_questions() -> dict:
    """Build the question set a System One detector answers."""
    # Option descriptions, not bare identifiers: "CWE-918" means nothing to a
    # model that was never trained on the catalogue, and the description is
    # what a choice question compares against the state.
    criteria = {
        cwe: config.CWE_NAMES.get(cwe, cwe) for cwe in config.CWE_CATEGORIES
    }
    criteria["none"] = (
        "No security vulnerability reachable from untrusted input."
    )

    return {
        "label": {
            "type": "choice",
            "instructions": TYPED_LABEL_INSTRUCTIONS,
            "criteria": {
                config.LABEL_VULNERABLE: (
                    "The program contains a security vulnerability that "
                    "untrusted input can reach."
                ),
                config.LABEL_SAFE: (
                    "The program has no such vulnerability."
                ),
            },
        },
        "cwe": {
            "type": "choice",
            "instructions": TYPED_CWE_INSTRUCTIONS,
            "criteria": criteria,
        },
    }


def _detect_one_typed(model: str, code: str, questions: dict,
                      sample_id: str) -> dict:
    """Ask one System One model about one program, returning a prediction."""
    last_error = ""
    for _ in range(2):
        try:
            result = decide_typed(model, code, questions)
            break
        except ProviderError as exc:
            last_error = str(exc)
    else:
        prediction = make_prediction(
            sample_id, False, None, 0.0,
            f"detector call failed: {last_error}"[:400],
        )
        prediction["call_failed"] = True
        return prediction

    label_answer = result.answers.get("label") or {}
    cwe_answer = result.answers.get("cwe") or {}

    # A response with no label answer did not analyse this program, whatever
    # else it returned. Treated as a failed call for the same reason: scoring
    # it as "clean" would invent a verdict the model never gave.
    if not label_answer.get("choice"):
        prediction = make_prediction(
            sample_id, False, None, 0.0,
            f"{model} returned no label answer; "
            f"answers: {sorted(result.answers)}",
        )
        prediction["call_failed"] = True
        return prediction

    is_vulnerable = label_answer.get("choice") == config.LABEL_VULNERABLE

    # "none" is the sentinel option that lets the CWE question express "no
    # vulnerability"; as a prediction that is an absent category, not a
    # category named "none".
    cwe = cwe_answer.get("choice")
    if cwe == "none" or not is_vulnerable:
        cwe = None

    probabilities = label_answer.get("probabilities") or {}
    reasoning = (
        "[no prose: typed decision model] "
        + ", ".join(f"P({name})={float(value):.2f}"
                    for name, value in sorted(probabilities.items())
                    if isinstance(value, (int, float)))
    )
    if cwe:
        cwe_confidence = answer_confidence(cwe_answer)
        reasoning += f"; cwe={cwe} p={cwe_confidence:.2f}"

    return make_prediction(
        sample_id,
        is_vulnerable,
        cwe,
        answer_confidence(label_answer),
        reasoning,
    )


def _locate_snippet(code: str, snippet: str | None) -> list[int]:
    """Find the 1-based line number(s) a quoted snippet corresponds to."""
    if not snippet or not snippet.strip():
        return []

    # Models occasionally fence the snippet or prefix it with a line number.
    cleaned = snippet.strip().strip("`").strip()
    if not cleaned:
        return []

    lines = code.splitlines()

    # A snippet matching many lines has not localised anything, and returning
    # all of them would let a detector earn credit by luck: evaluate.py counts
    # a hit if ANY predicted line is near a real one. Three allows for
    # genuinely repeated statements without opening that door.
    max_ambiguous = 3

    # A floor on length, applied before any rule: "q" is a verbatim substring
    # of almost every program and localises nothing.
    if len(cleaned.replace(" ", "")) < 4:
        return []

    # (1) verbatim, possibly spanning lines. Every occurrence, not just the
    # first: if the text appears three times the model has not said which, and
    # silently taking the first would invent a precision it did not have.
    occurrences = []
    position = code.find(cleaned)
    while position != -1:
        first = code.count("\n", 0, position) + 1
        occurrences += list(range(first, first + cleaned.count("\n") + 1))
        position = code.find(cleaned, position + 1)
    if occurrences:
        unique = sorted(set(occurrences))
        return unique if len(unique) <= max_ambiguous else []

    # Multi-line snippet that did not match verbatim: match on its first
    # non-empty line instead, which is the line actually being pointed at.
    head = next((part for part in cleaned.splitlines() if part.strip()), "")
    target = head.strip()
    if not target:
        return []

    # (2) equal once stripped.
    hits = [i for i, line in enumerate(lines, start=1)
            if line.strip() == target]
    if hits:
        return hits if len(hits) <= max_ambiguous else []

    # (3) contained in a line. Needs a floor: without one, a one-character
    # snippet is "contained in" most lines of any program. Lines shorter than
    # this are matched exactly by rule (1) or (2) anyway, so nothing is lost.
    if len(target) >= 8:
        hits = [i for i, line in enumerate(lines, start=1)
                if target in line.strip()]
        if hits:
            return hits if len(hits) <= max_ambiguous else []

    # (4) prefix match on a distinctive head. Below this length a prefix
    # matches too much to mean anything, so no attempt is made.
    prefix = target[:24]
    if len(prefix) >= 12:
        hits = [i for i, line in enumerate(lines, start=1)
                if line.strip().startswith(prefix)]
        if hits:
            return hits if len(hits) <= max_ambiguous else []

    return []


def _detect_one(provider: str, model: str, code: str,
                system_prompt: str, sample_id: str) -> dict:
    """Ask one model about one program, returning a prediction."""
    last_error = ""
    # Two attempts: transient truncation and timeouts on a shared endpoint are
    # common enough to be worth one retry, and rare enough that a second retry
    # would mostly add latency.
    for _ in range(2):
        try:
            result = chat_json(
                provider=provider,
                model=model,
                system=system_prompt,
                user=USER_PROMPT.format(code=code),
                schema=VERDICT_SCHEMA,
                max_tokens=MAX_RESPONSE_TOKENS,
            )
            break
        except ProviderError as exc:
            last_error = str(exc)
    else:
        prediction = make_prediction(
            sample_id, False, None, 0.0,
            f"detector call failed: {last_error}"[:400],
        )
        prediction["call_failed"] = True
        return prediction

    data = result.data
    is_vulnerable = data.get("predicted_label") == config.LABEL_VULNERABLE

    # Normalise the bounded integer back to the 0.0-1.0 scale, clamping in case
    # a model ignores the schema bounds.
    try:
        confidence = max(0.0, min(1.0, float(data.get("confidence_percent", 0)) / 100.0))
    except (TypeError, ValueError):
        confidence = 0.0

    snippet = data.get("vulnerable_snippet") if is_vulnerable else None
    lines = _locate_snippet(code, snippet)

    prediction = make_prediction(
        sample_id,
        is_vulnerable,
        data.get("predicted_cwe"),
        confidence,
        data.get("reasoning", ""),
        lines=lines,
    )
    # Kept whether or not it resolved, so a disagreement between the model and
    # the ground truth can be read rather than only counted.
    if snippet:
        prediction["predicted_snippet"] = snippet[:300]
        prediction["snippet_resolved"] = bool(lines)
    return prediction


def run_llm_detector(run, manifest: list[dict], log,
                     provider: str | None = None,
                     model: str | None = None,
                     on_count=None) -> dict:
    """Run an LLM detector over a run's samples."""
    model = model or config.DEFAULT_LLM_DETECTOR
    # Derived from the model id unless the caller forces one, so a single
    # selection list can mix uni-hosted, Anthropic and local models.
    provider = provider or provider_for_model(model)

    typed = provider == "systemone"

    if typed:
        questions = typed_questions()

        def analyse(entry):
            return _detect_one_typed(
                model, run.read_sample_code(entry), questions, entry["id"],
            )
    else:
        cwe_list = "\n".join(
            f"- {cwe} ({config.CWE_NAMES.get(cwe, cwe)})"
            for cwe in config.CWE_CATEGORIES
        )
        system_prompt = SYSTEM_PROMPT.format(cwe_list=cwe_list)

        def analyse(entry):
            return _detect_one(
                provider, model, run.read_sample_code(entry),
                system_prompt, entry["id"],
            )

    kind = "typed, no prose" if typed else "chat"
    log.info(f"  running LLM detector: {model} (via {provider}; {kind})")

    workers = 1 if model in config.LAYA_CHECKPOINTS else LLM_CONCURRENCY
    if workers == 1 and len(manifest) > 1:
        log.info(f"    {model} is local: one sample at a time")

    # Taken before any call, so the budget notice below describes this
    # detector rather than the judging stage that ran before it.
    budget_baseline = token_budgets.baseline()

    # Samples are independent, so they parallelise safely.
    progress = Progress(model, len(manifest), log=log, on_count=on_count)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        predictions = list(pool.map(progress.wrap(analyse), manifest))
    progress.close()

    flagged = sum(
        1 for p in predictions
        if p["predicted_label"] == config.LABEL_VULNERABLE
    )
    failed = sum(1 for p in predictions if p.get("call_failed"))

    # Localisation bookkeeping. A typed model cannot quote anything, so these
    # are zero for Jev and Laya by construction rather than by failure.
    quoted = sum(1 for p in predictions if p.get("predicted_snippet"))
    unresolved = sum(1 for p in predictions
                     if p.get("predicted_snippet")
                     and not p.get("snippet_resolved"))

    log.info(f"    flagged {flagged}/{len(predictions)} samples as vulnerable")
    if quoted:
        log.info(
            f"    quoted a vulnerable line for {quoted} of {flagged} flagged; "
            f"{quoted - unresolved} resolved to a line number"
        )
        if unresolved:
            # Not a warning: a snippet that cannot be found is usually the
            # model paraphrasing, which costs localisation credit but says
            # nothing about the verdict.
            log.info(
                f"    {unresolved} quoted snippet(s) could not be located in "
                "the source and score as unlocalised"
            )
    if failed:
        # Loud, because these predictions are scored: a run with many failures
        # is measuring the endpoint, not the model.
        log.warning(
            f"    {failed}/{len(predictions)} calls FAILED after a retry and "
            "were recorded as 'not vulnerable'. This detector's metrics are "
            "unreliable for this run."
        )

    token_budgets.flush()
    for line in token_budgets.summary_lines(since=budget_baseline):
        log.info(f"    output budget: {line}")

    result = build_result("llm_detector", predictions, {
        "model": model,
        "provider": provider,
        "failed_calls": failed,
        "snippets_quoted": quoted,
        "snippets_unresolved": unresolved,
        # Which path produced these predictions. The report prints it, because
        # "the model wrote a reason" and "the model returned a probability" are
        # different enough that a reader comparing rows should see which.
        "kind": "typed" if typed else "chat",
    })
    # Overwrite the generic registry name so a report containing two LLM
    # detectors distinguishes them by model rather than showing "LLM reviewer"
    # twice. The display name, not the raw endpoint id: a report reads
    # "LLM (GPT-6 Luna)", not "LLM (gpt-6-luna)". Unknown ids fall back to
    # the id itself, so a model added to models.local.json still labels.
    result["detector"] = f"LLM ({config.model_display_name(model)})"
    # The result filename derives from this key, so it must carry the model
    # too, or a second LLM detector would overwrite the first one's file.
    result["detector_key"] = f"llm_{model}"
    return result
