"""Stage 2c -- optional dataset balancing, by label and by vulnerability class.

Runs after judging and only ever drops samples, never synthesises or relabels
them, so a balanced run stays a subset of verified data. Every sample is
independent, so which ones are dropped is decided by a seeded shuffle alone.
See docs/decisions.md for the tolerances.
"""

from __future__ import annotations

import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import config
import runstore
from common import get_logger, write_json

# A split closer than this to perfect is left alone: dropping a sample to turn
# 50.4% into 50.0% costs real data for a difference no metric can see. Two
# percentage points tolerates a gap of 7 samples on a 354-sample run.
LABEL_TOLERANCE = 0.02


def _cell(entry: dict) -> tuple[str, str]:
    """The (class, label) cell a sample belongs to."""
    return (entry.get("cwe") or "(none)", entry.get("label") or "(none)")




def report(manifest: list[dict]) -> dict:
    """Measure how balanced a manifest is. Pure; drops nothing."""
    total = len(manifest)
    labels = Counter(entry.get("label") or "(none)" for entry in manifest)
    classes = Counter(entry.get("cwe") or "(none)" for entry in manifest)
    cells = Counter(_cell(entry) for entry in manifest)

    vulnerable = labels.get(config.LABEL_VULNERABLE, 0)
    safe = labels.get(config.LABEL_SAFE, 0)
    unknown = labels.get(config.LABEL_UNKNOWN, 0)

    # max/min over the classes present. 1.0 is perfectly even; absent classes
    # are not counted, because a class with no samples is a coverage question
    # rather than a balance one and conflating them would report infinity.
    counts = sorted(classes.values())
    class_ratio = (counts[-1] / counts[0]) if counts and counts[0] else 0.0

    return {
        "total": total,
        "labels": dict(labels),
        "vulnerable": vulnerable,
        "safe": safe,
        "unknown": unknown,
        # Share of the labelled half that is vulnerable. 0.5 is balanced.
        "vulnerable_share": (vulnerable / (vulnerable + safe)
                             if (vulnerable + safe) else 0.0),
        "label_gap": abs(vulnerable - safe),
        "label_balanced": (
            abs(vulnerable - safe) <= LABEL_TOLERANCE * max(total, 1)
        ),
        "classes": dict(classes),
        "class_count": len(classes),
        "class_ratio": class_ratio,
        "class_balanced": len(counts) <= 1 or class_ratio <= 1.0 + 1e-9,
        "cells": {f"{cwe}|{label}": n for (cwe, label), n in cells.items()},
    }


def format_report(data: dict, title: str) -> list[str]:
    """The short human-readable form, for the log and the terminal."""
    lines = [f"  {title}"]
    lines.append(
        f"    {data['total']} sample(s): "
        f"{data['vulnerable']} vulnerable / {data['safe']} safe"
        + (f" / {data['unknown']} unlabelled" if data["unknown"] else "")
    )
    if data["vulnerable"] or data["safe"]:
        lines.append(
            f"    label split {data['vulnerable_share']:.1%} vulnerable"
            f"  (gap {data['label_gap']})"
            f"  {'balanced' if data['label_balanced'] else 'IMBALANCED'}"
        )
    if data["class_count"]:
        spread = ", ".join(
            f"{cwe} {n}" for cwe, n in sorted(
                data["classes"].items(), key=lambda kv: (-kv[1], kv[0])
            )
        )
        lines.append(
            f"    {data['class_count']} class(es), "
            f"max/min {data['class_ratio']:.2f}  "
            f"{'balanced' if data['class_balanced'] else 'IMBALANCED'}"
        )
        lines.append(f"      {spread}")
    return lines


def _drop_to(candidates: list[dict], keep: int,
             rng: random.Random) -> list[dict]:
    """Choose `keep` of `candidates` at random.

    Samples are independent, so there is nothing to prefer between them: a
    seeded shuffle is the whole selection rule, and it keeps the choice
    reproducible.
    """
    if keep >= len(candidates):
        return list(candidates)

    ordered = list(candidates)
    rng.shuffle(ordered)
    return ordered[:keep]


def balance_labels(manifest: list[dict],
                   rng: random.Random) -> tuple[list[dict], dict]:
    """Make the vulnerable and safe counts equal."""
    before = report(manifest)
    if before["label_balanced"]:
        return list(manifest), {
            "step": "labels", "applied": False,
            "reason": (
                f"already within tolerance: gap {before['label_gap']} of "
                f"{before['total']} (<= {LABEL_TOLERANCE:.0%})"
            ),
            "dropped": 0,
        }

    target = min(before["vulnerable"], before["safe"])

    vulnerable = [e for e in manifest
                  if e.get("label") == config.LABEL_VULNERABLE]
    safe = [e for e in manifest if e.get("label") == config.LABEL_SAFE]
    other = [e for e in manifest
             if e.get("label") not in (config.LABEL_VULNERABLE,
                                       config.LABEL_SAFE)]

    kept_ids = {e["id"] for e in _drop_to(vulnerable, target, rng)}
    kept_ids |= {e["id"] for e in _drop_to(safe, target, rng)}
    kept_ids |= {e["id"] for e in other}

    # Filtered against the original order so the manifest stays stably
    # ordered -- the shuffle above decides *which* samples survive, not what
    # order they are written in.
    kept = [e for e in manifest if e["id"] in kept_ids]
    return kept, {
        "step": "labels", "applied": True,
        "reason": f"equalised to {target} per label",
        "dropped": len(manifest) - len(kept),
    }


def balance_classes(manifest: list[dict], rng: random.Random,
                    keep_labels_even: bool) -> tuple[list[dict], dict]:
    """Make every vulnerability class the same size."""
    labelled = [e for e in manifest
                if e.get("label") in (config.LABEL_VULNERABLE,
                                      config.LABEL_SAFE)]
    other = [e for e in manifest if e not in labelled]

    if not labelled:
        return list(manifest), {
            "step": "classes", "applied": False,
            "reason": "no labelled samples to balance",
            "dropped": 0,
        }

    by_class: dict[str, list[dict]] = {}
    for entry in labelled:
        by_class.setdefault(entry.get("cwe") or "(none)", []).append(entry)

    if len(by_class) <= 1:
        return list(manifest), {
            "step": "classes", "applied": False,
            "reason": f"only {len(by_class)} class present; nothing to even out",
            "dropped": 0,
        }

    kept_ids: set[str] = {e["id"] for e in other}
    excluded: list[str] = []

    if keep_labels_even:
        # Grid target: the smallest (class, label) cell across all classes.
        cells: dict[tuple[str, str], list[dict]] = {}
        for entry in labelled:
            cells.setdefault(_cell(entry), []).append(entry)

        # A class missing one of the two labels entirely cannot be made even
        # within itself at any size above zero, so it is dropped as a whole
        # and named, rather than collapsing every other class to zero.
        usable = []
        for cwe in by_class:
            v = len(cells.get((cwe, config.LABEL_VULNERABLE), []))
            s = len(cells.get((cwe, config.LABEL_SAFE), []))
            if v and s:
                usable.append(cwe)
            else:
                excluded.append(cwe)

        if not usable:
            return list(manifest), {
                "step": "classes", "applied": False,
                "reason": "no class has both a vulnerable and a safe sample",
                "dropped": 0,
            }

        target = min(
            min(len(cells.get((cwe, config.LABEL_VULNERABLE), [])),
                len(cells.get((cwe, config.LABEL_SAFE), [])))
            for cwe in usable
        )
        # Each (class, label) cell is filled independently, which is the
        # whole rule now that samples are generated independently: there is no
        # structure across cells left to preserve.
        for cwe in usable:
            for want in (config.LABEL_VULNERABLE, config.LABEL_SAFE):
                kept_ids |= {
                    e["id"] for e in
                    _drop_to(cells.get((cwe, want), []), target, rng)
                }
        detail = f"equalised to {target} per class per label"
    else:
        target = min(len(group) for group in by_class.values())
        for group in by_class.values():
            kept_ids |= {
                e["id"] for e in _drop_to(group, target, rng)
            }
        detail = f"equalised to {target} per class"

    kept = [e for e in manifest if e["id"] in kept_ids]
    note = {
        "step": "classes", "applied": True,
        "reason": detail,
        "dropped": len(manifest) - len(kept),
    }
    if excluded:
        note["excluded_classes"] = sorted(excluded)
        note["reason"] += (
            f"; dropped {len(excluded)} class(es) with only one label present"
        )
    return kept, note


def balance_run(run_id: str, by_label: bool = False, by_class: bool = False,
                seed: int | None = None, on_progress=None) -> dict:
    """Run stage 2c over one run."""
    run = runstore.load_run(run_id)
    log = get_logger(run_id, on_progress)
    manifest = run.read_verified_manifest()

    if seed is None:
        snapshot = (run.metadata().get("config") or {})
        seed = snapshot.get("seed")
    rng = random.Random(seed if seed is not None else 0)

    log.info("=== Stage 2c: balancing ===")
    before = report(manifest)
    for line in format_report(before, "Before balancing:"):
        log.info(line)

    if not (by_label or by_class):
        log.info("  no balancing step selected; nothing dropped")
        return {
            "run_id": run_id, "applied": False,
            "before": before, "after": before, "steps": [],
            "kept": len(manifest), "dropped": 0,
        }

    unlabelled = before["unknown"]
    if unlabelled and unlabelled == before["total"]:
        # Ingested code carries label "unknown" by design. There is no label
        # or class composition to even out, and silently writing an unchanged
        # balanced manifest would claim a guarantee that does not hold.
        log.warning(
            "  every sample is unlabelled, so there is nothing to balance. "
            "Skipping; the detectors will see the unbalanced set."
        )
        return {
            "run_id": run_id, "applied": False,
            "before": before, "after": before, "steps": [],
            "kept": len(manifest), "dropped": 0,
            "skipped_reason": "no ground truth",
        }

    steps = []
    current = manifest

    if by_label:
        current, note = balance_labels(current, rng)
        steps.append(note)
        log.info(f"  step 1, labels: {note['reason']}"
                 f" ({note['dropped']} dropped)")
        for line in format_report(report(current), "After the label step:"):
            log.info(line)

    if by_class:
        current, note = balance_classes(current, rng, keep_labels_even=by_label)
        steps.append(note)
        log.info(f"  step 2, classes: {note['reason']}"
                 f" ({note['dropped']} dropped)")
        if note.get("excluded_classes"):
            log.warning(
                "    classes dropped entirely for having only one label: "
                + ", ".join(note["excluded_classes"])
            )
        for line in format_report(report(current), "After the class step:"):
            log.info(line)

    after = report(current)
    dropped = len(manifest) - len(current)

    if not current:
        # Reachable on a small or lopsided run: the grid target can be zero.
        # Writing an empty manifest would make every later stage look broken
        # for a reason that belongs here.
        log.warning(
            "  balancing would leave NO samples, so it has been abandoned "
            "and nothing was written. The run keeps its unbalanced set; see "
            "the report above for which class forced this."
        )
        return {
            "run_id": run_id, "applied": False,
            "before": before, "after": before, "steps": steps,
            "kept": len(manifest), "dropped": 0,
            "skipped_reason": "would empty the dataset",
        }

    write_json(run.balanced_manifest_file, current)
    write_json(run.balance_report_file, {
        "run_id": run_id,
        "by_label": by_label,
        "by_class": by_class,
        "seed": seed,
        "tolerance": LABEL_TOLERANCE,
        "before": before,
        "steps": steps,
        "after": after,
        "kept": len(current),
        "dropped": dropped,
    })

    run.update_metadata(
        balanced=True,
        balanced_by_label=by_label,
        balanced_by_class=by_class,
        balanced_samples=len(current),
        balanced_dropped=dropped,
    )

    log.info(
        f"Balancing kept {len(current)} of {len(manifest)} sample(s); "
        f"{dropped} dropped."
    )
    log.info(
        "  The generation, verified and selected manifests are unchanged, so "
        "the drop is auditable."
    )
    return {
        "run_id": run_id, "applied": True,
        "before": before, "after": after, "steps": steps,
        "kept": len(current), "dropped": dropped,
    }


def main() -> None:
    """Usage: python src/balance.py <run_id> [--labels] [--classes]"""
    args = sys.argv[1:]
    if not args:
        latest = runstore.latest_run()
        if latest is None:
            raise SystemExit("No runs found.")
        run_id = latest.run_id
        print(f"No run id given; using the most recent: {run_id}")
        rest: list[str] = []
    else:
        run_id, rest = args[0], args[1:]

    summary = balance_run(
        run_id,
        by_label="--labels" in rest,
        by_class="--classes" in rest,
        on_progress=print,
    )
    if not (("--labels" in rest) or ("--classes" in rest)):
        print("\nNo step selected, so nothing was dropped. "
              "Add --labels and/or --classes to balance.")
    else:
        print(f"\nKept {summary['kept']}, dropped {summary['dropped']}.")


if __name__ == "__main__":
    main()
