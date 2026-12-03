"""Install the CodeQL CLI into tools/codeql/.

CodeQL is the one detector in this framework that pip cannot install. It is a
standalone several-hundred-megabyte CLI published as a per-platform zip, and
its licence does not permit this project to redistribute it -- so it is
fetched from GitHub's own release at setup time rather than committed. The
archive is checked against the SHA-256 GitHub publishes beside it before
anything is unpacked.

It lands in tools/codeql/, which is the first place `codeql_path()` looks, so
no configuration follows a successful install.

LICENCE. The CodeQL CLI is not open source. GitHub's terms permit academic
research per user but grant analysis only of an "Open Source Codebase", and
restrict automated analysis outside that case. This script downloads it on
request and prints that notice; reading it is the user's decision to make, not
this project's.

Run with:
    python src/fetch_codeql.py                  # install if missing
    python src/fetch_codeql.py --force          # reinstall over an existing copy
    python src/fetch_codeql.py --version latest # newest release, not the pinned one
    python src/fetch_codeql.py --skip-pack      # CLI only, fetch queries on first run
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import shutil
import stat
import subprocess
import sys
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import config
from common import PROJECT_ROOT

RELEASE_BASE = "https://github.com/github/codeql-cli-binaries/releases/download"
LATEST_API = (
    "https://api.github.com/repos/github/codeql-cli-binaries/releases/latest"
)

# Which published asset each platform needs. The release carries no Windows
# ARM build, so an ARM Windows machine takes the x64 zip and runs it under
# emulation -- which works, and is better than refusing to install.
# macOS ships one universal binary for both Intel and Apple Silicon.
ASSETS = {
    ("windows", "amd64"): "codeql-win64.zip",
    ("windows", "arm64"): "codeql-win64.zip",
    ("linux", "amd64"): "codeql-linux64.zip",
    ("linux", "arm64"): "codeql-linux-arm64.zip",
    ("darwin", "amd64"): "codeql-osx64.zip",
    ("darwin", "arm64"): "codeql-osx64.zip",
}

TOOLS_DIR = PROJECT_ROOT / "tools"
INSTALL_DIR = TOOLS_DIR / "codeql"


def platform_key() -> tuple[str, str]:
    """This machine as (system, architecture), in the spellings ASSETS uses."""
    system = platform.system().lower()
    machine = platform.machine().lower()
    if machine in ("x86_64", "amd64", "x64"):
        architecture = "amd64"
    elif machine in ("arm64", "aarch64"):
        architecture = "arm64"
    else:
        architecture = machine
    return system, architecture


def asset_name() -> str:
    """The release asset for this machine, or exit with what it is."""
    key = platform_key()
    asset = ASSETS.get(key)
    if asset is None:
        raise SystemExit(
            f"No CodeQL release asset for {key[0]}/{key[1]}. The published "
            "builds are win64, linux64, linux-arm64 and osx64 -- download one "
            "manually from "
            "https://github.com/github/codeql-cli-binaries/releases and "
            f"unpack it to {INSTALL_DIR}"
        )
    return asset


def resolve_version(requested: str) -> str:
    """Pinned version, or the newest tag if the caller asked for 'latest'."""
    if requested != "latest":
        return requested
    try:
        with urllib.request.urlopen(LATEST_API, timeout=60) as response:
            return json.load(response)["tag_name"]
    except (urllib.error.URLError, OSError, KeyError, ValueError) as exc:
        raise SystemExit(
            f"Could not ask GitHub for the latest CodeQL release: {exc}\n"
            f"Retry without --version, which uses the pinned "
            f"{config.CODEQL_VERSION}."
        ) from exc


def download(url: str, target: Path) -> None:
    """Stream one file to disk, reporting progress on a single line.

    Streamed in chunks rather than read whole: the archive is over 400 MB and
    holding it in memory would fail on a small machine for no reason. Written
    to a `.part` name first, so an interrupted download cannot leave a
    truncated zip that the next run mistakes for a finished one.
    """
    staging = target.with_suffix(target.suffix + ".part")
    staging.parent.mkdir(parents=True, exist_ok=True)
    try:
        with urllib.request.urlopen(url, timeout=120) as response:
            total = int(response.headers.get("Content-Length") or 0)
            done = 0
            with staging.open("wb") as handle:
                while True:
                    chunk = response.read(1 << 20)
                    if not chunk:
                        break
                    handle.write(chunk)
                    done += len(chunk)
                    if total:
                        print(f"\r    {done / 1e6:7.1f} / {total / 1e6:.1f} MB"
                              f"  ({done * 100 // total}%)", end="", flush=True)
                    else:
                        print(f"\r    {done / 1e6:7.1f} MB",
                              end="", flush=True)
        print()
    except (urllib.error.URLError, OSError) as exc:
        staging.unlink(missing_ok=True)
        raise SystemExit(f"Download failed: {exc}\n  URL: {url}") from exc
    staging.replace(target)


def published_checksum(url: str) -> str | None:
    """The SHA-256 GitHub publishes beside an asset, or None if unreachable.

    A missing checksum file is a warning rather than a failure: it means the
    download cannot be verified, not that it is known bad.
    """
    try:
        with urllib.request.urlopen(url, timeout=60) as response:
            text = response.read().decode("utf-8", "replace")
    except (urllib.error.URLError, OSError):
        return None
    # Format is "<hex>  <filename>".
    first = text.strip().split()
    return first[0] if first else None


def file_digest(path: Path) -> str:
    """SHA-256 of a file, read in chunks."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def extract(archive: Path, destination: Path) -> None:
    """Unpack the distribution, restoring the executable bits.

    zipfile does not apply the stored Unix mode, so on Linux and macOS a
    plain `extractall` produces a tree whose launcher and extractor binaries
    are not executable -- the CLI then fails with "permission denied" for a
    reason that has nothing to do with the install. The mode is taken from
    each entry's `external_attr` and reapplied. On Windows the bits carry no
    meaning and are skipped.
    """
    destination.mkdir(parents=True, exist_ok=True)
    restore_modes = os.name != "nt"
    with zipfile.ZipFile(archive) as bundle:
        for entry in bundle.infolist():
            bundle.extract(entry, destination)
            if not restore_modes or entry.is_dir():
                continue
            mode = entry.external_attr >> 16
            if mode:
                os.chmod(destination / entry.filename, stat.S_IMODE(mode))


def executable() -> Path | None:
    """The installed CLI, whatever this platform names it."""
    for name in ("codeql.exe", "codeql"):
        candidate = INSTALL_DIR / name
        if candidate.exists():
            return candidate
    return None


def installed_version() -> str | None:
    """The version of the copy already in tools/codeql/, if it runs."""
    binary = executable()
    if binary is None:
        return None
    try:
        out = subprocess.run(
            [str(binary), "version", "--format=terse"],
            capture_output=True, text=True, timeout=120,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    return (out.stdout or "").strip() or None


def fetch_query_pack(binary: Path, pack: str) -> bool:
    """Pre-download the query pack so the first analysis needs no network.

    Without this the pack is fetched by `database analyze --download` during
    the first run, which turns a setup-time download into a surprise in the
    middle of a benchmark -- and fails the whole detector on a machine that is
    offline or behind a proxy.
    """
    print(f"\n  Fetching the query pack: {pack}")
    try:
        out = subprocess.run(
            [str(binary), "pack", "download", pack],
            capture_output=True, text=True, timeout=1800,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        print(f"    FAILED ({exc})")
        return False
    if out.returncode != 0:
        print(f"    FAILED (exit {out.returncode})")
        print("   ", (out.stderr or out.stdout or "").strip()[-400:])
        return False
    for line in (out.stdout or "").splitlines():
        if "installed" in line.lower() or "did not need" in line.lower():
            print(f"    {line.strip()}")
    return True


def main() -> int:
    """Install the CodeQL CLI and its query pack, then report the result."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--force", action="store_true",
                        help="reinstall even if tools/codeql/ already works")
    parser.add_argument("--version", default=config.CODEQL_VERSION,
                        help="release tag to install, or 'latest' "
                             f"(default: {config.CODEQL_VERSION})")
    parser.add_argument("--skip-pack", action="store_true",
                        help="install the CLI only; the query pack is then "
                             "downloaded during the first run")
    parser.add_argument("--keep-archive", action="store_true",
                        help="leave the downloaded zip in tools/ instead of "
                             "deleting it after a successful unpack")
    args = parser.parse_args()

    pack = config.codeql_pack()

    print("\nInstalling the CodeQL CLI into", INSTALL_DIR)
    print("-" * 72)

    present = installed_version()
    if present and not args.force:
        print(f"  CLI            already installed: {present}")
        binary = executable()
        ok = True if args.skip_pack else fetch_query_pack(binary, pack)
        print("-" * 72)
        print("  CodeQL is ready. Re-run with --force to reinstall.")
        return 0 if ok else 1

    version = resolve_version(args.version)
    asset = asset_name()
    url = f"{RELEASE_BASE}/{version}/{asset}"
    archive = TOOLS_DIR / asset

    print(f"  platform       {'/'.join(platform_key())}")
    print(f"  release        {version}")
    print(f"  asset          {asset}")
    print(f"\n  Downloading {url}")
    download(url, archive)

    expected = published_checksum(f"{url}.checksum.txt")
    if expected is None:
        print("  WARNING: GitHub's checksum file was unreachable, so this "
              "download could not be verified.")
    else:
        actual = file_digest(archive)
        if actual != expected:
            archive.unlink(missing_ok=True)
            raise SystemExit(
                "  SHA-256 MISMATCH -- the download was corrupted or is not "
                f"the published file, so it was deleted.\n    expected "
                f"{expected}\n    got      {actual}"
            )
        print(f"  SHA-256 verified against GitHub's published checksum.")

    # Replaced rather than unpacked over: a half-removed old distribution
    # mixed with a new one is far harder to diagnose than a missing directory.
    if INSTALL_DIR.exists():
        print(f"  Removing the existing {INSTALL_DIR}")
        shutil.rmtree(INSTALL_DIR, ignore_errors=True)

    print("  Unpacking")
    extract(archive, TOOLS_DIR)

    if not args.keep_archive:
        archive.unlink(missing_ok=True)

    binary = executable()
    if binary is None:
        raise SystemExit(
            f"  Unpacked, but no CodeQL binary at {INSTALL_DIR}. The archive "
            "layout may have changed; unpack it by hand and set CODEQL_PATH."
        )

    confirmed = installed_version()
    if confirmed is None:
        raise SystemExit(
            f"  {binary} is in place but would not run. On Linux and macOS "
            "check that it is executable; otherwise run it directly to see "
            "the error."
        )
    print(f"  CLI            {confirmed} at {binary}")

    ok = True if args.skip_pack else fetch_query_pack(binary, pack)

    print("-" * 72)
    print("  LICENCE: the CodeQL CLI is not open source. GitHub's terms grant")
    print("  analysis only of an OSI-licensed open-source codebase unless you")
    print("  hold a GitHub Advanced Security licence. See")
    print(f"  {INSTALL_DIR / 'LICENSE.md'}")
    print("-" * 72)
    if not ok:
        print("  The CLI is installed but the query pack is not. The first "
              "run will try again over the network.")
        return 1
    print("  CodeQL detector: ready.")
    print("  Next: python src/check_setup.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
