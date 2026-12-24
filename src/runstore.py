"""Persistent, append-only storage for benchmark runs.

One directory per run holds the samples, the judgements, the detector results
and the metrics, so a result stays reproducible and an earlier run is never
overwritten. Re-analysing a run archives the previous detection pass as a
round. The layout is documented in README.md.
"""

from __future__ import annotations

import logging
import re
import shutil
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from common import RUNS_DIR, ensure_dirs, new_run_id, read_json, slugify, write_json

# A run id must match this exactly before it is ever joined onto a path. The
# web app takes run ids straight from the URL, so without this check a request
# for `../../api-keys.txt` would read a credential file off disk. A
# whitelist pattern is the fix; rejecting `..` alone is not, because encodings
# and alternate separators slip through such checks.
RUN_ID_RE = re.compile(r"^[a-z0-9][a-z0-9_.-]{0,80}$")

# Subdirectory names, defined once so a rename cannot desynchronise writers
# from readers.
DIR_GENERATION = "01_generation"
DIR_JUDGEMENT = "02_judgement"
DIR_DETECTION = "03_detection"
# Snapshots of previous detection passes, one subdirectory per round.
DIR_ROUNDS = "rounds"
ROUND_METADATA = "round_metadata.json"
DIR_EVALUATION = "04_evaluation"


def is_valid_run_id(run_id: str) -> bool:
    """True if `run_id` is safe to join onto a filesystem path."""
    return bool(RUN_ID_RE.match(run_id or ""))


# A round id is a run-style timestamp, optionally with a "-2" disambiguator
# appended when two passes land in the same second. Validated for the same
# reason run ids are: the value reaches the filesystem from a URL.
ROUND_ID_RE = re.compile(r"^round_\d{4}-\d{2}-\d{2}_\d{2}-\d{2}-\d{2}(-\d+)?$")


def is_valid_round_id(round_id: str) -> bool:
    """True if `round_id` is safe to join onto a filesystem path."""
    return bool(ROUND_ID_RE.match(round_id or ""))


def sample_state(meta: dict) -> str:
    """Whether a run's samples were rewritten: "perturbed" or "original"."""
    perturbed = (meta.get("source") == "perturbed"
                 or bool(meta.get("perturbations")))
    return "perturbed" if perturbed else "original"


@dataclass
class Run:
    """Handle to one run's directory, with typed accessors for its files."""

    run_id: str
    root: Path

    # --- directories -------------------------------------------------------

    @property
    def generation_dir(self) -> Path:
        return self.root / DIR_GENERATION

    @property
    def samples_dir(self) -> Path:
        return self.generation_dir / "samples"

    @property
    def staging_dir(self) -> Path:
        """Where a sample lands the moment it is generated.

        Final filenames cannot be handed out until generation ends, because
        they are assigned after a shuffle so that a file number never follows
        the order the labels were dealt in. Until then a sample is written
        here under an opaque name, so a run that dies part-way still has its
        work on disk. The directory is removed once the run finishes.
        """
        return self.generation_dir / "staging"

    @property
    def staging_index_file(self) -> Path:
        """Metadata for the staged samples, one JSON object per line.

        Append-only and flushed per sample: a crash can lose at most the
        sample being written, never the ones before it.
        """
        return self.staging_dir / "index.jsonl"

    @property
    def judgement_dir(self) -> Path:
        return self.root / DIR_JUDGEMENT

    @property
    def detection_dir(self) -> Path:
        return self.root / DIR_DETECTION

    @property
    def rounds_dir(self) -> Path:
        """Where previous detection passes are archived."""
        return self.detection_dir / DIR_ROUNDS

    @property
    def evaluation_dir(self) -> Path:
        return self.root / DIR_EVALUATION

    # --- individual files --------------------------------------------------

    @property
    def metadata_file(self) -> Path:
        return self.root / "run_metadata.json"

    @property
    def generation_manifest_file(self) -> Path:
        """Ground truth as *intended by the generator*, before judging."""
        return self.generation_dir / "generation_manifest.json"

    @property
    def selected_manifest_file(self) -> Path:
        """The samples a human kept, when the run was reviewed by hand."""
        return self.judgement_dir / "selected_manifest.json"

    @property
    def balanced_manifest_file(self) -> Path:
        """The samples left after optional balancing -- stage 2c."""
        return self.judgement_dir / "balanced_manifest.json"

    @property
    def balance_report_file(self) -> Path:
        """Balance measured before the stage and after each enabled step."""
        return self.judgement_dir / "balance_report.json"

    @property
    def verified_manifest_file(self) -> Path:
        """Ground truth *after* judging -- the samples that survived."""
        return self.judgement_dir / "verified_manifest.json"

    @property
    def verified_samples_dir(self) -> Path:
        """The admitted samples' source, copied out of the generation pool.

        The generation pool keeps every sample ever written, judged or not,
        because a rejected sample is evidence too. This directory holds only
        the ones that survived judging, so the usable dataset can be read,
        copied or handed over without filtering the pool by a manifest first.
        """
        return self.judgement_dir / "verified"

    def judgement_file(self, model: str) -> Path:
        """Path for one judge's verdicts. The model id is in the filename so
        every judge's output sits side by side and is told apart at a glance."""
        return self.judgement_dir / f"judgement_{slugify(model)}.json"

    def detection_file(self, tool_key: str) -> Path:
        """Path for one detector's predictions, named after the tool."""
        return self.detection_dir / f"detection_{slugify(tool_key)}.json"

    @property
    def evaluation_report_file(self) -> Path:
        return self.evaluation_dir / "evaluation_report.json"

    @property
    def comparison_report_file(self) -> Path:
        return self.evaluation_dir / "comparison_report.json"

    @property
    def comparison_text_file(self) -> Path:
        """Human-readable form of the comparison report."""
        return self.evaluation_dir / "comparison_report.txt"

    # --- metadata ----------------------------------------------------------

    def metadata(self) -> dict:
        """Read this run's metadata, or an empty dict if it is missing."""
        if not self.metadata_file.exists():
            return {}
        return read_json(self.metadata_file)

    def update_metadata(self, **fields) -> dict:
        """Merge `fields` into the run metadata and write it back."""
        data = self.metadata()
        data.update(fields)
        data["updated_at"] = datetime.now(timezone.utc).isoformat()
        write_json(self.metadata_file, data)
        return data

    # --- manifests ---------------------------------------------------------

    def read_generation_manifest(self) -> list[dict]:
        """All generated samples with their intended labels."""
        if not self.generation_manifest_file.exists():
            return []
        return read_json(self.generation_manifest_file)

    def write_selected_manifest(self, kept_ids) -> list[dict]:
        """Record which samples a human kept, reviewing after judging."""
        wanted = set(kept_ids)
        kept = [e for e in self.read_generation_manifest() if e["id"] in wanted]
        write_json(self.selected_manifest_file, kept)
        return kept

    def read_verified_manifest(self) -> list[dict]:
        """What the detectors are scored on, in order of authority."""
        if self.balanced_manifest_file.exists():
            return read_json(self.balanced_manifest_file)
        if self.selected_manifest_file.exists():
            return read_json(self.selected_manifest_file)
        if self.verified_manifest_file.exists():
            return read_json(self.verified_manifest_file)
        return self.read_generation_manifest()

    def read_sample_code(self, entry: dict) -> str:
        """Read one sample's Python source."""
        return (self.samples_dir / entry["file"]).read_text(encoding="utf-8")

    def write_verified_samples(self, verified: list[dict]) -> int:
        """Copy the admitted samples' source into `verified/`. Returns a count.

        Copies rather than moves: the generation pool stays complete, so a
        re-judge with different judges still has every sample to work from.
        The directory is emptied first, because re-judging admits a different
        set and a leftover file from the previous pass would read as part of
        this one.
        """
        target = self.verified_samples_dir
        target.mkdir(parents=True, exist_ok=True)

        # Scoped to the copies this method itself writes, so a stray file a
        # user put here is never deleted by a pipeline stage.
        for stale in target.glob("*.py"):
            stale.unlink()

        written = 0
        for entry in verified:
            source = self.samples_dir / entry["file"]
            if source.exists():
                shutil.copy2(source, target / entry["file"])
                written += 1
        return written

    # --- detector results --------------------------------------------------

    def detection_results(self) -> list[dict]:
        """Load every detector result file in this run, sorted by filename."""
        if not self.detection_dir.exists():
            return []
        return [
            read_json(path)
            for path in sorted(self.detection_dir.glob("detection_*.json"))
        ]


    # --- detection rounds ---------------------------------------------------
    # A "round" is one detection pass over this run. The newest pass lives in
    # the flat detection directory, where every reader expects it; older passes
    # are COPIED into rounds/ before being superseded. Copied rather than
    # moved, because a pass that re-runs one tool leaves the others' results in
    # place, and moving would strand the tools that were not re-run.
    def record_detection_round(self, tool_keys: list[str], label: str = "",
                               extra: dict | None = None) -> str | None:
        """Archive the results of ONE detection pass as a round."""
        paths = [
            self.detection_file(key) for key in tool_keys
            if self.detection_file(key).exists()
        ]
        if not paths:
            return None

        round_id = f"round_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}"
        target = self.rounds_dir / round_id
        # Two passes inside the same second would otherwise merge into one
        # directory and silently misreport which tools belonged to which pass.
        suffix = 2
        while target.exists():
            target = self.rounds_dir / f"{round_id}-{suffix}"
            suffix += 1
        target.mkdir(parents=True, exist_ok=True)

        detectors: list[str] = []
        for path in paths:
            shutil.copy2(path, target / path.name)
            try:
                detectors.append(read_json(path).get("detector", path.stem))
            except (OSError, ValueError):
                detectors.append(path.stem)

        meta = self.metadata()
        write_json(target / ROUND_METADATA, {
            "round_id": target.name,
            "archived_at": datetime.now(timezone.utc).isoformat(),
            "label": label,
            "tool_keys": list(tool_keys),
            "detectors": detectors,
            "detector_files": [path.name for path in paths],
            # The sample set this pass was scored against. Recorded because a
            # re-judging pass changes it, and two rounds are only comparable
            # when it did not.
            "sample_count": len(self.read_verified_manifest()),
            "judged": self.verified_manifest_file.exists(),
            "generator_model": meta.get("generator_model"),
            **(extra or {}),
        })
        return target.name

    def list_detection_rounds(self) -> list[dict]:
        """Every archived round, newest first, with its metadata."""
        if not self.rounds_dir.exists():
            return []
        rounds = []
        for directory in sorted(self.rounds_dir.iterdir(), reverse=True):
            if not directory.is_dir():
                continue
            meta_path = directory / ROUND_METADATA
            meta = (read_json(meta_path) if meta_path.exists()
                    else {"round_id": directory.name})
            meta.setdefault("round_id", directory.name)
            rounds.append(meta)
        return rounds

    def latest_detection_round(self) -> dict | None:
        """Metadata of the most recent detection pass, or None if none exist.
        """
        rounds = self.list_detection_rounds()
        return rounds[0] if rounds else None

    def detection_results_for_round(self, round_id: str) -> list[dict]:
        """Load one archived round's detector results.

        A file that cannot be parsed is skipped rather than raised on. An
        archived round is history: one detector's results being unreadable
        should cost that detector's row, not every metric in the run. The
        warning names the path, because the traceback a raise produced did
        not, which left no way to tell which file to look at.
        """
        if not is_valid_round_id(round_id):
            return []
        directory = self.rounds_dir / round_id
        if not directory.is_dir():
            return []

        results = []
        for path in sorted(directory.glob("detection_*.json")):
            try:
                results.append(read_json(path))
            except (OSError, ValueError) as exc:
                logging.getLogger("benchmark").warning(
                    f"skipping unreadable detection file {path}: {exc}. "
                    "Delete it to silence this; the round is reported "
                    "without that detector."
                )
        return results

# Files matching the `judgement_*.json` glob that are NOT one judge's
# verdicts. Without excluding them, a caller iterating "every judge file" also
# picks up the dropped-sample list and the comparison, neither of which has a
# `judge_model` key -- a KeyError the moment anything reads one.
    _NON_JUDGE_FILES = {"judgement_dropped.json", "judgement_comparison.json"}

    def judgement_results(self) -> list[dict]:
        """Load every judge's verdict file in this run, sorted by filename."""
        if not self.judgement_dir.exists():
            return []

        records = []
        for path in sorted(self.judgement_dir.glob("judgement_*.json")):
            if path.name in self._NON_JUDGE_FILES:
                continue
            record = read_json(path)
            # Shape check as well as name check: a per-judge file always
            # carries the model it came from.
            if isinstance(record, dict) and "judge_model" in record:
                records.append(record)
        return records

    # --- summary for listings ---------------------------------------------

    def summary(self) -> dict:
        """A compact description of this run, for the "Previous runs" page."""
        meta = self.metadata()
        generated = meta.get("generated_samples")
        if generated is None:
            generated = len(self.read_generation_manifest())

        verified = meta.get("verified_samples")
        if verified is None:
            verified = (
                len(read_json(self.verified_manifest_file))
                if self.verified_manifest_file.exists()
                else None
            )

        return {
            "run_id": self.run_id,
            "created_at": meta.get("created_at", ""),
            "source": meta.get("source", "generated"),
            "status": meta.get("status", "unknown"),
            "generator_model": meta.get("generator_model", ""),
            "judges": meta.get("judges", []),
            "generated_samples": generated,
            "verified_samples": verified,
            "detectors": len(list(self.detection_dir.glob("detection_*.json")))
            if self.detection_dir.exists() else 0,
            "has_evaluation": self.comparison_report_file.exists(),
            "label": meta.get("label", ""),
            # Set only on a perturbed run: the run its samples were rewritten
            # from. Surfaced so the clean/perturbed pair can always be found
            # again from either side.
            "derived_from": meta.get("derived_from", ""),
            "perturbations": meta.get("perturbations", []),
            # Generation of the samples: 1 for original, 2+ for a run whose
            # samples were processed again. Mirrors the _vN.0 id suffix.
            "version": meta.get("version", 1),
            "tag": meta.get("tag", ""),
            # "perturbed" or "original", stated rather than implied -- see
            # `sample_state`. Read by the re-analysis dropdown, a run's header
            # and the comparison page, so they cannot drift apart.
            "sample_state": sample_state(meta),
        }


# --- Module-level operations ---

def create_run(source: str = "generated", label: str = "",
               config_snapshot: dict | None = None,
               version: int = 1, tag: str = "") -> Run:
    """Start a new run directory and write its initial metadata."""
    ensure_dirs()

    tag_text = f"_{re.sub(r'[^a-z0-9]+', '-', tag.lower()).strip('-')}" if tag else ""
    version_text = "" if version <= 1 else f"_v{version}.0"
    suffix_text = f"{tag_text}{version_text}"
    run_id = f"{new_run_id()}{suffix_text}"

    # Guard against two runs starting inside the same second, which would
    # otherwise share a directory and interleave their samples.
    candidate = RUNS_DIR / run_id
    suffix = 1
    while candidate.exists():
        suffix += 1
        run_id = f"{new_run_id()}{suffix_text}-{suffix}"
        candidate = RUNS_DIR / run_id

    run = Run(run_id=run_id, root=candidate)
    for directory in (
        run.root, run.generation_dir, run.samples_dir,
        run.judgement_dir, run.detection_dir, run.evaluation_dir,
    ):
        directory.mkdir(parents=True, exist_ok=True)

    run.update_metadata(
        run_id=run_id,
        created_at=datetime.now(timezone.utc).isoformat(),
        source=source,
        label=label,
        version=version,
        tag=tag,
        status="created",
        config=config_snapshot or {},
    )
    return run


def load_run(run_id: str) -> Run:
    """Open an existing run by id."""
    if not is_valid_run_id(run_id):
        raise ValueError(f"Invalid run id: {run_id!r}")

    root = RUNS_DIR / run_id
    if not root.is_dir():
        raise FileNotFoundError(f"No such run: {run_id}")

    return Run(run_id=run_id, root=root)


def list_runs(newest_first: bool = True) -> list[Run]:
    """Return every run on disk."""
    if not RUNS_DIR.exists():
        return []

    directories = [
        path for path in RUNS_DIR.iterdir()
        if path.is_dir() and is_valid_run_id(path.name)
    ]
    directories.sort(key=lambda p: p.name, reverse=newest_first)
    return [Run(run_id=path.name, root=path) for path in directories]


def latest_run() -> Run | None:
    """The most recent run, or None if none exist yet."""
    runs = list_runs()
    return runs[0] if runs else None
