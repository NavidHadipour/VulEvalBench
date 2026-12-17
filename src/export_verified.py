"""Fill in the `verified/` sample directory for runs judged before it existed.

The judgement stage now copies every admitted sample's source into
`02_judgement/verified/` as it writes the manifest. Older runs have the
manifest but not the directory, and this rebuilds it from what is already on
disk -- no model is called and nothing in the run is modified, the samples are
only copied out of the generation pool.

    python src/export_verified.py          # every judged run
    python src/export_verified.py RUN      # one run
"""
from __future__ import annotations

import sys

import runstore
from common import read_json


def export_run(run_id: str) -> dict:
    """Write one run's `verified/` directory. Returns what it did."""
    run = runstore.load_run(run_id)
    if not run.verified_manifest_file.exists():
        return {"run_id": run_id, "skipped": "not judged"}

    verified = read_json(run.verified_manifest_file)
    copied = run.write_verified_samples(verified)
    return {
        "run_id": run_id,
        "admitted": len(verified),
        "copied": copied,
        # A sample named by the manifest but missing from the pool is worth
        # seeing: it means the run directory was edited by hand.
        "missing": len(verified) - copied,
    }


def main(argv: list[str]) -> int:
    targets = [a for a in argv if not a.startswith("-")]
    runs = targets or [r.run_id for r in runstore.list_runs()]

    total = 0
    for run_id in runs:
        try:
            summary = export_run(run_id)
        except Exception as exc:  # one unreadable run must not stop the sweep
            print(f"{run_id}: could not read ({exc})")
            continue
        if summary.get("skipped"):
            continue
        total += summary["copied"]
        line = (f"{run_id}: {summary['copied']} sample(s) -> "
                "02_judgement/verified/")
        if summary["missing"]:
            line += f"  ({summary['missing']} named but not on disk)"
        print(line)

    print()
    print(f"{total} sample(s) copied.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
