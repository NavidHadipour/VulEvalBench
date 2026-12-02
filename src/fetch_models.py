"""Download the pretrained ML detector weights into models/.

Fetches each family's network and the one word2vec table it was trained
against, verifying what it gets rather than assuming the download succeeded.
The weights are large binaries and are not committed.

Run with:
    python src/fetch_models.py            # fetch what is missing
    python src/fetch_models.py --force    # re-download everything
"""

from __future__ import annotations

import argparse
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import config
from common import MODELS_DIR, ensure_dirs

FARASAT_RAW = (
    "https://raw.githubusercontent.com/Tf-arch/"
    "Python-Source-Code-Vulnerability-Detection/main"
)
# The authors' own weight filenames. The Passau repository capitalises
# inconsistently -- five files start with an upper-case B and two do not --
# so the exact spellings are listed rather than generated from a pattern.
FARASAT_WEIGHTS = {
    "sql": "bidirectional_LSTM_model_sql.h5",
    "xss": "Bidirectional_LSTM_model_xss.h5",
    "command_injection": "Bidirectional_LSTM_model_command_injection.h5",
    "remote_code_execution": "Bidirectional_LSTM_model_remote_code_execution.h5",
    "path_disclosure": "Bidirectional_LSTM_model_path_disclosure.h5",
    "open_redirect": "Bidirectional_LSTM_model_open_redirect.h5",
    "xsrf": "bidirectional_LSTM_model_xsrf.h5",
}

# Filenames encode mincount-iterations-size. Each family's network was trained
# against one specific table, so these are fixed by the weights.
FARASAT_WORD2VEC = "word2vec_withString10-200-300.model"   # 300-dim, complete

# Local names the pipeline expects. Normalised to one pattern so
# lstm_pipeline can address every family with a single format string.
LOCAL_PATTERN = "model_{vulnerability}.h5"


def _download(url: str, target: Path, force: bool) -> str:
    """Fetch one file, returning a short status word for the report."""
    if target.exists() and target.stat().st_size > 0 and not force:
        return "present"
    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        # Written to a temporary name first so an interrupted download cannot
        # leave a truncated file that later looks "present" and fails to load.
        staging = target.with_suffix(target.suffix + ".part")
        with urllib.request.urlopen(url, timeout=120) as response:
            staging.write_bytes(response.read())
        if staging.stat().st_size == 0:
            staging.unlink()
            return "empty response"
        staging.replace(target)
        return f"{target.stat().st_size // 1024} KB"
    except (urllib.error.URLError, OSError) as exc:
        return f"FAILED ({exc})"


def fetch_family(name: str, base_url: str, subdir: str,
                 weights: dict[str, str], word2vec: str,
                 force: bool, weight_prefix: str) -> list[tuple[str, str]]:
    """Download one model family's weights and embedding table."""
    target_dir = MODELS_DIR / subdir
    results: list[tuple[str, str]] = []

    for vulnerability, remote_name in weights.items():
        local = target_dir / LOCAL_PATTERN.format(vulnerability=vulnerability)
        status = _download(f"{base_url}/{weight_prefix}/{remote_name}", local, force)
        results.append((f"{name}: {vulnerability}", status))

    results.append((f"{name}: word2vec",
                    _download(f"{base_url}/wordtovec_models/{word2vec}",
                              target_dir / word2vec, force)))
    return results


def main() -> int:
    """Download the pretrained family and print a status table."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--force", action="store_true",
                        help="re-download files that are already present")
    args = parser.parse_args()

    ensure_dirs()
    print("\nFetching pretrained ML detector weights into", MODELS_DIR)
    print("-" * 72)

    results: list[tuple[str, str]] = []

    results += fetch_family(
        "Passau BiLSTM", FARASAT_RAW, config.BILSTM_DIR,
        FARASAT_WEIGHTS, FARASAT_WORD2VEC, args.force, "Model-BiLSTM",
    )

    width = max(len(label) for label, _ in results) + 2
    for label, status in results:
        print(f"  {label:<{width}} {status}")
    print("-" * 72)

    failures = [label for label, status in results if status.startswith("FAILED")]
    if failures:
        print(f"  {len(failures)} download(s) failed -- check the network and retry.")
        return 1

    print("  Passau BiLSTM detector: ready.")
    print("  Next: python src/check_setup.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
