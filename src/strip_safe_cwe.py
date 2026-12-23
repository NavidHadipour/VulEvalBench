"""Remove the generated category from clean samples in runs made before it was.

A clean sample is clean of everything, not of one category. The generator still
needs a CWE to build a safe sample around -- it decides what kind of work the
program performs correctly -- but the finished program carries no weakness, so
recording that category on it reads as a claim about the code and is now left
out. Runs made before the change still carry it, and this strips it from them.

Only the sample manifests are touched. Nothing is recomputed and no model is
called; the samples themselves are not modified.

    python src/strip_safe_cwe.py            # report, write nothing
    python src/strip_safe_cwe.py --apply    # rewrite every run
    python src/strip_safe_cwe.py --apply RUN

Re-run evaluate.py for each affected run afterwards: the evaluation report
embeds a copy of every sample record.
"""
from __future__ import annotations

import shutil
import sys

import config
import runstore
from common import read_json, write_json

# Written onto a sample by generation; meaningful only where there is a flaw.
CATEGORY_FIELDS = ("cwe", "cwe_name")

# Relative to the run directory. The per-judge files hold `predicted_cwe`,
# which is the judge's own answer and is already null for a clean sample, and
# the detection files hold only predictions, so neither appears here.
MANIFESTS = (
    "01_generation/generation_manifest.json",
    "02_judgement/verified_manifest.json",
    "02_judgement/judgement_dropped.json",
    "02_judgement/selected_manifest.json",
    "02_judgement/balanced_manifest.json",
)
COMPARISON = "02_judgement/judgement_comparison.json"


def _strip_rows(rows: list[dict], label_key: str, cwe_keys) -> int:
    """Drop the category fields from every row that is not vulnerable."""
    changed = 0
    for row in rows:
        if row.get(label_key) == config.LABEL_VULNERABLE:
            continue
        if any(row.get(k) for k in cwe_keys):
            for k in cwe_keys:
                row.pop(k, None)
            changed += 1
    return changed


def strip_run(run_id: str, apply: bool = False) -> dict:
    """Report, and optionally rewrite, one run's manifests."""
    run = runstore.load_run(run_id)
    per_file: dict[str, int] = {}

    for rel in MANIFESTS:
        path = run.root / rel
        if not path.exists():
            continue
        rows = read_json(path)
        changed = _strip_rows(rows, "label", CATEGORY_FIELDS)
        if changed:
            per_file[rel] = changed
            if apply:
                _backup(path)
                write_json(path, rows)

    path = run.root / COMPARISON
    if path.exists():
        payload = read_json(path)
        # The side-by-side view names the same fields differently, because it
        # reports what the generator intended rather than the sample itself.
        changed = _strip_rows(
            payload.get("rows", []), "intended_label", ("intended_cwe",)
        )
        if changed:
            per_file[COMPARISON] = changed
            if apply:
                _backup(path)
                write_json(path, payload)

    return {"run_id": run_id, "files": per_file,
            "total": sum(per_file.values()), "applied": apply}


def _backup(path) -> None:
    """Keep the pre-strip file once: the category cannot be recovered after."""
    backup = path.with_suffix(".with-safe-cwe.json")
    if not backup.exists():
        shutil.copy2(path, backup)


def main(argv: list[str]) -> int:
    apply = "--apply" in argv
    targets = [a for a in argv if not a.startswith("-")]
    runs = targets or [r.run_id for r in runstore.list_runs()]

    print("mode: " + ("APPLY (files are rewritten)" if apply
                      else "report only -- pass --apply to write"))
    print()

    total = 0
    touched = []
    for run_id in runs:
        try:
            summary = strip_run(run_id, apply=apply)
        except Exception as exc:  # one bad run must not stop the sweep
            print(f"{run_id}: could not read ({exc})")
            continue
        if not summary["total"]:
            continue
        touched.append(run_id)
        total += summary["total"]
        print(f"{run_id}: {summary['total']} clean sample record(s)")
        for rel, n in summary["files"].items():
            print(f"    {n:5d}  {rel}")

    print()
    print(f"{total} record(s) across {len(touched)} run(s).")
    if total and not apply:
        print()
        print("Nothing was written. Re-run with --apply, then re-run "
              "evaluate.py for the runs listed above.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
