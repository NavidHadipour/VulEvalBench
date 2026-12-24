"""Stage 4 of the pipeline -- the metrics engine and cross-tool comparison.

Scores every detector in a run against the verified ground truth using one code
path, whatever toolset the detector belongs to: confusion matrix and the usual
rates, MCC and Youden's J, CWE identification, line-level localisation where
truth allows it, per-round history, and pairwise Cohen's kappa. No combined
score is reported; see docs/decisions.md.

Run with:
    python src/evaluate.py <run_id>
"""

from __future__ import annotations

import math
import re
import sys

import config
import runstore
from common import get_logger, read_json, write_json
from detectors import toolset_label

LINE = "-" * 78


# --- Metric computation ---

def detector_display_name(name: str) -> str:
    """Normalise a stored detector name for display.

    The LLM toolset writes its own row label at detection time, as
    "LLM (<model>)". Results recorded before model display names were wired
    in carry the raw endpoint id there, so an old run would print
    "LLM (gpt-6-luna)" beside a new one's "LLM (GPT-6 Luna)". Rewriting it
    here means one spelling across every run, and leaves any other detector
    name untouched.
    """
    match = re.fullmatch(r"LLM \((.+)\)", name or "")
    if not match:
        return name
    return f"LLM ({config.model_display_name(match.group(1))})"


def safe_div(numerator: float, denominator: float) -> float:
    """Divide, returning 0.0 rather than raising when the denominator is zero.
    """
    return numerator / denominator if denominator else 0.0


def score(manifest: list[dict], predictions: list[dict]) -> dict:
    """Compute the full metric block for one detector."""
    tolerance = config.LOCALISATION_TOLERANCE_LINES

    truth = {entry["id"]: entry for entry in manifest}
    # Indexed by id so lookup does not depend on a detector having preserved
    # the manifest's ordering.
    by_id = {pred["id"]: pred for pred in predictions}

    tp = fp = tn = fn = 0
    cwe_correct = 0
    # LOCALISATION -- see the block comment below the loop.
    localisable = located = localised = 0

    for sample_id, entry in truth.items():
        # Samples with no ground truth (ingested code) cannot be scored for
        # accuracy; they are handled by the agreement analysis instead.
        if entry.get("label") == config.LABEL_UNKNOWN:
            continue

        pred = by_id.get(sample_id)

        # Silence is a miss, not an exemption: without this a tool could improve
        # its score by declining on hard cases, and for a static analyser no
        # finding already means "I consider this file clean".
        predicted = pred["predicted_label"] if pred else config.LABEL_SAFE
        actual = entry["label"]

        if actual == config.LABEL_VULNERABLE:
            if predicted == config.LABEL_VULNERABLE:
                tp += 1
                # CWE and position are scored only on true positives: a missed
                # sample has no site to find, and crediting them inside a false
                # positive rewards a lucky guess about a flaw that is not there.
                if pred and pred.get("predicted_cwe") == entry["cwe"]:
                    cwe_correct += 1

                # Generated samples carry no line truth, so they are never
                # localisable; it arrives with ingested datasets, where it is
                # the span a security fix removed.
                truth_lines = entry.get("vulnerable_lines") or []
                if truth_lines:
                    localisable += 1
                    predicted_lines = (pred.get("predicted_lines") or []
                                       if pred else [])
                    if predicted_lines:
                        located += 1
                        if any(abs(p - t) <= tolerance
                               for p in predicted_lines
                               for t in truth_lines):
                            localised += 1
            else:
                fn += 1
        else:
            if predicted == config.LABEL_VULNERABLE:
                fp += 1
            else:
                tn += 1

    precision = safe_div(tp, tp + fp)
    recall = safe_div(tp, tp + fn)
    specificity = safe_div(tn, tn + fp)
    cwe_accuracy = safe_div(cwe_correct, tp)

    # Three counts rather than one ratio, because one number cannot tell the
    # two ways of scoring zero apart: accuracy 0.0 with `located` 0 means the
    # detector never reports positions, the same 0.0 with `located` high means
    # it does and they are wrong. No precision figure -- truth taken from a fix
    # commit is a lower bound, because the commit also carries refactoring and
    # cleanup, the largest single source of label error in BigVul.
    localisation_accuracy = safe_div(localised, localisable)

    # Matthews Correlation Coefficient. The denominator is the square root of
    # the product of all four marginals; when any marginal is zero the
    # coefficient is conventionally defined as 0, which is what safe_div gives.
    mcc_denominator = math.sqrt(
        float((tp + fp) * (tp + fn) * (tn + fp) * (tn + fn))
    )
    mcc = safe_div(float(tp * tn - fp * fn), mcc_denominator)

    metrics = {
        "tp": tp, "fp": fp, "tn": tn, "fn": fn,
        "scored_samples": tp + fp + tn + fn,
        "accuracy": safe_div(tp + tn, tp + tn + fp + fn),
        "precision": precision,       # of everything flagged, how much was real
        "recall": recall,             # of everything real, how much was caught
        "specificity": specificity,   # of everything safe, how much was cleared
        "f1": safe_div(2 * precision * recall, precision + recall),
        "mcc": mcc,
        "youden_j": recall + specificity - 1.0,
        "cwe_accuracy": cwe_accuracy,
        "cwe_correct": cwe_correct,
        "localisable": localisable,
        "localisation_reported": located,
        "localised": localised,
        "localisation_accuracy": localisation_accuracy,
    }
    return metrics


def per_cwe(manifest: list[dict], predictions: list[dict]) -> dict[str, dict]:
    """Break detection performance down by vulnerability category."""
    by_id = {pred["id"]: pred for pred in predictions}
    stats: dict[str, dict] = {}

    for entry in manifest:
        if entry.get("label") != config.LABEL_VULNERABLE:
            continue

        # setdefault creates the row the first time a CWE is seen, so the
        # categories present are discovered from the data rather than assumed
        # from config -- the table stays correct when the CWE list changes.
        row = stats.setdefault(
            entry["cwe"], {"total": 0, "detected": 0, "named": 0}
        )
        row["total"] += 1

        pred = by_id.get(entry["id"])
        if pred and pred["predicted_label"] == config.LABEL_VULNERABLE:
            row["detected"] += 1
            if pred.get("predicted_cwe") == entry["cwe"]:
                row["named"] += 1

    return stats


# --- Pairwise agreement ---

def cohens_kappa(labels_a: list[str], labels_b: list[str]) -> float:
    """Chance-corrected agreement between two detectors' verdicts."""
    if not labels_a or len(labels_a) != len(labels_b):
        return 0.0

    total = len(labels_a)
    observed = sum(1 for a, b in zip(labels_a, labels_b) if a == b) / total

    # Expected agreement from the marginal rates of each label.
    expected = 0.0
    for label in (config.LABEL_VULNERABLE, config.LABEL_SAFE):
        rate_a = labels_a.count(label) / total
        rate_b = labels_b.count(label) / total
        expected += rate_a * rate_b

    if abs(1.0 - expected) < 1e-12:
        return 1.0 if observed == 1.0 else 0.0
    return (observed - expected) / (1.0 - expected)


def agreement_matrix(manifest: list[dict],
                     results: list[dict]) -> list[dict]:
    """Cohen's kappa for every pair of detectors."""
    sample_ids = [entry["id"] for entry in manifest]

    # Align every detector's verdicts to the same sample order, filling a
    # missing verdict with "not vulnerable" exactly as `score` does, so kappa
    # and the confusion matrix describe the same behaviour.
    aligned: dict[str, list[str]] = {}
    for result in results:
        by_id = {p["id"]: p["predicted_label"] for p in result["predictions"]}
        aligned[result["detector"]] = [
            by_id.get(sample_id, config.LABEL_SAFE) for sample_id in sample_ids
        ]

    names = list(aligned)
    pairs = []
    for index, name_a in enumerate(names):
        for name_b in names[index + 1:]:
            labels_a, labels_b = aligned[name_a], aligned[name_b]
            pairs.append({
                "detector_a": name_a,
                "detector_b": name_b,
                "kappa": cohens_kappa(labels_a, labels_b),
                "raw_agreement": safe_div(
                    sum(1 for a, b in zip(labels_a, labels_b) if a == b),
                    len(labels_a),
                ),
            })
    return pairs


# --- Report assembly ---

def score_round(manifest: list[dict], results: list[dict]) -> list[dict]:
    """Score one detection pass: the standard metrics for each detector in it.
    """
    rows = []
    for result in results:
        metrics = score(manifest, result["predictions"])
        rows.append({
            "name": detector_display_name(
                result.get("detector", result.get("detector_key", "?"))),
            "key": result.get("detector_key", ""),
            "toolset": result.get("detector_type", ""),
            "tp": metrics["tp"], "fp": metrics["fp"],
            "fn": metrics["fn"], "tn": metrics["tn"],
            "accuracy": metrics["accuracy"],
            "precision": metrics["precision"],
            "recall": metrics["recall"],
            "f1": metrics["f1"],
            "mcc": metrics["mcc"],
            "youden_j": metrics["youden_j"],
            "cwe_accuracy": metrics["cwe_accuracy"],
        })
    return sorted(rows, key=lambda r: r["f1"], reverse=True)


def build_rounds(run, manifest: list[dict], current: list[dict],
                 current_round_id: str | None = None) -> list[dict]:
    """Score the current pass and every earlier one, newest first."""
    sample_count = len(manifest)
    archive = {meta["round_id"]: meta for meta in run.list_detection_rounds()}

    if not current:
        current_label = "no detectors selected -- run detection to score them"
    elif current_round_id:
        current_label = (archive.get(current_round_id, {}).get("label")
                         or "latest pass")
    else:
        current_label = "latest pass"

    rounds = [{
        "round_id": "current",
        "is_current": True,
        # The round this pass was read from, so a reader can match the table
        # against a directory under 03_detection/rounds/.
        "source_round_id": current_round_id,
        "label": current_label,
        "archived_at": None,
        "sample_count": sample_count,
        "comparable": True,
        "detectors": score_round(manifest, current),
    }]

    for meta in archive.values():
        if current_round_id and meta["round_id"] == current_round_id:
            continue
        results = run.detection_results_for_round(meta["round_id"])
        if not results:
            continue

        scored = score_round(manifest, results)

        # A round is archived by copying the live detection files, so the newest
        # archive duplicates the pass that just ran. Shown as an "earlier pass"
        # it would offer the current numbers back as their own history, so it is
        # dropped here -- the text report reads the same list.
        if _same_scores(scored, rounds[0]["detectors"]):
            continue
        archived_count = meta.get("sample_count")
        comparable = archived_count in (None, sample_count)
        rounds.append({
            "round_id": meta["round_id"],
            "is_current": False,
            "label": meta.get("label", ""),
            "archived_at": meta.get("archived_at"),
            "sample_count": archived_count,
            "comparable": comparable,
            "detectors": scored,
        })
    return rounds


def _same_scores(left: list[dict], right: list[dict]) -> bool:
    """True if two scored passes hold the same detectors with the same counts.
    """
    def matrix(rows: list[dict]) -> dict:
        return {
            row.get("name"): (row.get("tp"), row.get("fp"),
                              row.get("fn"), row.get("tn"))
            for row in rows
        }

    return len(left) == len(right) and matrix(left) == matrix(right)


def build_baseline(run) -> dict | None:
    """The scores of the run this one was derived from, for a direct contrast.
    """
    parent_id = run.metadata().get("derived_from")
    if not parent_id or not runstore.is_valid_run_id(parent_id):
        return None

    try:
        parent = runstore.load_run(parent_id)
    except (SystemExit, OSError, ValueError):
        return None

    report_file = parent.evaluation_report_file
    if not report_file.exists():
        return None

    try:
        stored = read_json(report_file)
    except (OSError, ValueError):
        return None

    rows = stored.get("ranking") or []
    if not rows:
        return None

    # Older reports predate some columns. Fill them rather than letting the
    # template render "undefined" in a rendered table.
    normalised = []
    for row in rows:
        normalised.append({
            "name": row.get("name", "?"),
            # Rounds archived before the rename carry "arm".
            "toolset": row.get("toolset", row.get("arm", "")),
            **{key: row.get(key, 0) for key in (
                "tp", "fp", "fn", "tn", "accuracy", "precision", "recall",
                "f1", "mcc", "youden_j", "cwe_accuracy",
            )},
        })

    return {
        "run_id": parent_id,
        "label": parent.metadata().get("label", ""),
        "perturbations": run.metadata().get("perturbations", []),
        "detectors": normalised,
    }


def build_report(run_id: str) -> dict:
    """Assemble the complete evaluation for one run as serialisable data."""
    run = runstore.load_run(run_id)
    manifest = run.read_verified_manifest()
    meta = run.metadata()

    detection_stale = bool(meta.get("detection_stale_after_judging"))
    archive = run.list_detection_rounds()
    current_round = (None if detection_stale
                     else (archive[0] if archive else None))
    current_round_id = current_round["round_id"] if current_round else None
    results = (run.detection_results_for_round(current_round_id)
               if current_round_id else [])

    # "This pass" is the newest archived round, not the flat detection
    # directory, which holds the newest file per tool across every pass. A pass
    # that selected no detectors archives no round, so the newest round may
    # belong to an earlier one; `detection_stale_after_judging` answers that.
    # The fallback covers runs with no rounds recorded. See docs/operations.md.
    if not results and not detection_stale:
        current_round_id = None
        results = run.detection_results()

    detection_pending = not results

    if not manifest:
        raise SystemExit(f"Run {run_id} has no samples to score.")
    if not results and not archive:
        raise SystemExit(
            f"Run {run_id} has no detector results. Run 'python src/detect.py "
            f"{run_id}' first."
        )

    labelled = [
        e for e in manifest if e.get("label") != config.LABEL_UNKNOWN
    ]
    vulnerable = sum(
        1 for e in labelled if e["label"] == config.LABEL_VULNERABLE
    )

    dataset = {
        "run_id": run_id,
        "source": meta.get("source", "generated"),
        "total_samples": len(manifest),
        "labelled_samples": len(labelled),
        "vulnerable": vulnerable,
        "safe": len(labelled) - vulnerable,
        "cwes": sorted({e["cwe"] for e in labelled if e.get("cwe")}),
        "contexts": sorted({e.get("context", "") for e in labelled} - {""}),
        "generator_model": meta.get("generator_model", "unknown"),
        "judges": meta.get("judges", []),
        "generated_samples": meta.get("generated_samples"),
        "dropped_by_judging": meta.get("dropped_samples"),
    }

    labelled_ids = {entry["id"] for entry in labelled}

    detectors = []
    for result in results:
        metrics = score(labelled, result["predictions"])

        covered = sum(
            1 for pred in result["predictions"] if pred["id"] in labelled_ids
        )
        coverage = safe_div(covered, len(labelled))

        # The fraction of scored samples this detector answered at all. `score`
        # treats a missing verdict as "not vulnerable", which rewards a stale
        # file: re-judging changes which samples are admitted, and the old file
        # is credited with a correct "safe" call on each one it never saw. An
        # unlabelled run has nothing to cover, so staleness cannot arise.
        stale = bool(labelled) and coverage < 1.0

        # A detector may carry a second prediction set scored under the strict
        # exact-CWE policy (the static tools do), so the hierarchy rule can
        # never be mistaken for the only number available.
        metrics_strict = None
        if result.get("predictions_strict"):
            metrics_strict = score(labelled, result["predictions_strict"])

        detectors.append({
            "coverage": coverage,
            "covered_samples": covered,
            "is_stale": stale,
            "metrics_strict": metrics_strict,
            "name": detector_display_name(result["detector"]),
            "key": result.get("detector_key", ""),
            "toolset": result.get("detector_type", "unknown"),
            "model": result.get("model", ""),
            "runtime_seconds": result.get("runtime_seconds"),
            "metrics": metrics,
            "per_cwe": per_cwe(labelled, result["predictions"]),
            # Detector-specific extras, surfaced so the report explains a
            # result rather than only stating it.
            "notes": {
                key: result[key] for key in (
                    "findings_total", "findings_in_scope",
                    "scoped_to_benchmark_cwes", "cv_folds",
                    "evaluation_protocol", "embedding_dim", "tool_version",
                ) if key in result
            },
        })

    # Ordered by F1 purely so the summary table is stable and readable --
    # this is a sort order, not a score. Ties keep their input order, which is
    # alphabetical by filename, so the table is deterministic across runs.
    ranking = sorted(
        detectors, key=lambda d: d["metrics"]["f1"], reverse=True
    )

    # Per-sample detail, with every detector's verdict aligned to one row.
    indexed = [
        {p["id"]: p for p in result["predictions"]} for result in results
    ]
    samples = []
    for entry in manifest:
        verdicts = []
        for by_id in indexed:
            pred = by_id.get(entry["id"])
            if pred is None:
                verdicts.append(None)
            else:
                verdicts.append({
                    **pred,
                    # Precomputed so templates do not have to know how
                    # correctness is defined.
                    "correct": (
                        None if entry.get("label") == config.LABEL_UNKNOWN
                        else pred["predicted_label"] == entry["label"]
                    ),
                })
        samples.append({**entry, "verdicts": verdicts})

    return {
        "run": meta,
        "dataset": dataset,
        "detection_pending": detection_pending,
        "detectors": detectors,
        "ranking": [
            {
                "rank": position,
                "name": d["name"] + (" [STALE]" if d.get("is_stale") else ""),
                "toolset": d["toolset"],
                "coverage": d["coverage"],
                "tp": d["metrics"]["tp"],
                "fp": d["metrics"]["fp"],
                "fn": d["metrics"]["fn"],
                "tn": d["metrics"]["tn"],
                "accuracy": d["metrics"]["accuracy"],
                "precision": d["metrics"]["precision"],
                "recall": d["metrics"]["recall"],
                "f1": d["metrics"]["f1"],
                "mcc": d["metrics"]["mcc"],
                "youden_j": d["metrics"]["youden_j"],
                "cwe_accuracy": d["metrics"]["cwe_accuracy"],
            }
            for position, d in enumerate(ranking, start=1)
        ],
        "rounds": build_rounds(run, manifest, results, current_round_id),
        # Present only on a derived run: the scores of the run it came from,
        # so the change is readable without opening two pages.
        "baseline": build_baseline(run),
        "agreement": agreement_matrix(manifest, results),
        "samples": samples,
    }


def evaluate_run(run_id: str, on_progress=None) -> dict:
    """Build the report, write it into the run directory, and return it."""
    run = runstore.load_run(run_id)
    log = get_logger(run_id, on_progress)

    log.info("")
    log.info("=== Stage 4: evaluation ===")

    report = build_report(run_id)

    write_json(run.evaluation_report_file, report)
    write_json(run.comparison_report_file, {
        "run_id": run_id,
        "dataset": report["dataset"],
        "ranking": report["ranking"],
        "agreement": report["agreement"],
    })
    run.comparison_text_file.write_text(
        render_report(report), encoding="utf-8"
    )

    run.update_metadata(status="evaluated")
    log.info(
        f"Scored {len(report['detectors'])} detector(s) over "
        f"{report['dataset']['labelled_samples']} labelled samples"
    )
    log.info(f"Wrote {run.comparison_report_file.name} and "
             f"{run.comparison_text_file.name}")

    return report



# --- Text rendering ---
# Plain ASCII on purpose: the Windows console defaults to the cp1252 code page
# and raises UnicodeEncodeError on box-drawing characters.
def render_report(report: dict) -> str:
    """Render the report as plain text, for the terminal and the .txt file."""
    out: list[str] = []
    dataset = report["dataset"]

    out.append(LINE)
    out.append(f"BENCHMARK RUN: {dataset['run_id']}")
    out.append(LINE)
    out.append(f"Source           : {dataset['source']}")
    out.append(
        f"Samples          : {dataset['labelled_samples']} labelled "
        f"({dataset['vulnerable']} vulnerable / {dataset['safe']} safe)"
    )
    # Only meaningful when judges actually ran. An ingested run has a
    # generated_samples count but was never judged, and printing "0 admitted"
    # for it would suggest every sample had been rejected.
    if dataset.get("judges") and dataset.get("generated_samples"):
        out.append(
            f"Judging          : {dataset['generated_samples']} generated, "
            f"{dataset.get('dropped_by_judging') or 0} dropped, "
            f"{dataset['labelled_samples']} admitted"
        )
    out.append(
        f"CWE categories   : {len(dataset['cwes'])}  "
        f"({', '.join(dataset['cwes']) if dataset['cwes'] else 'none'})"
    )
    out.append("Generator        : "
               f"{config.model_display_name(dataset['generator_model'])}")
    if dataset.get("judges"):
        out.append("Judges           : " + ", ".join(
            config.model_display_name(j) for j in dataset["judges"]))

    # An unlabelled run (ingested code) has nothing to be accurate against, so
    # every rate below comes out as 0.000. Said plainly, because a column of
    # zeroes reads like "this tool scored nothing".
    unlabelled = dataset["labelled_samples"] == 0
    if unlabelled:
        out.append("")
        out.append("  NOTE: this run has no ground-truth labels, so accuracy,")
        out.append("        precision, recall, F1 and MCC are NOT")
        out.append("        meaningful and are shown as 0.000 only because the")
        out.append("        formulas divide by zero. The pairwise agreement")
        out.append("        section below IS valid -- it needs no reference")
        out.append("        answer -- as is each tool's raw flag rate.")

    # Said once, at the top. Every per-detector block below is empty in this
    # case, and a reader who scrolled straight to an absent table would have
    # no way to tell "nothing ran" from "the report broke".
    if report.get("detection_pending"):
        out.append("")
        out.append("  NOTE: no detector has run against the current labels,")
        out.append("        so this pass has no scores. Any earlier pass is")
        out.append("        listed below, measured on the sample set that was")
        out.append("        admitted at the time. Run detection for this run")
        out.append("        to score the tools on the labels in force now.")

    # --- per-detector blocks ------------------------------------------------
    for detector in report["detectors"]:
        m = detector["metrics"]
        out.append("")
        out.append(LINE)
        out.append(f"DETECTOR: {detector['name']}   "
                   f"[{toolset_label(detector['toolset'])} toolset]")
        if detector.get("is_stale"):
            out.append(
                f"  *** STALE: only {detector['covered_samples']}/"
                f"{dataset['labelled_samples']} samples have a verdict "
                f"({detector['coverage']:.0%} coverage). The rest are counted "
                "as 'not vulnerable', so these metrics FLATTER this detector. "
                "Re-run detection for this run."
            )
        if unlabelled:
            flagged = sum(
                1 for sample in report["samples"]
                for verdict in [sample["verdicts"][
                    report["detectors"].index(detector)]]
                if verdict and verdict["predicted_label"] == config.LABEL_VULNERABLE
            )
            out.append(
                f"  Flagged {flagged}/{len(report['samples'])} files. "
                "No ground truth, so the rates below are not meaningful."
            )
        out.append(LINE)
        out.append("  Confusion matrix            Predicted")
        out.append("                        vulnerable      safe")
        out.append(f"    Actual vulnerable {m['tp']:>10} {m['fn']:>9}")
        out.append(f"    Actual safe       {m['fp']:>10} {m['tn']:>9}")
        out.append("")
        out.append(f"    Accuracy               {m['accuracy']:.3f}")
        out.append(f"    Precision              {m['precision']:.3f}")
        out.append(f"    Recall                 {m['recall']:.3f}")
        out.append(f"    F1-score               {m['f1']:.3f}")
        out.append(f"    MCC                    {m['mcc']:+.3f}")
        out.append(f"    Youden's J             {m['youden_j']:+.3f}")
        out.append(
            f"    CWE identification     {m['cwe_accuracy']:.3f}  "
            f"({m['cwe_correct']}/{m['tp']} correctly categorised)"
        )
        # Printed only for runs carrying line-level ground truth; a generated
        # run has none, and a row of zeros there would read as a failure
        # rather than as a question that was never asked.
        if m.get("localisable"):
            out.append(
                f"    Localisation           "
                f"{m['localisation_accuracy']:.3f}  "
                f"({m['localised']}/{m['localisable']} pointed within "
                f"{config.LOCALISATION_TOLERANCE_LINES} line(s))"
            )
            if not m["localisation_reported"]:
                out.append(
                    "      this detector reports no line numbers, so the "
                    "0.000 above means 'did not say', not 'said wrongly'"
                )
            elif m["localisation_reported"] < m["localisable"]:
                out.append(
                    f"      named a line for {m['localisation_reported']} of "
                    f"{m['localisable']}; the rest gave a verdict only"
                )

        # Side-by-side with the strict exact-CWE policy, where available.
        strict = detector.get("metrics_strict")
        if strict:
            same = (strict["tp"] == m["tp"] and strict["fp"] == m["fp"])
            out.append("")
            out.append(
                "    CWE scope policy       hierarchy (shown above) vs strict"
            )
            out.append(
                f"      strict exact-match   TP={strict['tp']} FP={strict['fp']} "
                f"TN={strict['tn']} FN={strict['fn']}  "
                f"F1={strict['f1']:.3f}  MCC={strict['mcc']:+.3f}"
            )
            if same:
                out.append(
                    "      (identical -- the hierarchy rule changed nothing "
                    "for this tool on this run)"
                )

        if detector["per_cwe"]:
            out.append("")
            out.append("  Per-CWE detection")
            out.append(f"    {'CWE':<10} {'name':<40} {'detected':>9} {'named':>7}")
            for cwe in sorted(detector["per_cwe"]):
                row = detector["per_cwe"][cwe]
                name = config.CWE_NAMES.get(cwe, "")[:39]
                out.append(
                    f"    {cwe:<10} {name:<40} "
                    f"{row['detected']}/{row['total']:<7} {row['named']}/{row['total']}"
                )

    # --- summary table ------------------------------------------------------
    # The standard confusion matrix and the measures derived from it, one row
    # per detector. No combined score: see the module docstring for why.
    out.append("")
    out.append(LINE)
    out.append("RESULTS -- all detectors, this round")
    out.append(LINE)
    out.append(
        f"  {'detector':<32}{'toolset':<8}"
        f"{'TP':>4}{'FP':>4}{'FN':>4}{'TN':>4}"
        f"{'Acc':>8}{'Prec':>7}{'Rec':>7}{'F1':>7}{'MCC':>8}{'CWE':>7}"
    )
    for row in report["ranking"]:
        out.append(
            f"  {row['name'][:31]:<32}{toolset_label(row['toolset']):<8}"
            f"{row['tp']:>4}{row['fp']:>4}{row['fn']:>4}{row['tn']:>4}"
            f"{row['accuracy']:>8.3f}{row['precision']:>7.3f}"
            f"{row['recall']:>7.3f}{row['f1']:>7.3f}"
            f"{row['mcc']:>+8.3f}{row['cwe_accuracy']:>7.3f}"
        )
    out.append("")
    out.append(
        "  Acc=accuracy  Prec=precision  Rec=recall"
    )
    out.append(
        "  MCC=Matthews correlation (-1..+1, 0=chance)  "
        "CWE=correct category among true positives"
    )
    out.append(
        "  Rows are ordered by F1 for readability only -- that is a sort "
        "order, not a score."
    )

    # --- baseline -----------------------------------------------------------
    # Only on a derived run, where the question is how far the scores moved.
    baseline = report.get("baseline")
    if baseline:
        current = {row["name"]: row for row in report["ranking"]}
        out.append("")
        out.append(LINE)
        out.append(f"CHANGE FROM {baseline['run_id']}")
        out.append(LINE)
        if baseline.get("perturbations"):
            out.append(f"  applied: {', '.join(baseline['perturbations'])}")
        out.append(
            f"  {'detector':<32}{'F1 before':>10}{'F1 now':>8}{'change':>8}"
            f"{'MCC before':>12}{'MCC now':>9}{'change':>8}"
        )
        for row in baseline["detectors"]:
            now = current.get(row["name"])
            if not now:
                continue
            out.append(
                f"  {row['name'][:31]:<32}"
                f"{row['f1']:>10.3f}{now['f1']:>8.3f}"
                f"{now['f1'] - row['f1']:>+8.3f}"
                f"{row['mcc']:>+12.3f}{now['mcc']:>+9.3f}"
                f"{now['mcc'] - row['mcc']:>+8.3f}"
            )

    # --- rounds -------------------------------------------------------------
    # Only worth printing when there is something to compare against.
    rounds = report.get("rounds", [])
    if len(rounds) > 1:
        out.append("")
        out.append(LINE)
        out.append(f"ROUND COMPARISON -- {len(rounds)} passes over this run")
        out.append(LINE)
        out.append(
            "  Each pass is scored against the same verified samples, so the "
            "rows are directly"
        )
        out.append("  comparable unless marked otherwise.")
        for entry in rounds:
            out.append("")
            heading = (
                "  current pass" if entry["is_current"]
                else f"  {entry['round_id']}"
            )
            if entry.get("archived_at"):
                heading += f"   archived {entry['archived_at'][:19].replace('T', ' ')}"
            out.append(heading)
            if entry.get("label") and not entry["is_current"]:
                out.append(f"      note: {entry['label']}")
            if not entry.get("comparable", True):
                out.append(
                    f"      [NOT COMPARABLE] scored on {entry['sample_count']} "
                    f"samples, this report uses {len(report['samples'])} -- "
                    "the run was re-judged in between."
                )
            out.append(
                f"      {'detector':<32}{'TP':>4}{'FP':>4}{'FN':>4}{'TN':>4}"
                f"{'Acc':>8}{'Prec':>7}{'Rec':>7}{'F1':>7}{'MCC':>8}"
            )
            for row in entry["detectors"]:
                out.append(
                    f"      {row['name'][:31]:<32}"
                    f"{row['tp']:>4}{row['fp']:>4}{row['fn']:>4}{row['tn']:>4}"
                    f"{row['accuracy']:>8.3f}{row['precision']:>7.3f}"
                    f"{row['recall']:>7.3f}{row['f1']:>7.3f}"
                    f"{row['mcc']:>+8.3f}"
                )

    # --- agreement ----------------------------------------------------------
    if report["agreement"]:
        out.append("")
        out.append("  Pairwise agreement (Cohen's kappa; 1.0 identical, 0.0 chance)")
        for pair in report["agreement"]:
            out.append(
                f"    {pair['detector_a'][:28]:<30} vs "
                f"{pair['detector_b'][:28]:<30} "
                f"kappa={pair['kappa']:+.3f}  raw={pair['raw_agreement']:.2f}"
            )

    # --- per-sample detail --------------------------------------------------
    out.append("")
    out.append(LINE)
    out.append("PER-SAMPLE DETAIL")
    out.append(LINE)
    header = f"{'sample':<12}{'CWE':<10}{'diff':<8}{'truth':<7}"
    for detector in report["detectors"]:
        header += f"{detector['name'][:11]:<13}"
    out.append(header)

    for sample in report["samples"]:
        # Upper case for vulnerable, lower for safe: the eye picks out the
        # positive class without reading the word.
        truth = (
            "VULN" if sample.get("label") == config.LABEL_VULNERABLE
            else "safe" if sample.get("label") == config.LABEL_SAFE
            else "?"
        )
        row = (
            f"{sample['id']:<12}{(sample.get('cwe') or '-'):<10}"
            f"{str(sample.get('difficulty') or '-')[:6]:<8}{truth:<7}"
        )
        for verdict in sample["verdicts"]:
            if verdict is None:
                cell = "-"
            else:
                guess = (
                    "VULN" if verdict["predicted_label"] == config.LABEL_VULNERABLE
                    else "safe"
                )
                mark = (
                    "" if verdict["correct"] is None
                    else " ok" if verdict["correct"] else " XX"
                )
                cell = f"{guess}{mark}"
            row += f"{cell:<13}"
        out.append(row)

    out.append("")
    out.append(LINE)
    out.append(
        f"Scored {len(report['detectors'])} detector(s) over "
        f"{dataset['labelled_samples']} labelled samples."
    )
    out.append(LINE)
    return "\n".join(out)


def main() -> None:
    """Evaluate a run named on the command line, or the most recent one."""
    if len(sys.argv) > 1:
        run_id = sys.argv[1]
    else:
        latest = runstore.latest_run()
        if latest is None:
            raise SystemExit("No runs found. Run 'python src/generate.py' first.")
        run_id = latest.run_id
        print(f"No run id given; using the most recent: {run_id}")

    report = evaluate_run(run_id)
    print(render_report(report))


if __name__ == "__main__":
    main()
