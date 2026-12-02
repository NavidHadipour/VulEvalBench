"""Defends the pipeline against models that pad their output to the cap.

Learns a per-model response budget from what that model actually needs, and
stops generation when a response degenerates into whitespace. State lives with
the installation, not in the repository. See docs/decisions.md for the
measurement that forced this.
"""

from __future__ import annotations

import math
import sys
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import PROJECT_ROOT, active_logger, read_json, write_json

STATE_FILE = PROJECT_ROOT / "budgets.local.json"

# --- Stop sequences ---
# Literal strings, because that is all a `stop` parameter accepts on either
# the vLLM or the Ollama side, so each shape a padding loop is built from has
# to be spelled out: bare newlines, and newlines followed by two- or
# four-space indentation. The repeat counts are the smallest that cannot occur
# in real output -- a JSON formatter puts at most one newline between tokens.
#
# Absent: a run of plain spaces or tabs with no newline. Deep
# indentation in a nested schema could reach one legitimately, and this list
# has to be safe for schemas this project has never seen.
#
# See docs/decisions.md for the measurement that forced this guard.
PADDING_STOPS = (
    "\n" * 6,
    "\n  " * 8,
    "\n    " * 8,
)

# Trailing whitespace this long, on a response that exhausted its budget, is a
# loop rather than formatting. Set well above anything an indent could produce,
# so the classification never fires on a merely verbose model.
PADDING_MIN_FILLER_CHARS = 200

# Confirmed padding events before the budget is reduced. Two rather than one
# because a single stalled response could be a fluke of one awkward sample,
# and the cost of waiting is two slow calls, once, ever.
PADDING_CONFIRM = 2

# The learned cap is this multiple of the longest useful response seen. Three
# leaves room for a sample that needs noticeably more than the longest so far
# without giving the loop back the minutes it was wasting.
BUDGET_MARGIN = 3

# Floor for a learned cap, so a model whose useful responses have all been
# tiny still gets room for a complete object with a real explanation in it.
MIN_LEARNED_BUDGET = 384

# Used only when a backend reports no token usage, to turn characters into an
# estimated token count. Low, so it overestimates tokens and the resulting
# cap comes out generous rather than tight.
CHARS_PER_TOKEN = 3.0


_LOCK = threading.Lock()
_STATE: dict | None = None

_UNSAVED = 0
# A judging pass makes one call per sample per judge, so saving on every one
# would mean hundreds of writes of the same few numbers. Transitions that
# change a decision are always written immediately, regardless of this.
SAVE_EVERY = 10

# Observations that raised inside the accounting, kept rather than discarded so
# `report()` can show that the guard stopped measuring -- otherwise a broken
# detector is indistinguishable from a well-behaved set of models.
_ACCOUNTING_ERRORS = 0
_LAST_ACCOUNTING_ERROR: list[str] = []


def _key(model: str, requested: int) -> str:
    """Identify one call shape: a model at a particular budget."""
    return f"{model}@{requested}"


def _load() -> dict:
    """The persisted state, read once per process."""
    global _STATE
    if _STATE is None:
        try:
            loaded = read_json(STATE_FILE)
            _STATE = loaded if isinstance(loaded, dict) else {}
        except (OSError, ValueError):
            # Missing is the normal first-run case; corrupt is recoverable by
            # relearning. Neither is worth failing a run over.
            _STATE = {}
    return _STATE


_DEFAULTS = {
    "calls": 0,
    "padded": 0,
    "recovered": 0,
    "peak_useful_tokens": 0,
    "filler_tokens": 0,
    "shrink_disabled": False,
}


def _entry(state: dict, key: str) -> dict:
    """The record for one call shape, with any missing counter filled in."""
    entry = state.setdefault(key, {})
    for name, default in _DEFAULTS.items():
        entry.setdefault(name, default)
    return entry


def _save(state: dict) -> None:
    """Persist state, ignoring write failures."""
    global _UNSAVED
    _UNSAVED = 0
    try:
        write_json(STATE_FILE, state)
    except OSError:
        pass


def flush() -> None:
    """Write out any observations the interval has not yet persisted."""
    with _LOCK:
        if _UNSAVED:
            _save(_load())


def _log(message: str) -> None:
    """Write to the active run log if there is one, else stay quiet."""
    logger = active_logger()
    if logger is not None:
        logger.warning(message)


def stop_sequences() -> list[str]:
    """Stop strings for a grammar-guided backend."""
    return list(PADDING_STOPS)


def split_filler(text: str) -> tuple[str, str]:
    """Split a response into its useful prefix and its trailing whitespace."""
    useful = text.rstrip()
    return useful, text[len(useful):]


def _useful_tokens(result, useful: str, text: str) -> int:
    """Estimate how many of a response's tokens carried content."""
    reported = getattr(result, "output_tokens", 0) or 0
    if reported and text:
        return max(1, math.ceil(reported * len(useful) / len(text)))
    return max(1, math.ceil(len(useful) / CHARS_PER_TOKEN))


def budget_for(model: str, requested: int) -> int:
    """The budget to actually send for this call."""
    with _LOCK:
        state = _load()
        entry = state.get(_key(model, requested))
        if (entry is None
                or entry.get("shrink_disabled")
                or entry.get("padded", 0) < PADDING_CONFIRM):
            return requested
        cap = max(
            MIN_LEARNED_BUDGET,
            entry.get("peak_useful_tokens", 0) * BUDGET_MARGIN,
        )
        return min(requested, cap)


def observe(model: str, requested: int, sent: int, result) -> None:
    """Record what one response looked like and adapt."""
    global _ACCOUNTING_ERRORS
    try:
        _observe(model, requested, sent, result)
    except Exception as exc:  # noqa: BLE001 - see docstring
        _ACCOUNTING_ERRORS += 1
        _LAST_ACCOUNTING_ERROR.append(f"{type(exc).__name__}: {exc}")
        del _LAST_ACCOUNTING_ERROR[:-1]


def _observe(model: str, requested: int, sent: int, result) -> None:
    text = getattr(result, "raw_text", "") or ""
    meta = getattr(result, "meta", None) or {}
    finish = str(meta.get("finish_reason", ""))
    output_tokens = getattr(result, "output_tokens", 0) or 0
    repaired = bool(getattr(result, "data", None)
                    and result.data.get("__repaired__"))

    useful, filler = split_filler(text)
    # Some backends report no finish reason, so exhaustion is also inferred
    # from the token count reaching the budget that was sent.
    hit_cap = finish in ("length", "max_tokens") or (
        bool(sent) and output_tokens >= sent
    )
    is_padding = hit_cap and len(filler) >= PADDING_MIN_FILLER_CHARS
    useful_tokens = _useful_tokens(result, useful, text)

    with _LOCK:
        state = _load()
        entry = _entry(state, _key(model, requested))
        entry["calls"] += 1

        was_confirmed = entry["padded"] >= PADDING_CONFIRM
        peak_before = entry["peak_useful_tokens"]
        entry["peak_useful_tokens"] = max(peak_before, useful_tokens)
        notable = False

        if is_padding:
            entry["padded"] += 1
            entry["filler_tokens"] += max(0, output_tokens - useful_tokens)
            if entry["padded"] == PADDING_CONFIRM and not was_confirmed:
                notable = True
                cap = max(MIN_LEARNED_BUDGET,
                          entry["peak_useful_tokens"] * BUDGET_MARGIN)
                _log(
                    f"{model} pads its output to the token cap: "
                    f"{PADDING_CONFIRM} responses used their whole "
                    f"{requested}-token budget with only ~{useful_tokens} "
                    f"tokens of content, the rest trailing whitespace. "
                    f"Capping its budget at {min(requested, cap)} tokens for "
                    f"the rest of this run and remembering it in "
                    f"{STATE_FILE.name}. Verdicts are unaffected -- the "
                    f"object is recovered as before -- but a padded response "
                    f"loses its last field, so expect an empty reasoning on "
                    f"those samples."
                )
        elif hit_cap and sent < requested:
            # The opposite signature: a reduced budget ran out on real
            # content. This model was not looping, it was cut off.
            if not entry["shrink_disabled"]:
                entry["shrink_disabled"] = True
                notable = True
                _log(
                    f"{model} exhausted the reduced {sent}-token budget on "
                    f"real output, not whitespace, so the padding cap was "
                    f"wrong for it. Restoring the full {requested} tokens and "
                    f"not reducing this model again. One response was cut "
                    f"short; later ones are unaffected."
                )
        elif finish == "stop" and repaired:
            # Generation ended without closing the object and repair salvaged it.
            # Either a padding stop fired mid-loop or the model emitted its
            # end-of-turn token early; the two are indistinguishable from the
            # response alone, since a stop string is excluded from the output it
            # halted. The consequence is the same either way: the response's
            # last field is missing.
            entry["recovered"] += 1

        global _UNSAVED
        _UNSAVED += 1
        decision_changed = (
            notable or entry["peak_useful_tokens"] > peak_before * 1.2
        )
        if decision_changed or _UNSAVED >= SAVE_EVERY:
            _save(state)


def report() -> dict:
    """Per-call-shape totals, for the run log and the run detail page."""
    with _LOCK:
        out = {key: dict(entry) for key, entry in _load().items()}
    if _ACCOUNTING_ERRORS:
        out["__accounting_errors__"] = {
            "count": _ACCOUNTING_ERRORS,
            "last": _LAST_ACCOUNTING_ERROR[-1] if _LAST_ACCOUNTING_ERROR
            else "",
        }
    return out


def baseline() -> dict:
    """A counter snapshot, for reporting one stage's share of the totals."""
    with _LOCK:
        return {key: dict(entry) for key, entry in _load().items()}


def summary_lines(since: dict | None = None) -> list[str]:
    """Human-readable lines describing every model caught padding."""
    lines = []
    snapshot = report()
    prior = since or {}
    broken = snapshot.pop("__accounting_errors__", None)
    if broken:
        lines.append(
            f"the padding guard failed to measure {broken['count']} "
            f"response(s) and may not have adapted: {broken['last']}"
        )
    for key, entry in sorted(snapshot.items()):
        was = prior.get(key, {})
        padded = entry.get("padded", 0) - was.get("padded", 0)
        recovered = entry.get("recovered", 0) - was.get("recovered", 0)
        if not padded and not recovered:
            continue
        model, _, requested = key.rpartition("@")
        parts = []
        if padded:
            parts.append(f"{padded} response(s) ran to the cap")
        if recovered:
            parts.append(
                f"{recovered} response(s) ended early and were "
                f"recovered without their last field"
            )
        wasted = entry.get("filler_tokens", 0) - was.get("filler_tokens", 0)
        if wasted:
            parts.append(f"~{wasted:,} tokens of whitespace")
        # Reported only when this stage is the one that disabled it, so the
        # notice appears once rather than in every stage from then on.
        if entry.get("shrink_disabled") and not was.get("shrink_disabled"):
            parts.append("budget reduction disabled after a real truncation")
        lines.append(
            f"{model} at a {requested}-token budget: " + "; ".join(parts)
        )
    return lines


def reset(model: str | None = None) -> None:
    """Forget what was learned, for one model or for everything."""
    with _LOCK:
        state = _load()
        if model is None:
            state.clear()
        else:
            for key in [k for k in state if k.rpartition("@")[0] == model]:
                del state[key]
        _save(state)
