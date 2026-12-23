"""Apply config.JUDGE_ENFORCE_CWE to runs that were judged before it existed.

The judges' per-sample verdicts are stored in full, so a run's CWE labels can
be corrected from what the panel already said -- no model is called, no sample
is regenerated and no detector is re-run. Only the judgement-stage files are
rewritten; the generation manifest keeps recording what was asked for.

    python src/repair_cwe_labels.py              # report, write nothing
    python src/repair_cwe_labels.py --apply       # rewrite every judged run
    python src/repair_cwe_labels.py --apply RUN   # rewrite one run

Detection results are NOT invalidated: static scoping is against the whole
benchmark catalogue (config.STATIC_SCOPE_TO_BENCHMARK_CWES), not one run's
subset, so a finding in a newly named category was already counted. What
does change is the per-CWE breakdown, so re-run evaluate.py afterwards.
"""
from __future__ import annotations

import shutil
import sys
from collections import Counter

import config
import runstore
from common import read_json, write_json
from judge import judge_cwes, majority_other_cwe


def _plan(records: list[dict]) -> list[tuple[dict, str]]:
    """Every admitted record whose stored CWE the panel's majority contradicts.

    Mirrors run_judgement's own condition rather than re-deriving it, so a run
    repaired here and a run judged fresh end up with identical labels.
    """
    out = []
    for record in records:
        judgement = record.get("judgement", {})
        if not judgement.get("admitted"):
            continue
        if judgement.get("cwe_relabelled_from"):
            continue  # already repaired; running twice must be a no-op
        if not record.get("cwe"):
            continue  # a clean sample carries no category to contradict
        per_judge = judgement.get("judges", {})
        other = majority_other_cwe(
            record["cwe"], judge_cwes(per_judge, list(per_judge))
        )
        if other:
            out.append((record, other))
    return out


def _unsettled(records: list[dict]) -> list[dict]:
    """Admitted records whose stored category no majority of judges backs.

    Run after relabelling, so what is left is the split panel: the judges
    agreed the program is vulnerable and disagreed on what to call it, and no
    answer won. Such a sample cannot carry a per-CWE score.
    """
    out = []
    for record in records:
        judgement = record.get("judgement", {})
        if not judgement.get("admitted"):
            continue
        per_judge = judgement.get("judges", {})
        cwes = judge_cwes(per_judge, list(per_judge))
        if not cwes or not record.get("cwe"):
            continue  # a clean sample has no category to settle
        matches = sum(1 for c in cwes if c == record["cwe"])
        if matches * 2 <= len(cwes):
            out.append(record)
    return out


def repair_run(run_id: str, apply: bool = False) -> dict:
    """Report, and optionally rewrite, one run's judgement files."""
    run = runstore.load_run(run_id)
    if not run.verified_manifest_file.exists():
        return {"run_id": run_id, "skipped": "not judged"}

    # A perturbed copy holds no verdicts of its own: its labels come from the
    # run it was made from, and sync_derived owns them. Re-deciding here would
    # find nothing to change and then overwrite the counters that pass set.
    if run.metadata().get("label_source") == "inherited":
        return {"run_id": run_id, "skipped": "labels inherited from a parent"}

    verified = read_json(run.verified_manifest_file)
    plan = _plan(verified)
    moves = Counter((r["cwe"], new) for r, new in plan)

    # Counted against the categories the relabel will produce, so the two
    # steps are reported the way the pipeline applies them: relabel first,
    # then the majority requirement over what is left.
    relabel_to = {id(r): new for r, new in plan}
    projected = [
        {**r, **({"cwe": relabel_to[id(r)]} if id(r) in relabel_to else {})}
        for r in verified
    ]
    unsettled_ids = (
        {r["id"] for r in _unsettled(projected)}
        if config.JUDGE_REQUIRE_CWE_MAJORITY else set()
    )

    summary = {
        "run_id": run_id,
        "admitted": len(verified),
        "affected": len(plan),
        "moves": moves,
        "unsettled": len(unsettled_ids),
        "applied": False,
    }
    if not apply:
        return summary

    if plan and config.JUDGE_ENFORCE_CWE == "off":
        summary["skipped"] = "JUDGE_ENFORCE_CWE is 'off'"
        return summary

    dropped_file = run.judgement_dir / "judgement_dropped.json"
    comparison_file = run.judgement_dir / "judgement_comparison.json"

    # The originals are evidence of what the run produced before the policy
    # existed, so they are copied aside rather than overwritten in place.
    for path in (run.verified_manifest_file, dropped_file, comparison_file):
        backup = path.with_suffix(".pre-cwe-policy.json")
        if path.exists() and not backup.exists():
            shutil.copy2(path, backup)

    relabelled = {r["id"]: (r["cwe"], new) for r, new in plan}
    moved_out = []

    for record in verified:
        move = relabelled.get(record["id"])
        if not move:
            continue
        old_cwe, new_cwe = move
        if config.JUDGE_ENFORCE_CWE == "relabel":
            record["cwe"] = new_cwe
            record["judgement"]["cwe_relabelled_from"] = old_cwe
            per_judge = record["judgement"]["judges"]
            record["judgement"]["cwe_agreement"] = [
                c == new_cwe for c in judge_cwes(per_judge, list(per_judge))
            ]
        else:  # "drop"
            record["judgement"]["admitted"] = False
            record["judgement"]["dropped_for"] = "cwe_mismatch"
            moved_out.append(record)

    # The category is now whatever the panel settled on, so the majority
    # requirement is applied to that rather than to what was stored before.
    for record in verified:
        if record["id"] in unsettled_ids:
            record["judgement"]["admitted"] = False
            record["judgement"]["dropped_for"] = "cwe_no_majority"
            moved_out.append(record)

    if moved_out:
        kept = [r for r in verified if r not in moved_out]
        dropped = (read_json(dropped_file) if dropped_file.exists() else [])
        write_json(dropped_file, dropped + moved_out)
        verified = kept

    write_json(run.verified_manifest_file, verified)

    # The side-by-side view is built from the same records, so it is rebuilt
    # from the repaired ones rather than patched field by field.
    if comparison_file.exists():
        comparison = read_json(comparison_file)
        by_id = {r["id"]: r for r in verified}
        for row in comparison.get("rows", []):
            record = by_id.get(row["id"])
            if record is None:
                if (row["id"] in relabelled
                        and config.JUDGE_ENFORCE_CWE == "drop"):
                    row["admitted"] = False
                continue
            # A clean sample has no category, in either file.
            if record.get("cwe"):
                row["intended_cwe"] = record["cwe"]
            else:
                row.pop("intended_cwe", None)
            was = record["judgement"].get("cwe_relabelled_from")
            if was:
                row["cwe_relabelled_from"] = was
        write_json(comparison_file, comparison)

    # Counted from the files as they now stand, not from this pass alone:
    # a second pass finds nothing to change and must not report zero for work
    # an earlier pass did.
    dropped_now = read_json(dropped_file) if dropped_file.exists() else []
    reasons = Counter(
        r.get("judgement", {}).get("dropped_for", "") for r in dropped_now
    )
    run.update_metadata(
        cwe_policy=config.JUDGE_ENFORCE_CWE,
        relabelled_samples=sum(
            1 for r in verified if r["judgement"].get("cwe_relabelled_from")
        ),
        cwe_mismatch_dropped=reasons["cwe_mismatch"],
        cwe_unsettled_dropped=reasons["cwe_no_majority"],
        verified_samples=len(verified),
    )
    # The manifest shrank, so the exported directory must shrink with it.
    run.write_verified_samples(verified)
    summary["applied"] = True
    return summary


# A perturbed run is a copy of another run's admitted set with noise applied.
# It is never judged itself, so the policy reaches it only through its parent.
PARENT_PREFIX = "perturbed copy of "


def _parent_of(run) -> str | None:
    """The run a perturbed copy was made from, if it is one."""
    meta = run.metadata()
    label = meta.get("label") or ""
    if meta.get("source") != "perturbed" or not label.startswith(PARENT_PREFIX):
        return None

    wanted = label[len(PARENT_PREFIX):].strip()
    # The label names the parent's run_id, which is not always its directory
    # name: a run copied in from another machine sits in a suffixed directory
    # while its metadata keeps the original id.
    for candidate in runstore.list_runs():
        if candidate.run_id == wanted:
            return candidate.run_id
        try:
            if candidate.metadata().get("run_id") == wanted:
                return candidate.run_id
        except Exception:  # a half-written run is not the parent
            continue
    return None


def sync_derived(run_id: str, apply: bool = False) -> dict:
    """Carry a parent run's CWE decisions into a perturbed copy of it.

    The copy inherited its labels from the parent's admitted set at the moment
    it was made, so a later relabel or drop in the parent leaves it stating
    something the parent no longer says. The generation manifest is left
    alone -- the copy really did produce those samples -- and the corrected
    set is written as its verified manifest, which is what evaluate.py reads.
    """
    run = runstore.load_run(run_id)
    if run.verified_manifest_file.exists():
        return {"run_id": run_id, "skipped": "judged on its own"}

    parent_id = _parent_of(run)
    if not parent_id:
        return {"run_id": run_id, "skipped": "not a perturbed copy"}

    parent = runstore.load_run(parent_id)
    if not parent.verified_manifest_file.exists():
        return {"run_id": run_id, "skipped": f"parent {parent_id} not judged"}

    parent_verified = {
        e["id"]: e for e in read_json(parent.verified_manifest_file)
    }
    dropped_file = parent.judgement_dir / "judgement_dropped.json"
    policy_dropped = {
        e["id"] for e in (read_json(dropped_file) if dropped_file.exists() else [])
        if e.get("judgement", {}).get("dropped_for") in
        ("cwe_mismatch", "cwe_no_majority")
    }

    manifest = read_json(run.generation_manifest_file)
    verified, dropped, relabelled = [], [], []

    for entry in manifest:
        if entry["id"] in policy_dropped:
            dropped.append(entry["id"])
            continue

        parent_entry = parent_verified.get(entry["id"])
        record = dict(entry)
        if (parent_entry and parent_entry.get("cwe")
                and entry.get("cwe") != parent_entry["cwe"]):
            relabelled.append((entry["id"], entry.get("cwe"),
                               parent_entry["cwe"]))
            record["cwe"] = parent_entry["cwe"]
            record["cwe_name"] = parent_entry.get("cwe_name", "")

        # Named rather than dressed up as a judgement: no judge read this
        # copy, and a reader must be able to tell inherited labels from
        # judged ones.
        record["judgement"] = {
            "admitted": True,
            "label_source": "inherited",
            "inherited_from": parent_id,
            **({"cwe_relabelled_from": entry.get("cwe")}
               if relabelled and relabelled[-1][0] == entry["id"] else {}),
        }
        verified.append(record)

    summary = {
        "run_id": run_id, "parent": parent_id,
        "generated": len(manifest), "verified": len(verified),
        "dropped": len(dropped), "relabelled": len(relabelled),
        "applied": False,
    }
    if not apply or not (dropped or relabelled):
        return summary

    write_json(run.verified_manifest_file, verified)
    run.write_verified_samples(verified)
    run.update_metadata(
        cwe_policy=config.JUDGE_ENFORCE_CWE,
        label_source="inherited",
        inherited_from=parent_id,
        verified_samples=len(verified),
        relabelled_samples=len(relabelled),
        cwe_unsettled_dropped=len(dropped),
    )
    summary["applied"] = True
    return summary


def main(argv: list[str]) -> int:
    apply = "--apply" in argv
    targets = [a for a in argv if not a.startswith("-")]
    runs = targets or [r.run_id for r in runstore.list_runs()]

    print(f"policy: config.JUDGE_ENFORCE_CWE = {config.JUDGE_ENFORCE_CWE!r}")
    print("mode  : " + ("APPLY (files are rewritten)" if apply
                        else "report only -- pass --apply to write"))
    print()

    total_affected = 0
    total_admitted = 0
    all_moves: Counter = Counter()
    total_unsettled = 0
    touched = 0

    for run_id in runs:
        try:
            summary = repair_run(run_id, apply=apply)
        except Exception as exc:  # a half-written run must not stop the sweep
            print(f"{run_id}: could not read ({exc})")
            continue
        if summary.get("skipped"):
            continue
        total_admitted += summary["admitted"]
        total_affected += summary["affected"]
        all_moves.update(summary["moves"])
        total_unsettled += summary["unsettled"]
        if summary["affected"] or summary["unsettled"]:
            touched += 1
            state = "rewritten" if summary["applied"] else "would change"
            print(f"{run_id}: {summary['admitted']} admitted samples "
                  f"{state}")
            for (old_cwe, new_cwe), count in summary["moves"].most_common():
                print(f"    relabel  {old_cwe:8s} -> {new_cwe:8s}  x{count}")
            if summary["unsettled"]:
                print(f"    drop     {summary['unsettled']} sample(s) with no "
                      "majority for any category")

    # Perturbed copies are not judged, so the policy reaches them only by
    # following their parent. Done after the judged runs, so a parent repaired
    # in this same sweep is already correct when its copy reads it.
    for run_id in runs:
        try:
            derived = sync_derived(run_id, apply=apply)
        except Exception as exc:
            print(f"{run_id}: could not sync ({exc})")
            continue
        if derived.get("skipped") or not (derived["dropped"]
                                          or derived["relabelled"]):
            continue
        state = "rewritten" if derived["applied"] else "would change"
        print(f"{run_id}: perturbed copy of {derived['parent']} {state}")
        print(f"    relabel  {derived['relabelled']} sample(s) from the parent")
        print(f"    drop     {derived['dropped']} sample(s) the parent dropped")
        print(f"    verified {derived['generated']} -> {derived['verified']}")

    print()
    print(f"{total_affected} relabelled and {total_unsettled} dropped across "
          f"{touched} run(s), out of {total_admitted} admitted.")
    if all_moves:
        print("combined moves:")
        for (old_cwe, new_cwe), count in all_moves.most_common():
            print(f"    {old_cwe:8s} -> {new_cwe:8s}  x{count}")
    if (total_affected or total_unsettled) and not apply:
        print()
        print("Nothing was written. Re-run with --apply, then re-run "
              "evaluate.py for the affected runs.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
