"""One-command install for An LLM-Based Benchmark Generation and Evaluation Framework.

Everything a fresh clone needs, in the order it has to happen: a virtual
environment, the pip dependencies, the pretrained ML weights, the CodeQL CLI
and its query pack, a credentials file to fill in, and the setup check.

    python src/bootstrap.py

Run it with any Python 3.10+ on PATH -- it creates the virtual environment
itself and then calls every later step with that environment's interpreter, so
nothing is installed into the system Python. Safe to re-run: each step detects
what is already in place and skips it, so an interrupted install is resumed by
running the same command again.

This module deliberately imports nothing from src/. It has to run before the
dependencies exist, so it uses the standard library only and never the
project's own modules.

Options:
    --skip-codeql      leave CodeQL out (see the licence note it prints)
    --skip-models      leave the pretrained ML weights out
    --force-codeql     reinstall CodeQL over an existing copy
    --no-venv          install into the Python running this script
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import venv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
VENV_DIR = PROJECT_ROOT / ".venv"
REQUIREMENTS = PROJECT_ROOT / "requirements.txt"
CREDENTIALS = PROJECT_ROOT / "api-keys.txt"
CREDENTIALS_EXAMPLE = PROJECT_ROOT / "api-keys.txt.example"

MINIMUM_PYTHON = (3, 10)

# Each step's outcome, printed as a table at the end. A failed step does not
# abort the run: the later steps are independent of each other, and a user who
# has just waited out a 420 MB download should not have to start over because
# an unrelated step failed.
_results: list[tuple[str, str, str]] = []

OK, SKIP, FAIL = "ok", "skip", "FAIL"


def record(status: str, name: str, detail: str = "") -> None:
    """Record one step's outcome."""
    _results.append((status, name, detail))


def heading(text: str) -> None:
    """Announce a step, so a long download is attributable while it runs."""
    print(f"\n=== {text} ===", flush=True)


def venv_python(root: Path) -> Path:
    """The interpreter inside a virtual environment, named per platform."""
    if os.name == "nt":
        return root / "Scripts" / "python.exe"
    return root / "bin" / "python"


def run(command: list[str], label: str) -> bool:
    """Run one step, streaming its output. True if it succeeded.

    Output is inherited rather than captured: these steps take minutes and
    print progress, and swallowing that would leave the user staring at a
    silent terminal wondering whether a 420 MB download had stalled.
    """
    print(f"  $ {' '.join(str(c) for c in command)}", flush=True)
    try:
        completed = subprocess.run(command, cwd=PROJECT_ROOT)
    except OSError as exc:
        record(FAIL, label, str(exc))
        return False
    if completed.returncode != 0:
        record(FAIL, label, f"exit {completed.returncode}")
        return False
    return True


def check_python() -> None:
    """Refuse early on an interpreter too old for the project's syntax."""
    if sys.version_info < MINIMUM_PYTHON:
        raise SystemExit(
            f"Python {'.'.join(map(str, MINIMUM_PYTHON))} or newer is "
            f"required; this is {sys.version.split()[0]}. Install a newer "
            "Python and run this script with it."
        )


def ensure_venv(use_venv: bool) -> Path:
    """Create .venv if it is missing, and return the interpreter to use."""
    if not use_venv:
        record(SKIP, "virtual environment", "--no-venv")
        return Path(sys.executable)

    interpreter = venv_python(VENV_DIR)
    if interpreter.exists():
        record(OK, "virtual environment", f"{VENV_DIR} (already present)")
        return interpreter

    heading("Creating the virtual environment")
    print(f"  {VENV_DIR}", flush=True)
    try:
        venv.EnvBuilder(with_pip=True, upgrade_deps=False).create(VENV_DIR)
    except Exception as exc:                                 # noqa: BLE001
        raise SystemExit(
            f"Could not create a virtual environment at {VENV_DIR}: {exc}\n"
            "On Debian and Ubuntu this usually means python3-venv is missing: "
            "sudo apt install python3-venv"
        ) from exc

    if not interpreter.exists():
        raise SystemExit(
            f"The virtual environment was created but {interpreter} is not "
            "there. Create it by hand and re-run with --no-venv using its "
            "interpreter."
        )
    record(OK, "virtual environment", str(VENV_DIR))
    return interpreter


def install_requirements(python: Path) -> None:
    """Install the pip dependencies into the chosen interpreter."""
    heading("Installing the Python dependencies")
    if not REQUIREMENTS.exists():
        record(FAIL, "pip dependencies", f"{REQUIREMENTS} is missing")
        return
    # pip is upgraded first because the pinned floors in requirements.txt
    # include wheels that older pip resolvers decline to install.
    run([str(python), "-m", "pip", "install", "--upgrade", "pip"],
        "pip upgrade")
    if run([str(python), "-m", "pip", "install", "-r", str(REQUIREMENTS)],
           "pip dependencies"):
        record(OK, "pip dependencies", "requirements.txt")


def fetch_models(python: Path, skip: bool) -> None:
    """Download the pretrained ML detector weights."""
    if skip:
        record(SKIP, "pretrained ML weights", "--skip-models")
        return
    heading("Fetching the pretrained ML weights (~30 MB)")
    if run([str(python), str(PROJECT_ROOT / "src" / "fetch_models.py")],
           "pretrained ML weights"):
        record(OK, "pretrained ML weights", "models/")


def fetch_codeql(python: Path, skip: bool, force: bool) -> None:
    """Install the CodeQL CLI and its query pack."""
    if skip:
        record(SKIP, "CodeQL CLI", "--skip-codeql; the static toolset then "
                                   "runs two detectors instead of three")
        return
    heading("Installing CodeQL (~420 MB download, ~700 MB unpacked)")
    print("  The CodeQL CLI is not open source. GitHub's terms grant analysis",
          flush=True)
    print("  only of an OSI-licensed open-source codebase unless you hold a",
          flush=True)
    print("  GitHub Advanced Security licence. Re-run with --skip-codeql to",
          flush=True)
    print("  leave it out.", flush=True)
    command = [str(python), str(PROJECT_ROOT / "src" / "fetch_codeql.py")]
    if force:
        command.append("--force")
    if run(command, "CodeQL CLI"):
        record(OK, "CodeQL CLI", "tools/codeql/")


def seed_credentials() -> None:
    """Copy the credentials template so there is a file to edit.

    Copied rather than generated, and never overwritten: the file is the one
    thing here that can hold a secret, and clobbering a filled-in one would
    destroy the only copy of a key the user may not have elsewhere.
    """
    heading("Preparing the credentials file")
    if CREDENTIALS.exists():
        record(OK, "credentials file", f"{CREDENTIALS.name} already exists; "
                                       "left untouched")
        return
    if not CREDENTIALS_EXAMPLE.exists():
        record(FAIL, "credentials file", f"{CREDENTIALS_EXAMPLE} is missing")
        return
    shutil.copyfile(CREDENTIALS_EXAMPLE, CREDENTIALS)
    record(OK, "credentials file",
           f"created {CREDENTIALS.name} -- fill in judgment.url and "
           "judgment.key")


def report_ollama() -> None:
    """Report whether the generator backend is present. Never fails.

    Ollama is an installer, not a pip package, so this script cannot put it
    there -- but saying so here is better than letting the setup check be the
    first mention of it.
    """
    if shutil.which("ollama"):
        record(OK, "Ollama", "found; pull a generator with: "
                             "ollama pull qwen2.5-coder:3b")
    else:
        record(SKIP, "Ollama", "not installed -- generation needs it. Get it "
                               "from https://ollama.com/download, then: "
                               "ollama pull qwen2.5-coder:3b")


def main() -> int:
    """Install everything, then print what happened and what is left to do."""
    parser = argparse.ArgumentParser(
        description=__doc__.splitlines()[0],
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--skip-codeql", action="store_true",
                        help="do not install the CodeQL CLI")
    parser.add_argument("--skip-models", action="store_true",
                        help="do not download the pretrained ML weights")
    parser.add_argument("--force-codeql", action="store_true",
                        help="reinstall CodeQL over an existing copy")
    parser.add_argument("--no-venv", action="store_true",
                        help="install into the Python running this script "
                             "instead of creating .venv")
    args = parser.parse_args()

    check_python()

    print("An LLM-Based Benchmark Generation and Evaluation Framework")
    print("bootstrap")
    print(f"  project    {PROJECT_ROOT}")
    print(f"  python     {sys.version.split()[0]} ({sys.executable})")

    python = ensure_venv(not args.no_venv)
    install_requirements(python)
    fetch_models(python, args.skip_models)
    fetch_codeql(python, args.skip_codeql, args.force_codeql)
    seed_credentials()
    report_ollama()

    heading("Verifying the installation")
    check = subprocess.run(
        [str(python), str(PROJECT_ROOT / "src" / "check_setup.py")],
        cwd=PROJECT_ROOT,
    )

    symbol = {OK: "[ ok ]", SKIP: "[skip]", FAIL: "[FAIL]"}
    width = max(len(name) for _, name, _ in _results) + 2
    print()
    print("Bootstrap summary")
    print("-" * 72)
    for status, name, detail in _results:
        print(f"  {symbol[status]}  {name:<{width}} {detail}")
    print("-" * 72)

    failures = [name for status, name, _ in _results if status == FAIL]
    if failures:
        print(f"  {len(failures)} step(s) failed: {', '.join(failures)}")
        print("  Fix the cause and run this script again -- the steps that "
              "succeeded are skipped.")
        return 1

    print("  Every install step succeeded.")
    if check.returncode != 0:
        # Separated deliberately. On a first install the setup check always
        # fails on the judging credentials, which no script can supply, and a
        # user who reads that as "the install broke" will start over for
        # nothing.
        print("  The setup check above still reports [FAIL] lines. Those are")
        print("  configuration, not installation -- each one names its own fix,")
        print("  and the usual one is the judging API key.")
    relative = venv_python(VENV_DIR).relative_to(PROJECT_ROOT)
    print(f"\n  Add your judging credentials to {CREDENTIALS.name}, then:")
    print(f"      {relative} web/app.py      # http://localhost:8000")
    # The setup check's own exit code is passed through rather than reported as
    # a step of its own: it is the authority on whether the installation is
    # usable, and it fails on things this script cannot fix.
    return check.returncode


if __name__ == "__main__":
    sys.exit(main())
