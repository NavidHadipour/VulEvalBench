"""Alternative input source -- analyse real code instead of generated samples.

Clones a GitHub repository or reads a local directory, copies the Python files
into a run under neutral filenames, and writes a manifest with no labels. Runs
built this way support agreement measures but not accuracy, since nothing
establishes ground truth.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

import config
import runstore
from common import INGEST_DIR, ensure_dirs, get_logger, slugify, write_json

# Directories never worth analysing: dependencies, build output, caches and
# version-control internals. Including them would swamp a run with thousands of
# third-party files that say nothing about the project being studied.
SKIP_DIRECTORIES = {
    ".git", ".hg", ".svn", ".venv", "venv", "env", "node_modules",
    "__pycache__", ".mypy_cache", ".pytest_cache", ".ruff_cache", ".tox",
    "build", "dist", "site-packages", ".eggs", ".idea", ".vscode",
}

# Files below this are usually `__init__.py` stubs with nothing to analyse;
# files above it are usually generated code or vendored bundles, and they blow
# past the embedding model's context window.
MIN_FILE_BYTES = 200
MAX_FILE_BYTES = 100_000

# Only a well-formed https GitHub URL is accepted, validated against a strict
# pattern rather than sanitised: a string beginning `--upload-pack=` would
# otherwise be read by git as an option and could run a command. `subprocess`
# is also called with an argument list and no shell.
GITHUB_URL_RE = re.compile(
    r"^https://(?:www\.)?github\.com/"
    r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+"
    r"(?:\.git)?/?$"
)


def _is_skipped(path: Path, root: Path) -> bool:
    """True if any directory between `root` and `path` is on the skip list."""
    return any(
        part in SKIP_DIRECTORIES
        for part in path.relative_to(root).parts[:-1]
    )


def collect_python_files(root: Path, limit: int) -> list[Path]:
    """Find analysable Python files under `root`."""
    candidates: list[Path] = []

    for path in sorted(root.rglob("*.py")):
        if not path.is_file() or _is_skipped(path, root):
            continue
        try:
            size = path.stat().st_size
        except OSError:
            continue
        if not (MIN_FILE_BYTES <= size <= MAX_FILE_BYTES):
            continue
        candidates.append(path)
        if len(candidates) >= limit:
            break

    return candidates


def _clone_repository(url: str, destination: Path, log) -> Path:
    """Shallow-clone a GitHub repository."""
    if not GITHUB_URL_RE.match(url):
        raise SystemExit(
            f"Not an accepted GitHub URL: {url!r}\n"
            "Expected the form https://github.com/owner/repository"
        )

    if shutil.which("git") is None:
        raise SystemExit(
            "git is not installed or not on PATH, so a repository cannot be "
            "cloned. Install git, or ingest a local directory instead."
        )

    if destination.exists():
        # A previous ingest of the same repository. Removed so the clone is of
        # the current head rather than a stale copy silently reused.
        shutil.rmtree(destination, ignore_errors=True)

    log.info(f"  cloning {url}")
    process = subprocess.run(
        ["git", "clone", "--depth", "1", "--quiet", url, str(destination)],
        capture_output=True, text=True, timeout=600,
    )
    if process.returncode != 0:
        raise SystemExit(
            f"git clone failed: {process.stderr.strip()[:400]}"
        )
    return destination


def ingest(
    source: str,
    max_files: int = 40,
    label: str = "",
    on_progress=None,
) -> dict:
    """Ingest real Python code into a new run."""
    ensure_dirs()

    is_github = source.startswith("http://") or source.startswith("https://")
    kind = "github" if is_github else "local"

    run = runstore.create_run(
        source=kind,
        label=label or source,
        config_snapshot={"source": source, "max_files": max_files},
    )
    log = get_logger(run.run_id, on_progress)

    log.info(f"Run {run.run_id}")
    log.info(f"Ingesting {kind} source: {source}")

    # --- resolve the source to a directory of files ------------------------
    if is_github:
        workdir = _clone_repository(
            source, INGEST_DIR / slugify(source), log
        )
        files = collect_python_files(workdir, max_files)
    else:
        path = Path(source).expanduser()
        if not path.exists():
            raise SystemExit(f"No such path: {path}")
        if path.is_file():
            if path.suffix != ".py":
                raise SystemExit(f"Not a Python file: {path}")
            files = [path]
            workdir = path.parent
        else:
            workdir = path
            files = collect_python_files(path, max_files)

    if not files:
        run.update_metadata(status="failed", error="No usable Python files.")
        raise SystemExit(
            f"No analysable Python files found under {workdir}.\n"
            f"Files must be between {MIN_FILE_BYTES} and {MAX_FILE_BYTES} "
            "bytes and outside dependency or cache directories."
        )

    log.info(f"  found {len(files)} analysable Python file(s)")

    # --- copy into the run, renaming neutrally -----------------------------
    # The run holds its own immutable copy, so a later re-analysis reads exactly
    # the bytes that were scored. Filenames are neutral because a detector must
    # not infer anything from the path; the original is kept in the manifest.
    manifest: list[dict] = []
    for position, path in enumerate(files, start=1):
        sample_id = f"sample_{position:03d}"
        filename = f"{sample_id}.py"

        try:
            # errors="replace" rather than failing: real repositories contain
            # files with declared encodings that do not match their bytes, and
            # one such file should not abort the ingest.
            code = path.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            log.warning(f"    skipped {path.name}: {exc}")
            continue

        (run.samples_dir / filename).write_text(code, encoding="utf-8")

        try:
            origin = str(path.relative_to(workdir))
        except ValueError:
            origin = path.name

        manifest.append({
            "id": sample_id,
            "file": filename,
            # No ground truth exists for real code -- see the module docstring.
            "label": config.LABEL_UNKNOWN,
            "cwe": None,
            "cwe_name": "",
            "context": kind,
            "difficulty": "",
            "origin_path": origin,
            "origin_source": source,
            "lines": len(code.splitlines()),
        })

    write_json(run.generation_manifest_file, manifest)

    run.update_metadata(
        status="ingested",
        generator_model=f"{kind}:{source}",
        generated_samples=len(manifest),
        ingested_from=source,
        has_ground_truth=False,
    )

    log.info(f"Ingested {len(manifest)} file(s) into {run.samples_dir}")
    log.info(
        "These samples have no ground-truth labels, so accuracy-style metrics "
        "will be omitted. Tool agreement (Cohen's kappa) remains valid."
    )

    return {
        "run_id": run.run_id,
        "source": source,
        "kind": kind,
        "samples": len(manifest),
    }


def main() -> None:
    """Ingest a source named on the command line."""
    if len(sys.argv) < 2:
        raise SystemExit(
            "Usage:\n"
            "  python src/ingest.py https://github.com/owner/repo\n"
            "  python src/ingest.py C:\\path\\to\\project"
        )

    summary = ingest(sys.argv[1], on_progress=print)
    print(f"\nRun id: {summary['run_id']}")


if __name__ == "__main__":
    main()
