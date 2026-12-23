"""Turn a run whose generation crashed into a finished, usable run.

Generation writes every accepted sample to `01_generation/staging/` the moment
it is produced, and only names and moves them into `samples/` once the run
ends. A process that dies part-way therefore leaves a staging directory and no
generation manifest. This finishes that job: it names the samples the same way
generation would, moves them into place and writes the manifest, so the run can
be judged, detected and scored like any other.

    python src/recover_run.py              # list what can be recovered
    python src/recover_run.py --apply      # recover every such run
    python src/recover_run.py --apply RUN

A recovered run is marked `recovered: true` and `stopped_early: true`: it holds
what the generator managed to produce, not the number that was asked for, so
its composition was never topped up and should not be read as a balanced set.
"""
from __future__ import annotations

import json
import random
import shutil
import sys

import runstore
from common import write_json


def _staged(run) -> list[dict]:
    """The records a crashed generation left behind, in arrival order.

    A half-written final line is dropped rather than guessed at: the process
    died mid-write, so that sample's metadata is genuinely incomplete.
    """
    if not run.staging_index_file.exists():
        return []

    records = []
    for line in run.staging_index_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            records.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return records


def recoverable(run) -> list[dict]:
    """Staged records that still have their program on disk and no manifest."""
    if run.generation_manifest_file.exists():
        return []  # the run finished; there is nothing to recover
    return [
        r for r in _staged(run)
        if r.get("_staged") and (run.staging_dir / r["_staged"]).exists()
    ]


def recover(run_id: str, apply: bool = False) -> dict:
    """Report, and optionally finish, one crashed run."""
    run = runstore.load_run(run_id)
    records = recoverable(run)
    summary = {"run_id": run_id, "samples": len(records), "applied": False}
    if not records or not apply:
        return summary

    # Shuffled before naming, exactly as generation does it: the file number
    # must not follow the order the labels were dealt in. The original seed is
    # not recoverable, and does not need to be -- any shuffle breaks the
    # correlation this guards against.
    random.Random().shuffle(records)

    manifest = []
    for position, record in enumerate(records, start=1):
        sample_id = f"sample_{position:03d}"
        filename = f"{sample_id}.py"
        staged = record.pop("_staged")
        (run.staging_dir / staged).replace(run.samples_dir / filename)
        manifest.append({"id": sample_id, "file": filename, **record})

    write_json(run.generation_manifest_file, manifest)
    shutil.rmtree(run.staging_dir, ignore_errors=True)

    vulnerable = sum(1 for e in manifest if e.get("label") == "vulnerable")
    run.update_metadata(
        status="generated",
        recovered=True,
        stopped_early=True,
        met_target=False,
        generated_samples=len(manifest),
        cwes_present=sorted({e["cwe"] for e in manifest if e.get("cwe")}),
        vulnerable_samples=vulnerable,
    )
    summary["applied"] = True
    summary["vulnerable"] = vulnerable
    return summary


def main(argv: list[str]) -> int:
    apply = "--apply" in argv
    targets = [a for a in argv if not a.startswith("-")]
    runs = targets or [r.run_id for r in runstore.list_runs()]

    found = 0
    for run_id in runs:
        try:
            summary = recover(run_id, apply=apply)
        except Exception as exc:  # one bad run must not stop the sweep
            print(f"{run_id}: could not recover ({exc})")
            continue
        if not summary["samples"]:
            continue
        found += 1
        if summary["applied"]:
            print(f"{run_id}: recovered {summary['samples']} sample(s) "
                  f"({summary['vulnerable']} vulnerable)")
        else:
            print(f"{run_id}: {summary['samples']} staged sample(s) "
                  "can be recovered")

    if not found:
        print("No run has samples waiting to be recovered.")
    elif not apply:
        print()
        print("Nothing was written. Re-run with --apply, then judge the run "
              "as usual.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
