"""Shared infrastructure: filesystem layout, credentials, logging, small utils.

Every pipeline stage imports from here, so the location of a run, the format of
the credential files and the way logs are written are defined in exactly one
place. Holds no benchmark logic.
"""

from __future__ import annotations

import json
import logging
import re
import threading
import time
import unicodedata
from datetime import datetime
from pathlib import Path

# --- Project layout ---
# Paths derive from this file's own location, not the working directory, so
# the scripts behave identically wherever they are launched from.
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Persistent, append-only store of every run ever made: a new run never
# overwrites an old one, so a dataset that produced an interesting result can
# always be revisited. Named for what it holds -- each run directory is one
# generated dataset together with the judgements and scores taken over it.
RUNS_DIR = PROJECT_ROOT / "Dataset"

# One log file per run, plus a rolling application log for the web server.
LOGS_DIR = PROJECT_ROOT / "logs"

# Where trained ML detector artefacts (vectorisers, fitted classifiers) are
# cached so a model is not retrained on every evaluation.
MODELS_DIR = PROJECT_ROOT / "models"

# Working copies of code pulled in from GitHub or a local directory.
INGEST_DIR = PROJECT_ROOT / "ingested"

# The unified credential store: every API this installation can reach, in one
# hand-editable file. See the module docstring for the format.
KEYS_FILE = PROJECT_ROOT / "api-keys.txt"


def ensure_dirs() -> None:
    """Create every top-level output directory if it does not already exist."""
    for directory in (RUNS_DIR, LOGS_DIR, MODELS_DIR, INGEST_DIR):
        directory.mkdir(parents=True, exist_ok=True)


# --- Credentials ---

# api-keys.txt is the only credential store. Earlier versions also read three
# per-service files (api-key-judgment.txt and friends); they were removed, so
# a credential that is not in this file does not exist as far as the framework
# is concerned.

# --- The unified store ---

# Entry names the shipped providers read; everything else in the file is a
# user-added endpoint. Deleting `judgment` breaks the uni judges, deleting
# a user entry breaks only the models registered against it.
RESERVED_ENTRIES = {
    "judgment": "the OpenAI-compatible judgment endpoint (url + key)",
    "anthropic": "Anthropic, for Claude models (key)",
    "openai": "OpenAI, for the GPT models (key)",
    "typesafe": "TypeSafe, which serves Jev (key)",
}

# The fields an entry may carry. Anything else is refused rather than stored:
# a mistyped field would otherwise sit in the file looking configured while no
# provider ever reads it.
KEY_FIELDS = ("url", "key")

# `name.field = "value"`. The value is captured inside quotes so a trailing
# comment can never be swallowed into the secret.
_ENTRY_RE = re.compile(
    r'^\s*([A-Za-z0-9_-]+)\.([A-Za-z0-9_-]+)\s*=\s*"([^"]*)"\s*$'
)
# The same unquoted, for a hand-edited file; a trailing `#` comment is cut.
_BARE_ENTRY_RE = re.compile(
    r"^\s*([A-Za-z0-9_-]+)\.([A-Za-z0-9_-]+)\s*=\s*([^#\n]+?)\s*$"
)

_KEYS_HEADER = """\
# An LLM-Based Benchmark Generation and Evaluation Framework
# Credentials -- every API this installation can reach.
#
# One entry per line:
#
#     <name>.<field> = "<value>"
#
# `judgment`, `anthropic`, `openai` and `typesafe` are read by the shipped
# providers.
# Any other name carrying both a url and a key becomes a selectable
# OpenAI-compatible backend; register a model against it on the Models page.
#
# Excluded from version control. Edit it here or on the Models page.
"""


def _parse_keys_file(path: Path) -> dict[str, dict[str, str]]:
    """Parse the unified store into `{entry name: {field: value}}`."""
    if not path.exists():
        return {}

    entries: dict[str, dict[str, str]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = _ENTRY_RE.match(line) or _BARE_ENTRY_RE.match(line)
        if not match:
            continue
        name, field, value = match.groups()
        value = value.strip().strip('"')
        if not value:
            continue
        field = field.strip().lower()
        if field == "url":
            # rstrip("/") normalises the base URL so callers can always append
            # "/v1/..." without risking a double slash.
            value = value.rstrip("/")
        entries.setdefault(name.strip().lower(), {})[field] = value
    return entries


def load_keys() -> dict[str, dict[str, str]]:
    """Every credential this installation has, as `{name: {field: value}}`."""
    return _parse_keys_file(KEYS_FILE)


def save_keys(entries: dict[str, dict[str, str]]) -> None:
    """Write the unified store, reserved entries first, then the rest sorted.
    """
    lines = [_KEYS_HEADER.rstrip()]
    ordered = [n for n in RESERVED_ENTRIES if n in entries]
    ordered += sorted(n for n in entries if n not in RESERVED_ENTRIES)
    for name in ordered:
        fields = entries[name]
        if not fields:
            continue
        lines.append("")
        for field in sorted(fields, key=lambda f: (f != "url", f)):
            lines.append(f'{name}.{field} = "{fields[field]}"')
    KEYS_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")


def validate_key_entry(name: str, field: str, value: str) -> list[str]:
    """Check one proposed credential. Returns problems, empty if acceptable."""
    problems: list[str] = []
    name = (name or "").strip()
    field = (field or "").strip().lower()
    value = (value or "").strip()

    if not name:
        problems.append("a name is required")
    elif not re.fullmatch(r"[A-Za-z0-9_-]+", name):
        # The name becomes a provider id in models.local.json and a value in a
        # form, so it is refused rather than quietly sanitised.
        problems.append("the name may contain only letters, digits, hyphens "
                        "and underscores")

    if field not in KEY_FIELDS:
        problems.append(f"field must be one of: {', '.join(KEY_FIELDS)}")

    if not value:
        problems.append("a value is required")
    elif '"' in value:
        problems.append("the value may not contain a double quote")
    elif field == "url" and not value.startswith(("http://", "https://")):
        problems.append("a url must start with http:// or https://")

    return problems


def set_key(name: str, field: str, value: str) -> list[str]:
    """Add or replace one credential. Returns problems, empty on success."""
    problems = validate_key_entry(name, field, value)
    if problems:
        return problems

    name = name.strip().lower()
    field = field.strip().lower()
    value = value.strip()
    if field == "url":
        value = value.rstrip("/")

    # Seeded from the merged view, so the first write through the UI carries the
    # superseded files across: writing only the new entry would leave
    # api-keys.txt holding one field and the rest elsewhere.
    entries = load_keys()
    entries.setdefault(name, {})[field] = value
    save_keys(entries)
    return []


def delete_key(name: str, field: str | None = None) -> list[str]:
    """Remove one field, or the whole entry when `field` is None."""
    name = (name or "").strip().lower()
    entries = load_keys()
    if name not in entries:
        return [f"there is no credential named {name!r}"]

    if field:
        field = field.strip().lower()
        if field not in entries[name]:
            return [f"{name} has no {field}"]
        del entries[name][field]
        if not entries[name]:
            del entries[name]
    else:
        del entries[name]

    save_keys(entries)
    return []


def mask_secret(value: str, field: str = "key") -> str:
    """Render a credential for display without disclosing it."""
    if field == "url":
        return value
    if len(value) <= 16:
        return "*" * 8
    return f"{value[:8]}...{value[-4:]}"


def custom_endpoints() -> dict[str, dict[str, str]]:
    """User-added OpenAI-compatible endpoints, as `{name: {url, key}}`."""
    return {
        name: fields
        for name, fields in load_keys().items()
        if name not in RESERVED_ENTRIES
        and not is_placeholder(fields.get("url"))
        and not is_placeholder(fields.get("key"))
    }


def keys_summary() -> list[dict]:
    """Every credential, masked, for the Models page."""
    rows = []
    for name, fields in sorted(load_keys().items()):
        for field in sorted(fields, key=lambda f: (f != "url", f)):
            rows.append({
                "name": name,
                "field": field,
                "masked": mask_secret(fields[field], field),
                "reserved": name in RESERVED_ENTRIES,
                "purpose": RESERVED_ENTRIES.get(name, ""),
            })
    return rows


def load_judgment_credentials() -> dict[str, str]:
    """Return `{base_url, api_key}` for the judgment / OpenAI-compatible API.
    """
    return endpoint_credentials("judgment")


def endpoint_credentials(name: str) -> dict[str, str]:
    """Return `{base_url, api_key}` for one OpenAI-compatible endpoint."""
    fields = load_keys().get(name, {})
    missing = [f for f in ("url", "key") if not fields.get(f)]
    if missing:
        raise SystemExit(
            f"The {name!r} endpoint is missing: {', '.join(missing)}.\n"
            f"Add it to {KEYS_FILE.name} in {PROJECT_ROOT}, or on the Models "
            "page of the web UI:\n\n"
            f'{name}.url = "https://llms.example.edu"\n'
            f'{name}.key = "sk-..."\n'
        )
    # Returned under the historical names because every caller and every
    # error message in providers.py already speaks them.
    return {"base_url": fields["url"], "api_key": fields["key"]}


# Template text from api-keys.txt.example. src/bootstrap.py copies that file
# into place so a new installation has something to edit, which makes an
# unedited placeholder the normal FIRST state of every install -- and a
# placeholder is a non-empty string, so without this it would register as a
# working credential and fail much later, at the first API call, with an
# authentication error that says nothing about the real cause.
#
# Both tests are deliberately narrow, because a false positive here would tell
# a user with working credentials that they have none: no real key ends in
# three dots, and no real endpoint is hosted on an example domain.
_PLACEHOLDER_HOSTS = (
    "example.edu", "example.com", "example.org", "example.net",
    "your-endpoint",
)


def is_placeholder(value: str | None) -> bool:
    """True if a credential value is unedited template text, or empty."""
    text = (value or "").strip().strip('"').strip()
    if not text:
        return True
    if text.endswith("..."):
        return True
    lowered = text.lower()
    return any(host in lowered for host in _PLACEHOLDER_HOSTS)


def _real(value: str | None) -> str | None:
    """A credential value, or None if it is absent or still template text."""
    return None if is_placeholder(value) else value


def load_anthropic_key() -> str | None:
    """Return the Anthropic key, or None if absent."""
    return _real(load_keys().get("anthropic", {}).get("key"))


def load_openai_key() -> str | None:
    """Return the OpenAI API key, or None if absent."""
    return _real(load_keys().get("openai", {}).get("key"))


def load_typesafe_key() -> str | None:
    """Return the TypeSafe API key for Jev, or None if absent."""
    return _real(load_keys().get("typesafe", {}).get("key"))


def credential_status() -> dict[str, bool]:
    """Report which credentials are available, for display in the web UI."""
    keys = load_keys()
    judgment = keys.get("judgment", {})
    return {
        "judgment_url": not is_placeholder(judgment.get("url")),
        "judgment_key": not is_placeholder(judgment.get("key")),
        "anthropic_key": load_anthropic_key() is not None,
        "openai_key": load_openai_key() is not None,
        "typesafe_key": load_typesafe_key() is not None,
        # How many user-added endpoints are fully configured, so the status
        # panel can report them without naming or revealing any of them.
        "custom_endpoints": len(custom_endpoints()),
    }



def new_run_id(prefix: str = "run") -> str:
    """Build a sortable, human-readable identifier for a new run."""
    stamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    return f"{prefix}_{stamp}"


# The most recently created run logger, for low-level modules that occasionally
# have something the operator must read but are handed no logger. Safe because
# the web layer runs one job at a time on a single worker thread.
_ACTIVE_LOGGER: logging.Logger | None = None


def active_logger() -> logging.Logger | None:
    """The current run's logger, or None outside a run."""
    return _ACTIVE_LOGGER


# --- Logging ---
# Two destinations, always both: a durable per-run file under logs/ and an
# in-memory callback the web UI streams. One helper for both is what keeps the
# terminal, the file and the browser showing the same lines.
def get_logger(run_id: str, on_progress=None) -> logging.Logger:
    """Create a logger that writes to `logs/<run_id>.log` and to a callback."""
    ensure_dirs()

    logger = logging.getLogger(f"benchmark.{run_id}")
    logger.setLevel(logging.INFO)
    # Stop records propagating to the root logger, which Flask also writes to;
    # without this every pipeline line would appear twice in the console.
    logger.propagate = False

    # Remove handlers left over from a previous call for this same run id.
    for handler in list(logger.handlers):
        logger.removeHandler(handler)
        handler.close()

    file_handler = logging.FileHandler(
        LOGS_DIR / f"{run_id}.log", encoding="utf-8"
    )
    file_handler.setFormatter(
        logging.Formatter("%(asctime)s  %(levelname)-7s  %(message)s")
    )
    logger.addHandler(file_handler)

    if on_progress is not None:
        logger.addHandler(_CallbackHandler(on_progress))

    global _ACTIVE_LOGGER
    _ACTIVE_LOGGER = logger
    return logger


class _CallbackHandler(logging.Handler):
    """Logging handler that forwards each formatted line to a callable."""

    def __init__(self, callback) -> None:
        super().__init__()
        self.callback = callback

    def emit(self, record: logging.LogRecord) -> None:
        """Forward one formatted log line to the callback."""
        # A failing progress callback (a closed browser connection, say) must
        # never take down the pipeline thread that is doing the real work.
        try:
            self.callback(record.getMessage())
        except Exception:  # noqa: BLE001 - swallowed, see above
            pass




def progress_snapshot(info: dict | None) -> dict | None:
    """A progress figure with its clock-derived fields brought up to date."""
    if not info:
        return None

    started = info.get("monotonic_start")
    if started is None:
        return dict(info)

    elapsed = max(0.0, time.monotonic() - started)
    done = info.get("done", 0)
    total = info.get("total", 0)

    eta = None
    # Withheld until a few items and a whole second are in -- an estimate from
    # one sample of a parallel pool is worse than none -- and at the end, where
    # it would read "0s left" beside a stage already writing results.
    if 3 <= done < total and elapsed >= 1:
        eta = round((total - done) * elapsed / done)

    return {**info, "elapsed_seconds": round(elapsed), "eta_seconds": eta}


# --- Progress reporting ---
# A second channel alongside the log: a stage printing nothing for hundreds of
# samples looks hung, while a line per sample buries everything else.
# Completions go to a callback the browser redraws in place, and every tenth of
# the way is also logged. See docs/decisions.md.
class Progress:
    """Thread-safe completion counter for one stage's per-sample work."""

    def __init__(self, label: str, total: int, log=None, on_count=None,
                 unit: str = "samples") -> None:
        self.label = label
        self.total = max(0, int(total))
        self.unit = unit
        self.done = 0
        self._log = log
        self._on_count = on_count
        self._started = time.monotonic()
        # Milestone spacing for the log. One tenth of the way, with a floor of
        # 1 so a run of three samples still reports rather than dividing to 0.
        self._step = max(1, self.total // 10)
        self._next_log = self._step
        # Guards the counter. The thread pools call tick() concurrently, and
        # two threads incrementing at once would lose a completion.
        self._lock = threading.Lock()
        self._report()

    def _report(self) -> None:
        """Push the current count to the callback. Caller holds the lock."""
        if self._on_count is None:
            return
        try:
            self._on_count({
                "label": self.label,
                "unit": self.unit,
                "done": self.done,
                "total": self.total,
                "monotonic_start": self._started,
            })
        except Exception:  # noqa: BLE001 - swallowed, see Args
            pass

    def tick(self, n: int = 1) -> int:
        """Record `n` completed items. Returns the new total done."""
        with self._lock:
            self.done += n
            # Not at the very end: the stage logs its own summary line there,
            # and "753/753 (100%)" immediately above it says nothing new.
            due = self._next_log <= self.done < self.total
            if due:
                self._next_log = ((self.done // self._step) + 1) * self._step
            self._report()
            if due and self._log is not None:
                percent = round(100 * self.done / self.total)
                self._log.info(
                    f"    {self.label}: {self.done}/{self.total} "
                    f"{self.unit} ({percent}%)"
                )
            return self.done

    def wrap(self, function):
        """Wrap a one-argument function so each call ticks when it returns."""
        def counted(item):
            try:
                return function(item)
            finally:
                self.tick()
        return counted

    def close(self) -> None:
        """Clear the live counter, leaving the stage's own summary to speak."""
        if self._on_count is None:
            return
        try:
            self._on_count(None)
        except Exception:  # noqa: BLE001 - see Args
            pass


# --- Small utilities ---

def slugify(text: str) -> str:
    """Reduce arbitrary text to a safe filename fragment."""
    normalised = unicodedata.normalize("NFKD", text)
    ascii_only = normalised.encode("ascii", "ignore").decode("ascii")
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "-", ascii_only)
    return cleaned.strip("-").lower() or "unnamed"


def read_json(path: Path) -> dict | list:
    """Read a UTF-8 JSON file."""
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: dict | list) -> None:
    """Write `payload` as indented UTF-8 JSON, creating parent directories."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
