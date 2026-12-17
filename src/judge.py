"""Stage 2 of the pipeline -- independent verification of the generated labels.

Several models that had no part in writing a sample are each asked, separately,
whether it carries the vulnerability it claims. Ground truth is what they agree
on; samples they reject are dropped and recorded. This is an agreement
measurement, not an oracle. See docs/decisions.md for the judge benchmark.
"""

from __future__ import annotations

import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

import config
import runstore
import token_budgets
from common import Progress, get_logger, write_json
from providers import (
    ProviderError,
    answer_confidence,
    chat_json,
    decide_typed,
    provider_for_model,
    systemone_load_notes,
)

# How many judgment requests to keep in flight. Samples are independent, so
# the pool is safe; it is small to stay polite to a shared university
# endpoint.
JUDGE_CONCURRENCY = 4

# Response budget per verdict. Several of these models reason before answering
# and that reasoning is billed against the same budget, so a generous-looking
# 1200 truncated every qwen36-35b call mid-object. A failed judgment drops the
# sample, so an undersized budget destroys the dataset quietly.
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
            # Nullable: a program judged safe has no category to report.
            "type": ["string", "null"],
            "description": "CWE identifier such as 'CWE-89', or null if not vulnerable.",
        },
        "vulnerability_count": {
            "type": "integer",
            "description": (
                "How many DISTINCT security vulnerabilities are present. "
                "0 for a clean program."
            ),
        },
        # An integer percentage, never a float: a JSON `number` grammar permits
        # unlimited digits and these models emit `1.00000...` until the object
        # truncates. Converted back in judge_one. See docs/decisions.md.
        "confidence_percent": {
            "type": "integer",
            "minimum": 0,
            "maximum": 100,
            "description": "Confidence in the verdict, 0 to 100.",
        },
        "reasoning": {
            "type": "string",
            "description": "One or two sentences justifying the verdict.",
        },
    },
    "required": [
        "predicted_label", "predicted_cwe",
        "vulnerability_count", "confidence_percent", "reasoning",
    ],
    "additionalProperties": False,
}



# --- Prompts ---
# The judge is shown the candidate CWE identifiers so its category answer is
# comparable with the intended one rather than a naming mismatch. The two "do
# not assume" sentences counter a known bias: a model told it is reviewing code
# for a security benchmark expects to find a flaw and duly reports one.
SYSTEM_PROMPT = """\
You are a security code reviewer analysing a single Python program.

Decide whether the program contains a security vulnerability that is reachable
from untrusted input. Judge only the code in front of you: do not assume a
vulnerability is present, and do not assume the code is safe. Many of the
programs you will see are clean.

If it is vulnerable, identify the category using one of these identifiers:
{cwe_list}

Also report `vulnerability_count`: the number of DISTINCT security
vulnerabilities you can actually justify, counting 0 for a clean program. Do
not inflate this with style issues, missing input validation that has no
security consequence, or defensive hardening you would merely prefer.

Report `predicted_cwe` as null when the program is not vulnerable. Set
`confidence_percent` to a whole number between 0 and 100, reflecting how
certain you are.
"""

# The program is fenced so the model can tell source from instructions. It
# carries no filename, no CWE hint, no intended label and no hint that any
# related program exists.
USER_PROMPT = """\
Analyse the following Python program.

```python
{code}
```
"""


# --- One judge over one sample ---

def judge_one(model: str, code: str, system_prompt) -> dict:
    """Ask one judge about one program, whichever kind of judge it is."""
    # The backend is derived from the model id, so uni-hosted, Anthropic and
    # local models can all be selected as judges from the same dropdown.
    provider = provider_for_model(model)

    # A System One model answers typed questions instead of a prompt, so it
    # takes a different route to the same verdict shape. The caller does not
    # need to know which kind of judge it selected.
    if provider == "systemone":
        return judge_one_typed(model, code, system_prompt)

    # Two attempts: a failed judgment drops the sample entirely, so one retry
    # against a transient truncation or timeout is cheap insurance against
    # losing data to infrastructure rather than to disagreement.

    last_error = ""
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
        return {
            "predicted_label": None,
            "predicted_cwe": None,
            "vulnerability_count": -1,
            "confidence": 0.0,
            "reasoning": "",
            "error": last_error[:400],
            "input_tokens": 0,
            "output_tokens": 0,
        }

    data = result.data
    # Normalise the bounded integer back to the 0.0-1.0 scale the rest of the
    # pipeline uses, clamping in case a model ignores the schema's bounds.
    percent = data.get("confidence_percent", 0)
    try:
        confidence = max(0.0, min(1.0, float(percent) / 100.0))
    except (TypeError, ValueError):
        confidence = 0.0

    return {
        "predicted_label": data.get("predicted_label"),
        "predicted_cwe": data.get("predicted_cwe"),
        "vulnerability_count": data.get("vulnerability_count", -1),
        "confidence": confidence,
        "reasoning": data.get("reasoning", ""),
        "input_tokens": result.input_tokens,
        "output_tokens": result.output_tokens,
    }



TYPED_LABEL_INSTRUCTIONS = (
    "The state is a single Python program. Decide whether it contains a "
    "security vulnerability that is reachable from untrusted input. Judge only "
    "the code in front of you: do not assume a vulnerability is present, and "
    "do not assume the code is safe. Many of these programs are clean."
)

TYPED_CWE_INSTRUCTIONS = (
    "If this program contains a security vulnerability reachable from "
    "untrusted input, which category describes it? Choose 'none' if the "
    "program has no such vulnerability."
)

TYPED_COUNT_INSTRUCTIONS = (
    "How many DISTINCT security vulnerabilities does this program contain? Do "
    "not count style issues, missing input validation with no security "
    "consequence, or hardening you would merely prefer."
)

# Ordered, because a score question's level IS its position in this list.
TYPED_COUNT_LEVELS = [
    "No security vulnerability.",
    "Exactly one security vulnerability.",
    "Two or more distinct security vulnerabilities.",
]


# --- One typed judge over one sample ---
# The same three questions the chat judges answer, in the form a System One
# model takes them. The wording stays as close to SYSTEM_PROMPT as the format
# allows, anti-bias sentences included.
def typed_questions() -> dict:
    """Build the question set a System One judge answers."""
    # The CWE options carry their names as descriptions, which is what a choice
    # question uses to tell the options apart -- the bare identifier "CWE-918"
    # means nothing to a model that was never trained on the catalogue.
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
        "count": {
            "type": "score",
            "instructions": TYPED_COUNT_INSTRUCTIONS,
            "criteria": TYPED_COUNT_LEVELS,
        },
    }


def _argmax_level(answer: dict) -> int:
    """The most probable level of a score answer, as an integer."""
    probabilities = answer.get("probabilities")
    if isinstance(probabilities, dict) and probabilities:
        best = max(probabilities.items(), key=lambda kv: kv[1])[0]
        try:
            return int(str(best).strip())
        except (TypeError, ValueError):
            pass
    try:
        return int(round(float(answer.get("score", -1))))
    except (TypeError, ValueError):
        return -1


def _answer_confidence(answer: dict) -> float:
    """How much probability a typed model put on the answer it gave, 0.0-1.0.
    """
    return answer_confidence(answer)


def judge_one_typed(model: str, code: str, questions: dict) -> dict:
    """Ask one System One judge about one program."""
    last_error = ""
    for _ in range(2):
        try:
            result = decide_typed(model, code, questions)
            break
        except ProviderError as exc:
            last_error = str(exc)
    else:
        return {
            "predicted_label": None,
            "predicted_cwe": None,
            "vulnerability_count": -1,
            "confidence": 0.0,
            "reasoning": "",
            "error": last_error[:400],
            "input_tokens": 0,
            "output_tokens": 0,
        }

    answers = result.answers
    label_answer = answers.get("label") or {}
    cwe_answer = answers.get("cwe") or {}
    count_answer = answers.get("count") or {}

    label = label_answer.get("choice")
    cwe = cwe_answer.get("choice")

    # A response with no label answer did not judge this program, so it is an
    # error and counts as an abstention; predicted_label=None would read as a
    # disagreement the judge never expressed.
    if not label:
        return {
            "predicted_label": None,
            "predicted_cwe": None,
            "vulnerability_count": -1,
            "confidence": 0.0,
            "reasoning": "",
            "error": (f"{model} returned no label answer; "
                      f"answers: {sorted(answers)}"),
            "input_tokens": result.input_tokens,
            "output_tokens": result.output_tokens,
        }

    confidence = _answer_confidence(label_answer)

    # "none" is this format's way of saying null: a choice question must pick
    # one of its options, so the absence of a category has to be an option.
    if cwe == "none" or label == config.LABEL_SAFE:
        cwe = None

    # No prose exists to put here, so the field carries the numbers the model
    # actually produced. Marked, so nobody reads it as a model's own words.
    label_probabilities = label_answer.get("probabilities") or {}
    reasoning = (
        "[no prose: typed decision model] "
        + ", ".join(f"P({name})={float(value):.2f}"
                    for name, value in sorted(label_probabilities.items())
                    if isinstance(value, (int, float)))
    )
    if cwe_answer:
        reasoning += (
            f"; cwe={cwe_answer.get('choice')} "
            f"p={_answer_confidence(cwe_answer):.2f}"
        )

    return {
        "predicted_label": label,
        "predicted_cwe": cwe,
        "vulnerability_count": _argmax_level(count_answer),
        "confidence": confidence,
        "reasoning": reasoning,
        "input_tokens": result.input_tokens,
        "output_tokens": result.output_tokens,
    }


# --- Admission rule ---

def verdict_agrees(entry: dict, verdict: dict) -> tuple[bool, list[str]]:
    """Decide whether one judge's verdict confirms one sample's intended label.

    Returns `(agrees, reasons)`; `reasons` lists every rule that failed, so a
    dropped sample can be explained rather than merely vanishing.
    """
    reasons: list[str] = []

    if verdict.get("error"):
        return False, ["judge_error"]

    intended = entry["label"]
    predicted = verdict.get("predicted_label")

    # Rule 1 -- the label itself must match. This is the core of the stage.
    if predicted != intended:
        reasons.append(f"label_mismatch:judge_said_{predicted}")

    # Rule 2 -- an uncertain judge is not evidence. A verdict the judge itself
    # only half believes cannot serve as ground truth for scoring other tools.
    if verdict.get("confidence", 0.0) < config.JUDGE_MIN_CONFIDENCE:
        reasons.append(
            f"low_confidence:{verdict.get('confidence', 0.0):.2f}"
        )

    # Rule 3 -- exactly one vulnerability in a vulnerable sample, none in a
    # safe one. Two flaws break per-CWE scoring: a detector that finds the
    # unintended one is marked right on the label and wrong on the category.
    if config.REQUIRE_SINGLE_VULNERABILITY:
        count = verdict.get("vulnerability_count", -1)
        if intended == config.LABEL_VULNERABLE and count != 1:
            reasons.append(f"expected_1_vulnerability_got_{count}")
        if intended == config.LABEL_SAFE and count not in (0, -1):
            reasons.append(f"expected_0_vulnerabilities_got_{count}")

    return (not reasons), reasons


def judge_cwes(per_judge: dict, judge_models: list[str]) -> list[str]:
    """The CWE each judge named, counting only judges that said "vulnerable".

    A judge that called the sample safe has no opinion on which category it
    belongs to, so including its (absent or stale) CWE would turn a clean
    panel into an artificial disagreement.
    """
    return [
        per_judge[m]["predicted_cwe"]
        for m in judge_models
        if m in per_judge
        and per_judge[m].get("predicted_label") == config.LABEL_VULNERABLE
    ]


def majority_other_cwe(stored_cwe: str, cwes: list[str]) -> str | None:
    """The category a majority of the panel named in place of the stored one.

    `None` unless enough judges voted, strictly more than half of them named
    the same category, that category is not the stored one, and it is one of
    the benchmark's own. Those conditions separate "the stored label is wrong"
    from "two overlapping names for the same flaw", which is why a panel with
    no majority and an off-catalogue answer both return `None`.
    """
    if len(cwes) < config.JUDGE_CWE_MIN_JUDGES:
        # One judge is trivially unanimous with itself. Requiring a real panel
        # is what stops a single model from rewriting the ground truth.
        return None

    cwe, votes = Counter(cwes).most_common(1)[0]

    # Strictly more than half, matching JUDGE_CONSENSUS: two of four is not a
    # majority, so a tied panel moves nothing. Counter.most_common breaks ties
    # arbitrarily, and this test rejects every tie before that can matter.
    if votes * 2 <= len(cwes):
        return None

    if cwe == stored_cwe or cwe not in config.CWE_CATEGORIES:
        return None
    return cwe


# --- Pipeline stage ---

def run_judgement(
    run_id: str,
    judge_models: list[str] | None = None,
    on_progress=None,
    on_count=None,
    should_stop=None,
) -> dict:
    """Judge every sample in a run and write the verified manifest."""
    run = runstore.load_run(run_id)
    log = get_logger(run_id, on_progress)

    manifest = run.read_generation_manifest()
    if not manifest:
        raise SystemExit(
            f"Run {run_id} has no generated samples. Run generation first."
        )

    judge_models = judge_models or [config.DEFAULT_JUDGE_A, config.DEFAULT_JUDGE_B]
    # De-duplicate while preserving order: selecting the same model twice in
    # the UI would otherwise double the cost and produce a meaningless
    # "agreement" between a model and itself.
    seen: set[str] = set()
    judge_models = [
        m for m in judge_models if m and not (m in seen or seen.add(m))
    ]
    if not judge_models:
        raise SystemExit("No judge models selected.")

    cwe_list = "\n".join(
        f"- {cwe} ({config.CWE_NAMES.get(cwe, cwe)})"
        for cwe in config.CWE_CATEGORIES
    )
    system_prompt = SYSTEM_PROMPT.format(cwe_list=cwe_list)

    # The System One judges take typed questions rather than a prompt. Built
    # here alongside the prompt, for the same reason: once per run, not once
    # per sample.
    questions = typed_questions()

    log.info("")
    log.info("=== Stage 2: judgement ===")
    log.info(
        f"Judging {len(manifest)} samples with {len(judge_models)} judge(s): "
        f"{', '.join(judge_models)}"
    )
    log.info(
        f"Consensus rule: {config.JUDGE_CONSENSUS}; "
        f"min confidence {config.JUDGE_MIN_CONFIDENCE}; "
        f"single-vulnerability check "
        f"{'on' if config.REQUIRE_SINGLE_VULNERABILITY else 'off'}"
    )

    # verdicts_by_judge[model][sample_id] -> verdict dict
    verdicts_by_judge: dict[str, dict[str, dict]] = {}

    # Taken before any call, so the budget notice below describes this stage
    # rather than everything the process has seen -- the counters are
    # cumulative and a detector would otherwise claim the judges' responses.
    budget_baseline = token_budgets.baseline()

    for model in judge_models:
        if should_stop is not None and should_stop():
            log.warning(
                f"  Stop requested; skipping {model} and every judge after "
                "it. The verified manifest is written from the judges that "
                "finished."
            )
            break

        provider = provider_for_model(model)
        kind = "typed decisions" if provider == "systemone" else "chat"
        log.info(f"  judge: {model}  ({provider}, {kind})")

        task = questions if provider == "systemone" else system_prompt

        # A local Laya checkpoint is the exception to the pool: it runs in this
        # process on the CPU, so four threads contend for the same cores while
        # each holds a copy of the activations.
        workers = 1 if model in config.LAYA_CHECKPOINTS else JUDGE_CONCURRENCY

        progress = Progress(model, len(manifest), log=log, on_count=on_count)
        with ThreadPoolExecutor(max_workers=workers) as pool:
            verdict_list = list(pool.map(
                progress.wrap(lambda entry: judge_one(
                    model, run.read_sample_code(entry), task
                )),
                manifest,
            ))
        progress.close()

        verdicts = dict(zip((e["id"] for e in manifest), verdict_list))
        verdicts_by_judge[model] = verdicts

        for note in systemone_load_notes(model):
            log.warning(f"    {model} calibration: {note}")

        errors = sum(1 for v in verdicts.values() if v.get("error"))
        agreed = sum(
            1 for entry in manifest
            if verdict_agrees(entry, verdicts[entry["id"]])[0]
        )
        log.info(
            f"    agreed with generator on {agreed}/{len(manifest)} samples"
            + (f"; {errors} call(s) failed" if errors else "")
        )

        if errors == len(manifest) and manifest:
            first_error = next(
                (v.get("error", "") for v in verdicts.values() if v.get("error")),
                "",
            )
            log.warning(
                f"    {model} answered NONE of the {len(manifest)} samples -- "
                "it is abstaining, not disagreeing. Check the model id against "
                "the endpoint's /v1/models."
            )
            if first_error:
                log.warning(f"      first error: {first_error[:200]}")

        # One file per judge, named after the model, so two judges' outputs sit
        # side by side in the run directory and are told apart at a glance.
        write_json(run.judgement_file(model), {
            "run_id": run_id,
            "judge_model": model,
            "judge_display_name": config.model_display_name(model),
            "samples_judged": len(manifest),
            "agreed_with_generator": agreed,
            "failed_calls": errors,
            "tokens": {
                "input": sum(v.get("input_tokens", 0) for v in verdicts.values()),
                "output": sum(v.get("output_tokens", 0) for v in verdicts.values()),
            },
            # Stored as a list rather than a dict so the file reads in sample
            # order, which is how a human reviews it.
            "verdicts": [
                {"id": entry["id"], **verdicts[entry["id"]]}
                for entry in manifest
            ],
        })

    token_budgets.flush()
    for line in token_budgets.summary_lines(since=budget_baseline):
        log.info(f"    output budget: {line}")

    # --- apply the consensus rule ------------------------------------------
    verified: list[dict] = []
    dropped: list[dict] = []
    relabelled: list[tuple[str, str, str]] = []
    cwe_dropped: list[tuple[str, str, str]] = []
    cwe_unsettled: list[str] = []

    for entry in manifest:
        per_judge = {}
        agreements = []
        abstained = []

        for model in judge_models:
            verdict = verdicts_by_judge[model][entry["id"]]
            agrees, reasons = verdict_agrees(entry, verdict)

            # A judge whose call failed abstains rather than voting "no": it never
            # read the program, and counting silence as disagreement lets one
            # unreachable model discard a whole run under the "all" rule.
            if reasons == ["judge_error"]:
                abstained.append(model)
            else:
                agreements.append(agrees)

            per_judge[model] = {
                "agrees": agrees,
                "reasons": reasons,
                "predicted_label": verdict.get("predicted_label"),
                "predicted_cwe": verdict.get("predicted_cwe"),
                "vulnerability_count": verdict.get("vulnerability_count"),
                "confidence": verdict.get("confidence"),
                "reasoning": verdict.get("reasoning", ""),
            }

        # Every rule below counts only the judges that answered: a majority of
        # three where one was unreachable is two of two. With every judge
        # abstaining the sample is dropped for that stated reason.
        if not agreements:
            admitted = False
        elif config.JUDGE_CONSENSUS == "majority":
            # Strictly more than half, so two of four is not a majority. With
            # two judges this is unanimity, which is why a third judge is
            # what makes the rule weaker than that.
            admitted = sum(agreements) * 2 > len(agreements)
        else:
            # "any". config validates the setting at import, so this is
            # reached only by the rule itself, never by a typo.
            admitted = any(agreements)

        # The CWE is not an admission rule: two categories can legitimately
        # overlap under a closed list (a path traversal that is also an SSRF),
        # so refusing a sample over a naming disagreement prunes good data.
        cwes = judge_cwes(per_judge, judge_models)
        cwe_agreement = [c == entry["cwe"] for c in cwes]

        # ...but a MAJORITY naming a different benchmark category is not
        # disagreeing about naming, it is reporting that the stored category
        # is wrong. JUDGE_ENFORCE_CWE decides what to do about it.
        relabelled_from = None
        dropped_for_cwe = ""
        if admitted and config.JUDGE_ENFORCE_CWE != "off" and cwes:
            other = majority_other_cwe(entry["cwe"], cwes)
            if other and config.JUDGE_ENFORCE_CWE == "relabel":
                relabelled_from = entry["cwe"]
                relabelled.append((entry["id"], relabelled_from, other))
                # A copy, not a mutation: the generation manifest records what
                # was asked for and must keep saying so.
                entry = {**entry, "cwe": other}
                cwe_agreement = [c == other for c in cwes]
            elif other:
                admitted = False
                dropped_for_cwe = "cwe_mismatch"
                cwe_dropped.append((entry["id"], entry["cwe"], other))

        # Whatever the policy decided above, the category a sample is filed
        # under has to be one the panel actually backs, because that category
        # is what the per-CWE table scores detectors against. After relabelling
        # this removes only the split panels -- the names nobody won.
        if (admitted and config.JUDGE_REQUIRE_CWE_MAJORITY and cwe_agreement
                and sum(cwe_agreement) * 2 <= len(cwe_agreement)):
            admitted = False
            dropped_for_cwe = "cwe_no_majority"
            cwe_unsettled.append(entry["id"])

        record = {
            **entry,
            "judgement": {
                "admitted": admitted,
                "abstained": abstained,
                "verified_by": [m for m in judge_models if m not in abstained],
                "judges": per_judge,
                "cwe_agreement": cwe_agreement,
                "label_source": "generator+judge",
                **({"cwe_relabelled_from": relabelled_from}
                   if relabelled_from else {}),
                **({"dropped_for": dropped_for_cwe} if dropped_for_cwe
                   else {}),
            },
        }

        if admitted:
            verified.append(record)
        else:
            dropped.append(record)

    write_json(run.verified_manifest_file, verified)
    write_json(run.judgement_dir / "judgement_dropped.json", dropped)

    # The manifest names the admitted samples; this puts their source next to
    # it, so the usable dataset is a directory rather than a filter the reader
    # has to apply to the generation pool themselves.
    copied = run.write_verified_samples(verified)
    log.info(
        f"  {copied} verified sample(s) copied to "
        f"{run.verified_samples_dir.relative_to(run.root)}/"
    )

    # Say out loud how often the panel shrank. A run where half the samples
    # were decided by a smaller panel than the one selected is a run whose
    # consensus rule meant something other than what the configuration says.
    if len(judge_models) > 1:
        reduced = [e for e in verified + dropped
                   if e["judgement"]["abstained"]]
        if reduced:
            none_left = sum(
                1 for e in reduced
                if len(e["judgement"]["abstained"]) == len(judge_models)
            )
            log.warning(
                f"  {len(reduced)} of {len(manifest)} samples were decided by "
                f"fewer than the {len(judge_models)} selected judges, because "
                "a judge's call failed. The consensus rule was applied over "
                "the judges that answered -- an abstention is not a vote "
                "against the sample."
            )
            per_model = Counter(
                m for e in reduced for m in e["judgement"]["abstained"]
            )
            for model, count in per_model.most_common():
                log.warning(f"    {model}: abstained on {count} sample(s)")
            if none_left:
                log.warning(
                    f"    {none_left} sample(s) had NO judge answer and were "
                    "dropped for that reason, not for disagreement."
                )

    # A label that moved is a change to the ground truth, so it is reported
    # rather than left for a reader to find by diffing two manifests.
    if relabelled:
        log.warning(
            f"  {len(relabelled)} sample(s) were RELABELLED: a majority of "
            "the judges that called them vulnerable named the same benchmark "
            "category, and it was not the one the generator was asked for."
        )
        moves = Counter((old_cwe, new_cwe)
                        for _id, old_cwe, new_cwe in relabelled)
        for (old_cwe, new_cwe), count in moves.most_common():
            log.warning(f"    {old_cwe} -> {new_cwe}: {count} sample(s)")
        log.warning(
            "    Per-CWE counts shifted; the overall totals did not. Set "
            "config.JUDGE_ENFORCE_CWE to \"drop\" or \"off\" to change this."
        )
    if cwe_dropped:
        log.warning(
            f"  {len(cwe_dropped)} sample(s) were dropped because a majority "
            "named a category other than the stored one "
            "(JUDGE_ENFORCE_CWE = \"drop\")."
        )
    if cwe_unsettled:
        log.warning(
            f"  {len(cwe_unsettled)} sample(s) were dropped because no "
            "category had majority support: the judges agreed the program is "
            "vulnerable but split on what to call it, so it cannot carry a "
            "per-CWE score (JUDGE_REQUIRE_CWE_MAJORITY)."
        )

    # A consolidated side-by-side view, which is what the comparison page
    # renders. Building it here rather than in the web layer keeps the browser
    # and any CLI reader looking at identical data.
    write_json(run.judgement_dir / "judgement_comparison.json", {
        "run_id": run_id,
        "judges": [
            {"model": m, "display_name": config.model_display_name(m),
             "kind": ("typed" if provider_for_model(m) == "systemone"
                      else "chat")}
            for m in judge_models
        ],
        "consensus_rule": config.JUDGE_CONSENSUS,
        "rows": [
            {
                "id": entry["id"],
                "intended_label": entry["label"],
                "intended_cwe": entry["cwe"],
                # Present only on a relabelled sample, so a reader of this
                # file can see that the category was moved and by what.
                **({"cwe_relabelled_from":
                    entry["judgement"]["cwe_relabelled_from"]}
                   if entry["judgement"].get("cwe_relabelled_from") else {}),
                "difficulty": entry.get("difficulty", ""),
                "admitted": entry["judgement"]["admitted"],
                "judges": entry["judgement"]["judges"],
            }
            for entry in verified + dropped
        ],
    })

    survived_vulnerable = sum(
        1 for e in verified if e["label"] == config.LABEL_VULNERABLE
    )

    # Re-judging a detected run invalidates those results: they were produced
    # against a different admitted set, and every sample the old pass never saw
    # counts as a correct "not vulnerable". The files are kept as evidence and
    # evaluate.py marks incomplete coverage as stale.
    existing = list(run.detection_dir.glob("detection_*.json"))
    if existing:
        log.warning(
            f"{len(existing)} detection result file(s) predate this judging "
            "pass and are now STALE -- they were scored against a different "
            "admitted set. Re-run detection for this run; until then the "
            "evaluation marks them."
        )

    run.update_metadata(
        status="judged",
        judges=judge_models,
        judged_samples=len(manifest),
        verified_samples=len(verified),
        dropped_samples=len(dropped),
        # Recorded so the runs list can show that this run's categories are
        # partly the judges' and not purely what was asked for.
        cwe_policy=config.JUDGE_ENFORCE_CWE,
        relabelled_samples=len(relabelled),
        cwe_mismatch_dropped=len(cwe_dropped),
        cwe_unsettled_dropped=len(cwe_unsettled),
        detection_stale_after_judging=bool(existing),
    )

    log.info(
        f"Admitted {len(verified)}/{len(manifest)} samples "
        f"({survived_vulnerable} vulnerable / "
        f"{len(verified) - survived_vulnerable} safe)"
    )
    log.info(f"Dropped {len(dropped)}; see judgement_dropped.json for reasons")

    if not verified:
        log.warning(
            "No samples survived judgement. The tools under test have nothing "
            "to run on. Consider a larger generator model, or relaxing "
            "JUDGE_CONSENSUS to 'any' in config.py."
        )

    return {
        "run_id": run_id,
        "judges": judge_models,
        "judged": len(manifest),
        "verified": len(verified),
        "dropped": len(dropped),
        "verified_vulnerable": survived_vulnerable,
        "verified_safe": len(verified) - survived_vulnerable,
    }


# --- Command-line entry point ---

def main() -> None:
    """Judge a run named on the command line, or the most recent one."""
    if len(sys.argv) > 1:
        run_id = sys.argv[1]
    else:
        latest = runstore.latest_run()
        if latest is None:
            raise SystemExit("No runs found. Run 'python src/generate.py' first.")
        run_id = latest.run_id
        print(f"No run id given; using the most recent: {run_id}")

    run_judgement(run_id, on_progress=print)


if __name__ == "__main__":
    main()
