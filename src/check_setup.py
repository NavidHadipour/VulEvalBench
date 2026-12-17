"""Verify that a machine is ready to run An LLM-Based Benchmark Generation and Evaluation Framework.

Checks the interpreter version, the installed packages, the static-analysis
executables, the credential files and the model weights, and prints the fix for
each thing that is missing. Run it first on any new machine.
"""

from __future__ import annotations

import importlib
import importlib.util
import shutil
import sys
from pathlib import Path

# Make src/ importable when run as `python src/check_setup.py` from the root.
sys.path.insert(0, str(Path(__file__).resolve().parent))

OK, WARN, FAIL = "ok", "warn", "fail"
_results: list[tuple[str, str, str]] = []


def report(status: str, name: str, detail: str = "") -> None:
    """Record one check. Rendered as a table at the end."""
    _results.append((status, name, detail))


# --- Individual checks ---

def check_python() -> None:
    """Python 3.10+ is required for the `X | Y` union syntax used throughout."""
    v = sys.version_info
    if v >= (3, 10):
        report(OK, "Python", f"{v.major}.{v.minor}.{v.micro}")
    else:
        report(FAIL, "Python",
               f"{v.major}.{v.minor} found; 3.10 or newer is required")


def check_packages() -> None:
    """Import each library a toolset depends on.

    A missing one disables that toolset rather than failing the run.
    """
    required = {
        "requests": "pip install requests",
        "flask": "pip install flask",
        "sklearn": "pip install scikit-learn",
        "numpy": "pip install numpy",
        "pyflakes": "pip install pyflakes",
        "tf_keras": "pip install tensorflow-cpu tf-keras   (pretrained ML toolset)",
        # Checked by name even though no module imports it: the word2vec table
        # is a pickled gensim model, so without gensim the pretrained detector
        # reports itself unavailable and nothing explains why.
        "gensim": "pip install gensim   (needed to read the word2vec table)",
    }
    optional = {
        "anthropic": "only needed for Claude models: pip install anthropic",
        "laya": "only needed for the Laya typed model, as judge or "
                "detector: pip install laya",
    }
    for module, fix in required.items():
        try:
            importlib.import_module(module)
            report(OK, f"package: {module}")
        except ImportError:
            report(FAIL, f"package: {module}", fix)
    for module, note in optional.items():
        try:
            importlib.import_module(module)
            report(OK, f"package: {module}", "(optional)")
        except ImportError:
            report(WARN, f"package: {module}", note)


def check_static_tools() -> None:
    """Locate bandit and semgrep next to the interpreter, as the pipeline does."""
    # Resolve next to the running interpreter, exactly as static_tools.py does,
    # so this check agrees with what the pipeline will actually find.
    bin_dir = Path(sys.executable).parent
    for tool in ("bandit", "semgrep"):
        found = next(
            (p for p in (bin_dir / f"{tool}.exe", bin_dir / tool) if p.exists()),
            None,
        ) or shutil.which(tool)
        if found:
            report(OK, f"tool: {tool}", str(found))
        else:
            hint = f"pip install {tool}"
            if tool == "semgrep":
                hint += "   (needs >= 1.173 for a Windows binary)"
            report(FAIL, f"tool: {tool}", hint)

    # CodeQL is not a pip package, so requirements.txt cannot install it and
    # it has its own fetch step. It is in DEFAULT_TOOLS, so a missing copy
    # means the default pass runs one detector short rather than failing.
    try:
        from detectors.static_tools import codeql_path
        found = codeql_path()
    except Exception:                                        # noqa: BLE001
        found = None
    if found:
        report(OK, "tool: codeql", str(found))
    else:
        report(FAIL, "tool: codeql",
               "not installed -- run: python src/fetch_codeql.py   (it is in "
               "the default detector set, so a default run would otherwise be "
               "one detector short; check its licence first)")
        return

    # The queries live in a pack that ships separately from the CLI. Reported
    # on its own because a present CLI with no pack fails at analysis time,
    # several minutes into a run, with an error that reads like a tool fault.
    import config
    pack = config.codeql_pack()
    cached = Path.home() / ".codeql" / "packages" / pack
    if cached.is_dir() and any(cached.iterdir()):
        versions = sorted(p.name for p in cached.iterdir() if p.is_dir())
        report(OK, f"codeql pack: {pack}",
               ", ".join(versions) if versions else str(cached))
    else:
        report(WARN, f"codeql pack: {pack}",
               "not cached; the first run will download it. Fetch it now "
               "with: python src/fetch_codeql.py")


def check_credentials() -> None:
    """Confirm the judgment API URL and key were found; the rest are optional."""
    import common
    status = common.credential_status()
    if status["judgment_url"] and status["judgment_key"]:
        report(OK, "credentials: judgment API", "URL and key found")
    else:
        missing = [k for k in ("judgment_url", "judgment_key") if not status[k]]
        # The file usually exists on a fresh install, because bootstrap.py
        # copies the template in -- so "missing" without this would send the
        # user looking for a file that is sitting right there, unedited.
        exists = (common.PROJECT_ROOT / "api-keys.txt").exists()
        where = ("api-keys.txt still holds the example values -- replace them"
                 if exists else
                 "add them to api-keys.txt (copy api-keys.txt.example)")
        report(FAIL, "credentials: judgment API",
               f"missing {', '.join(missing)}: {where}, as judgment.url and "
               "judgment.key, or set them on the Models page")
    if status["anthropic_key"]:
        report(OK, "credentials: Anthropic", "(optional)")
    else:
        report(WARN, "credentials: Anthropic",
               "not set; Claude models unavailable. Add it to "
               "api-keys.txt as anthropic.key (optional)")
    if status["openai_key"]:
        report(OK, "credentials: OpenAI", "(optional)")
    else:
        report(WARN, "credentials: OpenAI",
               "not set; the GPT models are unavailable. Add it to "
               "api-keys.txt as openai.key (optional)")
    if status["typesafe_key"]:
        report(OK, "credentials: TypeSafe (Jev)", "(optional)")
    else:
        report(WARN, "credentials: TypeSafe (Jev)",
               "not set; Jev is unavailable as a judge and as a detector. "
               "Jev is in early access -- add the key to api-keys.txt as "
               "typesafe.key (optional)")

    # Reported rather than judged: an added endpoint is by definition not
    # something this script knows the requirements of.
    extra = common.custom_endpoints()
    if extra:
        report(OK, "credentials: added endpoints", ", ".join(sorted(extra)))


def check_ollama() -> None:
    """Confirm the local server answers and the configured generator tag is pulled."""
    import config
    import providers
    if not providers.ollama_available():
        report(FAIL, "Ollama server",
               f"nothing answering at {config.OLLAMA_BASE_URL} -- "
               "install Ollama and run: ollama serve")
        report(FAIL, "Ollama model", "(server down, cannot check)")
        return
    report(OK, "Ollama server", config.OLLAMA_BASE_URL)
    models = providers.list_ollama_models()
    if config.GENERATOR_MODEL in models:
        report(OK, "Ollama model", config.GENERATOR_MODEL)
    else:
        report(FAIL, "Ollama model",
               f"'{config.GENERATOR_MODEL}' not pulled -- run: "
               f"ollama pull {config.GENERATOR_MODEL}"
               + (f"   (pulled: {', '.join(models)})" if models else ""))


def check_pretrained_models() -> None:
    """Confirm the downloaded ML weights are present and loadable."""
    import config
    from common import MODELS_DIR

    try:
        from detectors.ml_models import family_available
    except Exception as exc:  # noqa: BLE001
        report(FAIL, "pretrained ML models", f"cannot import detector: {exc}")
        return

    if family_available("ml_farasat"):
        report(OK, "pretrained: BiLSTM",
               str(MODELS_DIR / config.BILSTM_DIR))
    else:
        report(FAIL, "pretrained: BiLSTM",
               "weights missing -- run: python src/fetch_models.py")



def check_cwe_hierarchy() -> None:
    """Confirm the cached MITRE hierarchy exists; without it matching is exact-only."""
    import cwe_taxonomy
    h = cwe_taxonomy.load_hierarchy()
    if h.get("children"):
        report(OK, "CWE hierarchy", f"MITRE catalogue v{h.get('version')}")
    else:
        report(WARN, "CWE hierarchy",
               "not built; exact CWE matching only. Run: python src/cwe_taxonomy.py")


def check_hardware() -> None:
    """Report the compute profile. Informational -- it can never fail.

    Not a pass/fail check: there is no wrong answer to "what hardware is
    this". It is here because the two facts it reports are the ones that make
    a run slow for reasons nothing else in the output explains -- a hybrid CPU
    whose efficiency cores drag a thread pool down, and a GPU that is present
    but unreachable by the installed library build.
    """
    import hardware

    found = hardware.machine()
    cpu = found.cpu
    topology = f"{cpu.physical} physical / {cpu.logical} logical"
    if cpu.hybrid:
        topology += f", {cpu.performance} performance"
    report(OK, "CPU", f"{topology}; {hardware.torch_threads()} threads "
                      "for torch, TensorFlow left at its own default")

    accelerators = found.accelerators
    if accelerators:
        gpu = accelerators[0]
        memory = f", {gpu.memory_mb} MB" if gpu.memory_mb else ""
        report(OK, "GPU", f"{gpu.name} ({gpu.vendor}{memory})")
    elif found.gpus:
        report(OK, "GPU", f"{found.gpus[0].name} -- integrated, so every "
                          "stage runs on the CPU")
    else:
        report(OK, "GPU", "none detected; every stage runs on the CPU")

    # Only meaningful once torch is installed, and it is the single most
    # misleading configuration there is: a CPU-only wheel on a CUDA machine
    # runs correctly and an order of magnitude slower, with nothing to show
    # why.
    if importlib.util.find_spec("torch") is not None:
        torch_report = hardware.configure_torch()
        device = torch_report.get("device", "cpu")
        if device != "cpu":
            report(OK, "torch device", f"{device} "
                                       f"({torch_report.get('backend')})")
        elif accelerators:
            report(WARN, "torch device",
                   f"cpu -- {torch_report.get('reason')}")
        else:
            report(OK, "torch device", "cpu (no accelerator to use)")


def check_writable() -> None:
    """Confirm runs/ and logs/ can be created and written where the code lives."""
    import common
    for d in (common.RUNS_DIR, common.LOGS_DIR):
        try:
            d.mkdir(parents=True, exist_ok=True)
            probe = d / ".write_test"
            probe.write_text("ok", encoding="utf-8")
            probe.unlink()
            report(OK, f"writable: {d.name}/")
        except OSError as exc:
            report(FAIL, f"writable: {d.name}/", str(exc))


# --- Main ---

def main() -> int:
    """Run every check, print the checklist, and return 0 only if none failed."""
    for check in (check_python, check_packages, check_static_tools,
                  check_credentials, check_ollama, check_pretrained_models,
                  check_cwe_hierarchy, check_hardware, check_writable):
        try:
            check()
        except Exception as exc:  # noqa: BLE001 - one broken check must not hide the rest
            report(FAIL, check.__name__, f"check itself crashed: {exc}")

    symbol = {OK: "[ ok ]", WARN: "[warn]", FAIL: "[FAIL]"}
    width = max(len(name) for _, name, _ in _results) + 2

    print()
    print("An LLM-Based Benchmark Generation and Evaluation Framework")
    print("setup check")
    print("-" * 72)
    for status, name, detail in _results:
        print(f"  {symbol[status]}  {name:<{width}} {detail}")
    print("-" * 72)

    failures = sum(1 for s, _, _ in _results if s == FAIL)
    warnings = sum(1 for s, _, _ in _results if s == WARN)
    if failures:
        print(f"  {failures} required check(s) failed -- fix the [FAIL] lines above.")
        return 1
    print(f"  All required checks passed"
          + (f" ({warnings} optional item(s) missing)." if warnings else "."))
    print("  Next: python web/app.py   then open http://localhost:8000")
    return 0


if __name__ == "__main__":
    sys.exit(main())
