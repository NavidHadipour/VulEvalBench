"""User-editable model registry: add or remove models without touching code.

Reads and writes models.local.json, an overlay on the models config.py ships,
so an installation can point the pipeline at its own endpoints. Validates ids
strictly because an id reaches both a filename and a URL path.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import config
from common import PROJECT_ROOT, read_json, write_json

REGISTRY_FILE = PROJECT_ROOT / "models.local.json"

# The four stages a model can be registered for. Order is pipeline order, and
# the web page and CLI both render them in it.
ROLES = ("generator", "judge", "llm_detector", "ml")

# Backends a registered API model can name. These are the shipped ones: a
# registry entry may not invent a backend, because something has to know how
# to make the call.
API_PROVIDERS = ("passau", "anthropic", "systemone", "ollama")


def api_providers() -> tuple[str, ...]:
    """The shipped backends plus every endpoint added to api-keys.txt."""
    try:
        from common import custom_endpoints

        return API_PROVIDERS + tuple(sorted(custom_endpoints()))
    except Exception:                                        # noqa: BLE001
        # A malformed api-keys.txt must not make the registry unusable; the
        # shipped backends keep working and the Keys panel reports the file.
        return API_PROVIDERS

# An `ml` entry is local weights, not an API call, so it carries no provider
# and instead must say where the weights are and what shape they have.
ML_REQUIRED_FIELDS = ("directory", "word2vec", "dimensions")

_EMPTY: dict = {"version": 1, "models": [], "disabled": []}


# --------------------------------------------------------------------------
# storage

def load() -> dict:
    """Read the overlay, returning an empty one if it does not exist."""
    if not REGISTRY_FILE.exists():
        return dict(_EMPTY)
    try:
        data = read_json(REGISTRY_FILE)
    except (json.JSONDecodeError, OSError) as exc:
        print(f"WARNING: {REGISTRY_FILE.name} could not be read ({exc}); "
              "falling back to the shipped model list.", file=sys.stderr)
        return dict(_EMPTY)

    if not isinstance(data, dict):
        return dict(_EMPTY)
    data.setdefault("version", 1)
    data.setdefault("models", [])
    data.setdefault("disabled", [])
    if not isinstance(data["models"], list):
        data["models"] = []
    if not isinstance(data["disabled"], list):
        data["disabled"] = []
    return data


def save(data: dict) -> None:
    """Write the overlay back."""
    write_json(REGISTRY_FILE, data)


# --------------------------------------------------------------------------
# the shipped defaults, per role

def builtin_models(role: str) -> dict[str, str]:
    """The models config.py ships for one role, as {id: display name}."""
    if role == "generator":
        # The configured generator is the only one named in config; everything
        # else for this role is a locally pulled tag.
        return {config.GENERATOR_MODEL: config.GENERATOR_MODEL}
    if role in ("judge", "llm_detector"):
        return {
            **config.JUDGMENT_MODELS,
            **config.ANTHROPIC_MODELS,
            **config.OPENAI_MODELS,
            **config.SYSTEMONE_MODELS,
        }
    if role == "ml":
        # Imported lazily: ml_models imports tensorflow, which is slow and
        # unnecessary for anyone only listing or editing the registry.
        from detectors.ml_models import family_labels
        return family_labels()
    return {}


# --------------------------------------------------------------------------
# the merged view

def _entries(role: str | None = None) -> list[dict]:
    """Overlay entries, optionally filtered to one role."""
    out = []
    for entry in load()["models"]:
        if not isinstance(entry, dict) or not entry.get("id"):
            continue
        if role and role not in (entry.get("roles") or []):
            continue
        out.append(entry)
    return out


def disabled_ids() -> set[str]:
    """Model ids the installation has hidden."""
    return {str(i) for i in load()["disabled"]}


def models_for(role: str) -> dict[str, str]:
    """Every model available for a role, as {id: display name}."""
    merged = dict(builtin_models(role))
    for entry in _entries(role):
        merged[entry["id"]] = entry.get("name") or entry["id"]
    for model_id in disabled_ids():
        merged.pop(model_id, None)
    return merged


def provider_of(model_id: str) -> str | None:
    """The backend an overlay entry declares, or None if it is not registered.
    """
    for entry in _entries():
        if entry["id"] == model_id:
            return entry.get("provider")
    return None


def api_model_for(model_id: str) -> str | None:
    """The name to send on the wire for a registered id, or None."""
    for entry in _entries():
        if entry["id"] == model_id:
            return (entry.get("api_model") or "").strip() or None
    return None


def max_tokens_for(model_id: str) -> int | None:
    """A registered per-model response budget, or None to use the default."""
    for entry in _entries():
        if entry["id"] == model_id:
            value = entry.get("max_tokens")
            if value in (None, ""):
                return None
            try:
                return max(1, int(value))
            except (TypeError, ValueError):
                # Validation refuses this on the way in; a hand-edited file
                # falls back to the default rather than failing the call.
                return None
    return None


def ml_families() -> dict[str, dict]:
    """Overlay `ml` entries in the shape detectors/ml_models.py `_FAMILIES` wants.
    """
    families: dict[str, dict] = {}
    for entry in _entries("ml"):
        key = entry["id"]
        if not key.startswith("ml_"):
            key = f"ml_{key}"
        families[key] = {
            "detector_key": key,
            "label": entry.get("name") or key,
            "directory": entry["directory"],
            "word2vec": entry["word2vec"],
            "dimensions": int(entry["dimensions"]),
            "citation": entry.get("citation", entry.get("note", "")),
            "user_registered": True,
        }
    return families


# --------------------------------------------------------------------------
# mutation

def validate(entry: dict) -> list[str]:
    """Check one proposed entry. Returns a list of problems, empty if valid."""
    problems: list[str] = []
    model_id = (entry.get("id") or "").strip()

    if not model_id:
        problems.append("id is required")
    elif any(c in model_id for c in ' \t"\'\\/'):
        # The id reaches a filename (detection_<key>.json) and a URL path, so
        # whitespace and separators are refused rather than sanitised.
        problems.append(
            "id must not contain spaces, quotes, slashes or backslashes"
        )

    # The wire name may carry a namespace (`meta/llama-4-scout-...`); the id may
    # not, because it reaches a filename and a URL path. Splitting the two keeps
    # the id filename-safe while the call still names the model the endpoint
    # expects. Spaces and quotes are refused: they break the JSON payload.
    api_model = (entry.get("api_model") or "").strip()
    if api_model and any(c in api_model for c in " \t\"'"):
        problems.append("api_model must not contain spaces or quotes")

    # A per-model response budget, because one constant cannot fit both kinds of
    # model -- see docs/operations.md. Blank means the stage default.
    budget = entry.get("max_tokens")
    if budget not in (None, ""):
        try:
            if int(budget) < 1:
                problems.append("max_tokens must be a positive whole number")
        except (TypeError, ValueError):
            problems.append("max_tokens must be a positive whole number")

    roles = entry.get("roles") or []
    if not roles:
        problems.append(f"at least one role is required: {', '.join(ROLES)}")
    for role in roles:
        if role not in ROLES:
            problems.append(
                f"unknown role {role!r}; choose from {', '.join(ROLES)}"
            )

    if "ml" in roles:
        for field in ML_REQUIRED_FIELDS:
            if not entry.get(field):
                problems.append(f"an ml model needs {field}")
        if entry.get("dimensions"):
            try:
                int(entry["dimensions"])
            except (TypeError, ValueError):
                problems.append("dimensions must be a whole number")
        # Checked but not required to exist: weights are often downloaded
        # after registering, and refusing here would force an awkward order.
        directory = entry.get("directory")
        if directory and not (PROJECT_ROOT / "models" / directory).exists():
            problems.append(
                f"note: models/{directory} does not exist yet, so this "
                "detector will report itself unavailable until it is there"
            )

    # Known non-ml roles only: an unrecognised role has already been reported,
    # and demanding a provider for it as well is noise.
    api_roles = [r for r in roles if r != "ml" and r in ROLES]
    if api_roles:
        provider = entry.get("provider")
        allowed = api_providers()
        if not provider:
            problems.append(
                f"a {'/'.join(api_roles)} model needs a provider: "
                f"{', '.join(allowed)}"
            )
        elif provider not in allowed:
            problems.append(
                f"unknown provider {provider!r}; choose from "
                f"{', '.join(allowed)}. To use another API, add its url and "
                "key under the Keys panel first."
            )

    return problems


def add(entry: dict, replace: bool = False) -> list[str]:
    """Add or update one overlay entry."""
    problems = [p for p in validate(entry) if not p.startswith("note:")]
    notes = [p for p in validate(entry) if p.startswith("note:")]
    if problems:
        return problems

    data = load()
    existing = [e for e in data["models"]
                if isinstance(e, dict) and e.get("id") == entry["id"]]
    if existing and not replace:
        message = (f"{entry['id']} is already registered; "
                   "pass --replace to overwrite it")
        return [message]

    data["models"] = [e for e in data["models"]
                      if not (isinstance(e, dict)
                              and e.get("id") == entry["id"])]
    data["models"].append(entry)
    # Registering a model re-enables it: hiding and then adding the same id is
    # otherwise a silent no-op.
    data["disabled"] = [i for i in data["disabled"] if i != entry["id"]]
    save(data)
    return notes


def remove(model_id: str) -> list[str]:
    """Remove an overlay entry, or hide a shipped model."""
    data = load()
    before = len(data["models"])
    data["models"] = [e for e in data["models"]
                      if not (isinstance(e, dict)
                              and e.get("id") == model_id)]
    if len(data["models"]) < before:
        save(data)
        return []

    shipped = any(model_id in builtin_models(role)
                  for role in ROLES if role != "ml")
    if not shipped:
        try:
            shipped = model_id in builtin_models("ml")
        except Exception:                                    # noqa: BLE001
            # ml_models needs tensorflow; if it cannot load, fall back to
            # hiding the id anyway rather than refusing the request.
            shipped = True
    if shipped:
        if model_id not in data["disabled"]:
            data["disabled"].append(model_id)
            save(data)
        return []

    return [f"{model_id} is not registered and is not a shipped model"]


def enable(model_id: str) -> list[str]:
    """Un-hide a model that `remove` disabled."""
    data = load()
    if model_id not in data["disabled"]:
        return [f"{model_id} is not disabled"]
    data["disabled"] = [i for i in data["disabled"] if i != model_id]
    save(data)
    return []


def summary() -> dict:
    """Everything the CLI and the web page need to render the registry."""
    overlay = load()
    per_role = {}
    for role in ROLES:
        try:
            shipped = builtin_models(role)
        except Exception as exc:                             # noqa: BLE001
            # Only reachable for "ml", whose import pulls tensorflow.
            shipped = {}
            per_role.setdefault("_errors", {})[role] = str(exc)
        added = {e["id"]: (e.get("name") or e["id"])
                 for e in _entries(role)}
        per_role[role] = {
            "shipped": shipped,
            "added": added,
            "available": models_for(role),
        }
    return {
        "file": str(REGISTRY_FILE),
        "exists": REGISTRY_FILE.exists(),
        "roles": per_role,
        "disabled": sorted(disabled_ids()),
        "entries": overlay["models"],
    }
