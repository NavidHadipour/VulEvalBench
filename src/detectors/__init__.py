"""The detector toolsets -- the tools actually under test.

Three paradigms behind one interface: static analysers (static_tools.py), ML
classifiers (ml_models.py) and LLM reviewers (llm_tools.py). Every detector
returns the same result shape, so evaluate.py scores all of them with one code
path and none of them gets a bespoke advantage.

The common result shape:

    {
      "detector":      "Bandit",              human-readable, used as a heading
      "detector_key":  "static_bandit",       stable id, used in filenames
      "detector_type": "static",              which toolset: static | ml | llm
      "predictions": [
        {"id": "sample_001",
         "predicted_label": "vulnerable" | "not_vulnerable",
         "predicted_cwe":   "CWE-89" | null,
         "confidence":      0.0 - 1.0,
         "reasoning":       "why"}
      ]
    }

A detector may omit a sample it produced no verdict for; evaluate.py treats a
missing verdict as "not vulnerable", on the principle that silence is a miss
rather than an exemption.
"""

from __future__ import annotations

import config

# Registry of every available detector. `key` becomes part of the result
# filename, `needs` is the runtime prerequisite the interface greys a tool out
# on, and `blurb` is the help text the Tools panel shows.
DETECTOR_REGISTRY: dict[str, dict] = {
    # --- Arm 1: static analysis --------------------------------------------
    "static_bandit": {
        "key": "static_bandit",
        "name": "Bandit",
        "toolset": "static",
        "needs": "bandit",
        "blurb": (
            "The reference Python security linter. Walks the AST looking for "
            "known-bad calls and patterns; reports a CWE id with each finding."
        ),
    },
    "static_semgrep": {
        "key": "static_semgrep",
        "name": "Semgrep",
        "toolset": "static",
        "needs": "semgrep",
        "blurb": (
            "Pattern matching plus taint analysis: it tracks whether untrusted "
            "input actually reaches a dangerous sink, so it can tell a "
            "hardcoded path from a request parameter at the same call. That "
            "dataflow question is what the Medium and Hard difficulty levels "
            "are built around."
        ),
    },

    "static_codeql": {
        "key": "static_codeql",
        "name": "CodeQL",
        "toolset": "static",
        "needs": "codeql",
        "blurb": (
            "GitHub's semantic analysis engine. It compiles the program into a "
            "queryable database and runs taint-tracking queries over it, so it "
            "reasons about paths through the code rather than matching "
            "patterns in it. The only detector here whose published query set "
            "covers all fifteen of the benchmark's categories. Not a pip "
            "package and not open source: it needs a separate install, and its "
            "licence restricts analysis to open-source codebases unless you "
            "hold a GitHub Advanced Security licence."
        ),
    },

    "ml_farasat": {
        "key": "ml_farasat",
        "name": "BiLSTM",
        "toolset": "ml",
        "needs": "pretrained-weights",
        "blurb": (
            "A bidirectional LSTM over word2vec embeddings, trained at the "
            "Chair of IT Security in Passau on security-fix commits from "
            "thousands of real Python projects. Slides a context window across "
            "the file and scores each position, so it localises a weakness "
            "rather than labelling the file as a whole."
        ),
    },
    "ml_detectvul": {
        "key": "ml_detectvul",
        "name": "DetectVul",
        "toolset": "ml",
        "needs": "pretrained-weights",
        "blurb": (
            "A transformer on the same corpus as the two recurrent models: "
            "MPNet turns each statement into a vector, then a BERT attends "
            "across the statements of the file and labels each one. Running "
            "it beside the BiLSTM separates architecture from training data "
            "as explanations for how the ML toolset performs, and it is the "
            "only "
            "pretrained detector here that localises a statement natively."
        ),
    },

    # The trained pair. Unlike everything else here these learn from the run
    # they are scored on, so their predictions are made out of fold and their
    # numbers are NOT on the same protocol as the rest. They are kept because
    # they measure a property of the benchmark -- how much signal is learnable
    # from the samples themselves -- which no pretrained tool can report.
    "ml_tfidf": {
        "key": "ml_tfidf",
        "name": "TF-IDF + Logistic Regression",
        "toolset": "ml",
        "needs": "sklearn",
        "blurb": (
            "Lexical baseline, trained on this run. Character and token "
            "n-grams over the raw source, classified by logistic regression "
            "with every prediction made out of fold. Scoring well here means "
            "the generator left surface giveaways; scoring at chance means "
            "the samples are lexically balanced."
        ),
    },
    "ml_embedding": {
        "key": "ml_embedding",
        "name": "Code Embeddings + Logistic Regression",
        "toolset": "ml",
        "needs": "embedding-api",
        "blurb": (
            "Semantic counterpart to the lexical baseline, also trained on "
            "this run. Each program becomes one dense vector from a neural "
            "code-embedding model, then goes to the same logistic regression "
            "-- so the only thing that differs between the two is the "
            "representation."
        ),
    },

    # --- Arm 3: large language models --------------------------------------
    "llm_detector": {
        "key": "llm_detector",
        "name": "LLM reviewer",
        "toolset": "llm",
        "needs": "judgment-api",
        "blurb": (
            "A chat model asked to review the program directly. The model is "
            "chosen at run time; by default it is a different model from the "
            "judges, so no model grades a sample it helped certify."
        ),
    },
}

# The trained pair is opt-in per installation, so a fresh clone offers only
# the detectors whose predictions are made on the same protocol as each
# other. See config.ENABLE_TRAINED_ML.
if not config.ENABLE_TRAINED_ML:
    for _trained in config.TRAINED_ML_DETECTORS:
        DETECTOR_REGISTRY.pop(_trained, None)

try:
# Detectors registered in models.local.json, so a model added on this
# installation appears in the Tools panel and the tool checkboxes. Reads the
# overlay JSON only: the web layer imports this module purely to render that
# panel, so it must not pull in tensorflow or scikit-learn. The runner that
# loads weights is built in detect.py instead.
    import model_registry as _registry

    for _key, _spec in _registry.ml_families().items():
        if _key in DETECTOR_REGISTRY:
            continue
        DETECTOR_REGISTRY[_key] = {
            "key": _key,
            "name": _spec["label"],
            "toolset": "ml",
            "needs": "models-dir",
            "blurb": (
                "Registered on this installation, not shipped with the "
                "framework. A pretrained word2vec + recurrent family loaded "
                f"from models/{_spec['directory']} with "
                f"{_spec['dimensions']}-dimensional embeddings."
                + (f" {_spec['citation']}" if _spec.get("citation") else "")
            ),
            "user_registered": True,
        }
except Exception as _exc:                                    # noqa: BLE001
    print(f"WARNING: registered detectors not listed ({_exc})")

# Display names for the three toolsets, used as section headings in the UI.
TOOLSET_NAMES = {
    "static": "Static analysis",
    "ml": "Machine learning",
    "llm": "Large language models",
}

# Short forms for the narrow toolset column in tables and reports, where the
# full heading does not fit. Capitalised as the acronyms they are.
TOOLSET_LABELS = {
    "static": "Static",
    "ml": "ML",
    "llm": "LLM",
}


def toolset_label(toolset: str) -> str:
    """The short display form of a toolset id, for table columns."""
    return TOOLSET_LABELS.get(toolset, toolset.capitalize())


def detectors_by_toolset() -> dict[str, list[dict]]:
    """Group the registry by toolset, keeping registry order within each."""
    grouped: dict[str, list[dict]] = {name: [] for name in TOOLSET_NAMES}
    for entry in DETECTOR_REGISTRY.values():
        grouped.setdefault(entry["toolset"], []).append(entry)
    return grouped


def build_result(detector_key: str, predictions: list[dict],
                 extra: dict | None = None) -> dict:
    """Assemble the common result envelope around a list of predictions."""
    meta = DETECTOR_REGISTRY[detector_key]
    result = {
        "detector": meta["name"],
        "detector_key": detector_key,
        "detector_type": meta["toolset"],
        "predictions": predictions,
    }
    if extra:
        result.update(extra)
    return result


def make_prediction(sample_id: str, is_vulnerable: bool,
                    cwe: str | None = None, confidence: float = 0.5,
                    reasoning: str = "",
                    lines: list[int] | None = None) -> dict:
    """Build one prediction entry in the common shape.

    `cwe` is ignored when `is_vulnerable` is False. `lines` holds 1-based line
    numbers, scored against the manifest's `vulnerable_lines` where both exist;
    an empty list records a verdict without a location, which evaluate.py
    reports separately rather than counting as a mislocation.
    """
    return {
        "id": sample_id,
        "predicted_label": (
            config.LABEL_VULNERABLE if is_vulnerable else config.LABEL_SAFE
        ),
        "predicted_cwe": cwe if is_vulnerable else None,
        "confidence": round(float(confidence), 4),
        "reasoning": reasoning,
        # Only on a positive verdict: a file called clean has no site.
        "predicted_lines": (
            sorted({int(n) for n in lines if n})
            if is_vulnerable and lines else []
        ),
    }
