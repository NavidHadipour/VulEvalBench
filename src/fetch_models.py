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


# --- DetectVul (Tran, Tran & Le 2024) ---
# Published on the Hugging Face hub rather than in the paper's repository.
# Each variant is an MPNet encoder plus the statement classifier trained on
# top of it, about 586 MB per variant. Opt-in: `--detectvul`, because it is
# two orders of magnitude larger than the word2vec families above.
DETECTVUL_REPO = "https://huggingface.co/DetectVul/DetectVul/resolve/main"

# The tokenizer files matter as much as the weights here: the checkpoint's
# vocabulary carries the 500 VAR_/FUNC_/CLASS_ placeholder tokens the model
# was trained with, and the masking in detectors/detectvul.py is defined
# against the base vocabulary size. A stock all-mpnet-base-v2 tokenizer would
# silently change what the model sees.
DETECTVUL_FILES = {
    "embs": (
        "config.json",
        "pytorch_model.bin",
        "tokenizer.json",
        "tokenizer_config.json",
        "special_tokens_map.json",
        "added_tokens.json",
        "vocab.txt",
    ),
    "classifier": (
        "config.json",
        "pytorch_model.bin",
    ),
}


def _download_streaming(url: str, target: Path, force: bool) -> str:
    """Fetch one large file in chunks.

    Separate from `_download` above, which reads the whole response into
    memory -- fine for a few hundred KB of word2vec, not for a 438 MB tensor
    file on a machine that is also running a model.
    """
    if target.exists() and target.stat().st_size > 0 and not force:
        return "present"
    target.parent.mkdir(parents=True, exist_ok=True)
    staging = target.with_suffix(target.suffix + ".part")
    try:
        request = urllib.request.Request(
            url, headers={"User-Agent": "VulEvalBench/fetch_models"}
        )
        with urllib.request.urlopen(request, timeout=120) as response,                 staging.open("wb") as handle:
            while True:
                chunk = response.read(1 << 20)           # 1 MiB
                if not chunk:
                    break
                handle.write(chunk)
        size = staging.stat().st_size
        if size == 0:
            staging.unlink()
            return "empty response"
        staging.replace(target)
        return f"{size // (1 << 20)} MB" if size >= (1 << 20) \
            else f"{size // 1024} KB"
    except (urllib.error.URLError, OSError) as exc:
        staging.unlink(missing_ok=True)
        return f"FAILED ({exc})"


def fetch_detectvul(variant: str, force: bool) -> list[tuple[str, str]]:
    """Download one DetectVul checkpoint into models/detectvul/<variant>/."""
    target_dir = MODELS_DIR / config.DETECTVUL_DIR / variant
    results: list[tuple[str, str]] = []

    for part, filenames in DETECTVUL_FILES.items():
        for filename in filenames:
            url = f"{DETECTVUL_REPO}/models/{variant}/{part}/{filename}"
            status = _download_streaming(
                url, target_dir / part / filename, force
            )
            results.append((f"DetectVul {variant}: {part}/{filename}", status))

    return results


def main() -> int:
    """Download both families and print a status table."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--force", action="store_true",
                        help="re-download files that are already present")
    # Opt-in rather than default: this one checkpoint is ~586 MB against a
    # few hundred KB for the two word2vec families, so a plain run of this
    # script does what it always did.
    parser.add_argument("--detectvul", action="store_true",
                        help="also fetch the DetectVul checkpoint "
                             "(~586 MB, from the Hugging Face hub)")
    parser.add_argument("--detectvul-variant",
                        default=config.DETECTVUL_VARIANT,
                        help="which DetectVul checkpoint to fetch "
                             f"(default: {config.DETECTVUL_VARIANT})")
    parser.add_argument("--only-detectvul", action="store_true",
                        help="fetch the DetectVul checkpoint and nothing else")
    args = parser.parse_args()

    ensure_dirs()
    print("\nFetching pretrained ML detector weights into", MODELS_DIR)
    print("-" * 72)

    results: list[tuple[str, str]] = []

    if not args.only_detectvul:
        results += fetch_family(
            "Passau BiLSTM", FARASAT_RAW, config.BILSTM_DIR,
            FARASAT_WEIGHTS, FARASAT_WORD2VEC, args.force, "Model-BiLSTM",
        )

    if args.detectvul or args.only_detectvul:
        print(f"  (DetectVul: {args.detectvul_variant}, ~586 MB)")
        results += fetch_detectvul(args.detectvul_variant, args.force)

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
