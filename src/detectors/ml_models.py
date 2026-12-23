"""Toolset 2 -- machine-learning detectors: three models in two families.

Family A is pretrained elsewhere and only runs inference here: the BiLSTM.
Family B (TF-IDF and embeddings, each with logistic regression) is
trained on the run it scores, out of fold. The two families are not on the
same protocol, so their numbers carry that label wherever they are printed
together. See docs/methodology.md.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import FeatureUnion

import config
from common import MODELS_DIR, Progress
from detectors import build_result, make_prediction
from detectors.lstm_pipeline import (
    ModelUnavailable,
    PretrainedDetector,
    tensorflow_report,
)
from providers import ProviderError, embed_texts


class InsufficientData(RuntimeError):
    """The dataset is too small or too one-sided to train on."""



# --- The published model family ---
# Built once per process and reused: loading TensorFlow plus the networks takes
# several seconds, and a run scores every sample against the whole family.
_FAMILIES = {
    "ml_farasat": {
        "detector_key": "ml_farasat",
        "label": "BiLSTM",
        "vulnerabilities": config.BILSTM_VULNERABILITIES,
        "directory": config.BILSTM_DIR,
        "word2vec": "word2vec_withString10-200-300.model",
        "dimensions": 300,
        "citation": (
            "T. Farasat and J. Posegga, 'Machine Learning Techniques for "
            "Python Source Code Vulnerability Detection', ACM CODASPY 2024"
        ),
    },
}

try:
# Models registered by whoever installed this, merged after the substitution
# above so a user entry is never rewritten by it. A registry entry describes
# WHERE weights are, not a new architecture: it feeds this same
# word2vec -> recurrent -> per-window-score pipeline.
    from model_registry import ml_families as _user_ml_families

    for _key, _spec in _user_ml_families().items():
        if _key in _FAMILIES:
            # A shipped key is not silently replaced -- that would make a
            # published number irreproducible from the same run directory.
            continue
        _FAMILIES[_key] = _spec
except Exception as _exc:                                    # noqa: BLE001
    # A broken overlay must not stop the shipped detectors from loading.
    print(f"WARNING: user ML model registry ignored ({_exc})")


def runner_for(detector_key: str):
    """A `run_*`-shaped callable for any family in _FAMILIES."""
    def run(run_, manifest: list[dict], log, on_count=None) -> dict:
        return _run_family(detector_key, run_, manifest, log, on_count=on_count)

    run.__name__ = f"run_{detector_key}"
    return run


def user_family_keys() -> list[str]:
    """Detector keys that came from the user registry, not from config.py."""
    return [key for key, spec in _FAMILIES.items()
            if spec.get("user_registered")]


def family_labels() -> dict[str, str]:
    """Every pretrained family's detector key and display label."""
    return {key: spec["label"] for key, spec in _FAMILIES.items()}


_CACHE: dict[str, PretrainedDetector] = {}


def _family(detector_key: str) -> PretrainedDetector:
    """Return the loaded model family for a detector key, building it once."""
    if detector_key not in _CACHE:
        spec = _FAMILIES[detector_key]
        _CACHE[detector_key] = PretrainedDetector(
            family=detector_key,
            model_dir=MODELS_DIR / spec["directory"],
            word2vec_file=spec["word2vec"],
            weight_pattern="model_{vulnerability}.h5",
            dimensions=spec["dimensions"],
            vulnerabilities=spec.get("vulnerabilities"),
        )
    return _CACHE[detector_key]


_AVAILABILITY: dict[str, bool] = {}


def family_available(detector_key: str) -> bool:
    """True if this family's weights and embedding table are usable."""
    if detector_key not in _AVAILABILITY:
        try:
            _AVAILABILITY[detector_key] = _family(detector_key).available()
        except Exception:  # noqa: BLE001 - any failure means "cannot run here"
            _AVAILABILITY[detector_key] = False
    return _AVAILABILITY[detector_key]


# --- Scoring one run ---

def _covered(cwe: str | None) -> bool:
    """True if this sample's planted CWE is one the models have a head for."""
    return cwe in config.LSTM_COVERED_CWES


def _run_family(detector_key: str, run, manifest: list[dict], log,
                on_count=None) -> dict:
    """Score every sample in `manifest` with one pretrained model family."""
    spec = _FAMILIES[detector_key]
    detector = _family(detector_key)

    log.info(f"  loading {spec['label']}")
    heads = detector.vulnerabilities
    # Which config key governs this family, so the warning below points at
    # the setting a reader would actually have to change. A family registered
    # on this installation carries its own list in models.local.json.
    setting = ("config.BILSTM_VULNERABILITIES"
               if detector_key == "ml_farasat" else "models.local.json")
    log.info(f"    {len(detector.lookup)} word2vec tokens, "
             f"{len(heads)} of {len(config.LSTM_VULNERABILITIES)} "
             f"per-vulnerability model(s): {', '.join(heads)}")
    if len(heads) < len(config.LSTM_VULNERABILITIES):
        # On the record in every run log: the categories this detector was
        # never asked about cannot be counted against it, and cannot be
        # counted for it either.
        log.warning(
            f"    {spec['label']} scores {len(heads)} head(s) only, so it "
            f"cannot detect the categories the others cover. See {setting}."
        )

    # Logged because a run's timing is only interpretable if the thread
    # count is on the record, and because TensorFlow refuses a change once an
    # op has been built -- a silent "not applied" would otherwise look
    # identical to "applied".
    threading = tensorflow_report()
    device = f"GPU {threading['gpus']}" if threading.get("gpus") else "CPU"
    if threading.get("applied"):
        log.info(f"    TensorFlow: {threading['threads']} threads, {device}")
    else:
        log.info(f"    TensorFlow: {device}, "
                 f"{threading.get('detail', 'threading unchanged')}")

    predictions: list[dict] = []
    scores_by_sample: dict[str, dict[str, float]] = {}
    in_coverage: list[str] = []
    out_of_coverage: list[str] = []

    # Counted after the scan rather than at the end of the body, because the
    # body leaves early for a file too short to score and that sample is
    # finished too.
    progress = Progress(spec["label"], len(manifest), log=log, on_count=on_count)

    for entry in manifest:
        sample_id = entry["id"]
        # Coverage asks whether these models have a head for the category a
        # sample was built around, which only a flawed sample has. A safe
        # sample is neither in nor out of coverage: there is no category to
        # ask about, so counting it as "out" would understate the reach of
        # models that were in fact asked about it.
        if entry.get("label") == config.LABEL_VULNERABLE:
            (in_coverage if _covered(entry.get("cwe")) else
             out_of_coverage).append(sample_id)

        source = run.read_sample_code(entry)
        scores = detector.scan(source)
        progress.tick()
        scores_by_sample[sample_id] = {k: round(v, 4) for k, v in scores.items()}

        if not scores:
            # Too short to fill a single context window. The model has not
            # looked at this file, so record that rather than inventing a
            # verdict; evaluate.py treats a missing verdict as a miss.
            predictions.append(make_prediction(
                sample_id, False, None, 0.0,
                f"{spec['label']}: file too short to form a context window",
            ))
            continue

        strongest = max(scores, key=scores.get)
        probability = scores[strongest]
        is_vulnerable = probability >= config.LSTM_THRESHOLD

        if is_vulnerable:
            reasoning = (
                f"{spec['label']}: '{strongest}' head fired on at least one "
                f"context window (p={probability:.3f})"
            )
        else:
            reasoning = (
                f"{spec['label']}: no head reached {config.LSTM_THRESHOLD} "
                f"on any window (strongest was '{strongest}' at "
                f"{probability:.3f})"
            )

        predictions.append(make_prediction(
            sample_id,
            is_vulnerable,
            config.LSTM_CWE_MAP.get(strongest),
            probability,
            reasoning,
        ))

    progress.close()

    flagged = sum(
        1 for p in predictions
        if p["predicted_label"] == config.LABEL_VULNERABLE
    )
    log.info(f"    flagged {flagged}/{len(predictions)} samples")
    with_cwe = len(in_coverage) + len(out_of_coverage)
    log.info(f"    {len(in_coverage)}/{with_cwe} flawed samples fall in a "
             f"category these models were trained for")

    result = build_result(detector_key, predictions, {
        "model_family": spec["label"],
        "citation": spec["citation"],
        "pretrained": True,
        "threshold": config.LSTM_THRESHOLD,
        "pooling": "max over context windows (any window >= threshold)",
        # Recorded so a reader can see how much of the benchmark these models
        # were ever in a position to answer. Quoted next to the score in the
        # report; see the coverage note in this module's docstring.
        "coverage": {
            "covered_cwes": config.LSTM_COVERED_CWES,
            # Both counts are over the flawed samples only; a safe sample
            # has no category and so appears in neither.
            "samples_with_a_cwe": with_cwe,
            "samples_in_coverage": len(in_coverage),
            "samples_out_of_coverage": len(out_of_coverage),
            "out_of_coverage_ids": out_of_coverage,
        },
        "window_scores": scores_by_sample,
    })

    return result


# --- The runner entry point ---

def run_farasat(run, manifest: list[dict], log, on_count=None) -> dict:
    """Score a run with the BiLSTM (Farasat & Posegga, CODASPY 2024)."""
    return _run_family("ml_farasat", run, manifest, log, on_count=on_count)




# --- FAMILY B -- trained on this run's own samples, scored out of fold ---
# Everything below learns from the dataset it is scored on, so these numbers
# are NOT directly comparable with the static, LLM or pretrained-ML toolsets and
# must be labelled as such wherever they are printed beside them. See
# docs/methodology.md.
def _usable_folds(labels: list[int], requested: int) -> int:
    """Choose a fold count this dataset can actually support."""
    counts = np.bincount(np.asarray(labels, dtype=int))
    present = counts[counts > 0]

    if len(present) < 2:
        raise InsufficientData(
            "Only one class is present, so a classifier cannot be trained. "
            "This usually means the judging stage dropped every sample of one "
            "label."
        )

    rarest = int(present.min())
    if rarest < 2:
        raise InsufficientData(
            f"The rarest class has only {rarest} sample(s); at least 2 are "
            "needed for cross-validation. Generate a larger dataset."
        )

    return max(2, min(requested, rarest))


def _binary_predictions(features, labels: list[int], folds: int):
    """Out-of-fold binary predictions and their probabilities."""
        # `class_weight="balanced"` because judging can leave the classes
        # lopsided -- judges drop unconvincing vulnerable samples more often than
        # safe ones -- and without it the model learns to answer "safe" by
        # default. `max_iter` is raised because sparse n-gram features converge
        # slowly and the default 100 stops early with a warning.
    classifier = LogisticRegression(
        max_iter=2000, class_weight="balanced",
    )
    splitter = StratifiedKFold(n_splits=folds, shuffle=True, random_state=config.SEED or 0)

    predicted = cross_val_predict(
        classifier, features, labels, cv=splitter, method="predict"
    )
    probabilities = cross_val_predict(
        classifier, features, labels, cv=splitter, method="predict_proba"
    )
    # Column 1 is P(vulnerable); reported as the detector's confidence, which
    # for these models is a genuine calibrated-ish number rather than a
    # constant, unlike the static tools.
    return predicted, probabilities[:, 1]


def _cwe_predictions(features, labels: list[int], cwes: list[str],
                     folds: int) -> list[str | None]:
    """Out-of-fold CWE predictions for the vulnerable samples."""
    vulnerable_rows = [i for i, label in enumerate(labels) if label == 1]
    result: list[str | None] = [None] * len(labels)

    if len(vulnerable_rows) < 4:
        return result

    subset_cwes = [cwes[i] for i in vulnerable_rows]
    counts: dict[str, int] = {}
    for cwe in subset_cwes:
        counts[cwe] = counts.get(cwe, 0) + 1

    # Every class needs at least two members for a stratified split, and at
    # least two distinct classes must remain, or there is nothing to learn.
    if len(counts) < 2 or min(counts.values()) < 2:
        return result

    subset_folds = max(2, min(folds, min(counts.values())))

    # Slicing works for both a dense array and a scipy sparse matrix, so this
    # function does not need to know which representation it was handed.
    subset_features = features[vulnerable_rows]

    classifier = LogisticRegression(max_iter=2000, class_weight="balanced")
    splitter = StratifiedKFold(
        n_splits=subset_folds, shuffle=True, random_state=config.SEED or 0
    )

    try:
        predicted = cross_val_predict(
            classifier, subset_features, subset_cwes, cv=splitter
        )
    except ValueError:
        # Stratification can still fail on pathological class distributions;
        # declining to predict a category is better than failing the toolset.
        return result

    for row, cwe in zip(vulnerable_rows, predicted):
        result[row] = str(cwe)
    return result


def _assemble(detector_key: str, manifest: list[dict], features,
              labels: list[int], cwes: list[str], folds: int,
              log, extra: dict) -> dict:
    """Run both heads and package the results. Shared by both ML detectors."""
    used_folds = _usable_folds(labels, folds)
    log.info(
        f"    {len(labels)} samples, {sum(labels)} vulnerable, "
        f"{used_folds}-fold cross-validation"
    )

    predicted, probability = _binary_predictions(features, labels, used_folds)
    predicted_cwes = _cwe_predictions(features, labels, cwes, used_folds)

    predictions = []
    for index, entry in enumerate(manifest):
        is_vulnerable = bool(predicted[index])
        predictions.append(make_prediction(
            entry["id"],
            is_vulnerable,
            predicted_cwes[index] if is_vulnerable else None,
            float(probability[index]) if is_vulnerable
            else float(1.0 - probability[index]),
            "Out-of-fold prediction; this sample was excluded from the fold "
            "the model was fitted on.",
        ))

    return build_result(detector_key, predictions, {
        "cv_folds": used_folds,
        "training_samples": len(labels),
        "evaluation_protocol": "stratified k-fold cross_val_predict",
        **extra,
    })


def _dataset(run, manifest: list[dict]) -> tuple[list[str], list[int], list[str]]:
    """Read a run's samples into parallel source / label / CWE lists."""
    sources = [run.read_sample_code(entry) for entry in manifest]
    labels = [
        1 if entry["label"] == config.LABEL_VULNERABLE else 0
        for entry in manifest
    ]
    cwes = [entry.get("cwe", "unknown") for entry in manifest]
    return sources, labels, cwes


# --- Detector 1 -- lexical (TF-IDF) ---

def run_tfidf(run, manifest: list[dict], log) -> dict:
    """Train and score the lexical ML detector."""
    log.info("  training TF-IDF + Logistic Regression")

    sources, labels, cwes = _dataset(run, manifest)

    vectoriser = FeatureUnion([
        ("word", TfidfVectorizer(
            analyzer="word",
            # Python identifiers, dotted calls and keyword arguments, kept as
            # single tokens so `shell=True` is not shattered into punctuation.
            token_pattern=r"[A-Za-z_][A-Za-z0-9_.]+|[=(){}\[\]%]",
            ngram_range=(1, 2), min_df=1, sublinear_tf=True,
        )),
        ("char", TfidfVectorizer(
            analyzer="char_wb", ngram_range=(3, 5), min_df=1, sublinear_tf=True,
        )),
    ])
    features = vectoriser.fit_transform(sources)

    return _assemble(
        "ml_tfidf", manifest, features, labels, cwes,
        config.ML_CV_FOLDS, log,
        {"n_features": features.shape[1], "representation": "tf-idf n-grams"},
    )


# --- Detector 2 -- semantic (code embeddings) ---

def run_embedding(run, manifest: list[dict], log) -> dict:
    """Train and score the embedding-based ML detector."""
    log.info("  embedding samples via the judgment endpoint")

    sources, labels, cwes = _dataset(run, manifest)

    # Roughly 8k characters is a safe budget for an 8B embedding model's
    # context. The benchmark's own samples are 30-70 lines and never come
    # close; ingested GitHub files can be far larger.
    max_chars = 8000
    truncated = sum(1 for s in sources if len(s) > max_chars)
    prepared = [s[:max_chars] for s in sources]

    try:
        vectors = embed_texts(prepared)
    except ProviderError as exc:
        raise InsufficientData(
            f"Could not embed samples: {exc}"
        ) from exc

    features = np.asarray(vectors, dtype=float)
    log.info(f"    embedded {features.shape[0]} samples, dim {features.shape[1]}")

    return _assemble(
        "ml_embedding", manifest, features, labels, cwes,
        config.ML_CV_FOLDS, log,
        {
            "embedding_model": config.EMBEDDING_MODEL,
            "embedding_dim": int(features.shape[1]),
            "truncated_samples": truncated,
            "representation": "neural code embeddings",
        },
    )
