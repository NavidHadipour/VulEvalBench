"""One client for three different model backends.

Wraps the OpenAI-compatible endpoints, the Anthropic API and local Ollama
behind a single call, so the stages above do not branch on which service a
model lives at. Structured output is required rather than parsed out of prose.
Rationale for the response-budget handling is in docs/decisions.md.
"""

from __future__ import annotations

import importlib.util
import json
import re
import warnings
from dataclasses import dataclass, field

import requests

import config
import hardware
import token_budgets
from common import (
    custom_endpoints,
    endpoint_credentials,
    load_anthropic_key,
    load_judgment_credentials,
    load_openai_key,
    load_typesafe_key,
)

# Providers understood by `chat_json`, exposed so the web layer can validate a
# browser-supplied name. The shipped set only: an installation can add more
# through api-keys.txt, so "is this callable" must ask `all_providers()`.
PROVIDERS = ("ollama", "uni", "anthropic", "openai", "systemone")


def all_providers() -> tuple[str, ...]:
    """Every provider callable here: the shipped four plus added endpoints."""
    return PROVIDERS + tuple(sorted(custom_endpoints()))


def provider_for_model(model: str) -> str:
    """Work out which backend serves a given model id."""
    # An installation's own registry wins: an explicit declaration beats
    # inference from the shape of an id, and it is the only way to route a
    # self-hosted copy of a model whose name looks like someone else's.
    try:
        from model_registry import provider_of

        declared = provider_of(model)
        if declared:
            return declared
    except Exception:                                        # noqa: BLE001
        # A broken overlay must not break provider resolution for the
        # shipped models.
        pass

    if model in config.ANTHROPIC_MODELS:
        return "anthropic"
    if model in config.OPENAI_MODELS:
        return "openai"
    if model in config.SYSTEMONE_MODELS:
        return "systemone"
    if model in config.JUDGMENT_MODELS:
        return "uni"
    if ":" in model:
        return "ollama"
    # Unknown and unshaped: the remote judgment endpoint is the only backend
    # whose model list can grow without a code change, so it is the safer
    # default than guessing at a local tag that probably is not pulled.
    return "uni"


@dataclass
class ChatResult:
    """One model response, normalised across all three backends."""

    data: dict
    raw_text: str = ""
    input_tokens: int = 0
    output_tokens: int = 0
    model: str = ""
    # Per-call metadata a caller may want to log (finish reason, timings).
    meta: dict = field(default_factory=dict)


class ProviderError(RuntimeError):
    """A backend call failed or returned something unusable."""



_FENCE_RE = re.compile(r"```(?:json)?\s*(.*?)\s*```", re.DOTALL)


# --- JSON extraction ---
# Guided decoding usually returns exactly one JSON object, but a model may
# still fence it or prepend a sentence. These helpers recover the object
# rather than failing the sample over a stray backtick.
def extract_json(text: str) -> dict:
    """Parse the first JSON object in `text`."""
    stripped = text.strip()

    try:
        parsed = json.loads(stripped)
        if isinstance(parsed, dict):
            return parsed
    except json.JSONDecodeError:
        pass

    fenced = _FENCE_RE.search(stripped)
    if fenced:
        try:
            parsed = json.loads(fenced.group(1))
            if isinstance(parsed, dict):
                return parsed
        except json.JSONDecodeError:
            pass

    # Balanced-brace scan. A plain regex cannot match nested objects, so this
    # walks the string counting depth, ignoring braces inside string literals.
    start = stripped.find("{")
    if start != -1:
        depth = 0
        in_string = False
        escaped = False
        for index in range(start, len(stripped)):
            char = stripped[index]
            if in_string:
                if escaped:
                    escaped = False
                elif char == "\\":
                    escaped = True
                elif char == '"':
                    in_string = False
                continue
            if char == '"':
                in_string = True
            elif char == "{":
                depth += 1
            elif char == "}":
                depth -= 1
                if depth == 0:
                    try:
                        return json.loads(stripped[start:index + 1])
                    except json.JSONDecodeError:
                        break

    repaired = repair_truncated_json(stripped)
    if repaired is not None:
        repaired["__repaired__"] = True
        return repaired

    raise ProviderError(
        f"No parseable JSON object in model response: {stripped[:400]!r}"
    )


# A repaired object may be missing fields the schema marked required, because
# the truncation is what removed them -- usually a verdict's trailing
# `reasoning`, which is harmless, but on generation a response cut after
# `vulnerable_code` yields half a sample. Callers that need a particular field
# must check, and `__repaired__` is how they tell salvage from a full object.
def repair_truncated_json(text: str) -> dict | None:
    """Recover an object from a response that was cut off mid-write."""
    start = text.find("{")
    if start == -1:
        return None
    fragment = text[start:]

    # Cut only at structural punctuation, so the scan is linear in the number
    # of fields rather than in the number of characters.
    cuts = [i for i, char in enumerate(fragment) if char in ",}"]
    cuts.append(len(fragment))

    for cut in reversed(cuts):
        candidate = fragment[:cut].rstrip().rstrip(",")
        if not candidate:
            continue

        # Walk the candidate to learn what is still open. Braces inside string
        # literals must not count, so string state is tracked.
        object_depth = array_depth = 0
        in_string = escaped = False
        for char in candidate:
            if in_string:
                if escaped:
                    escaped = False
                elif char == "\\":
                    escaped = True
                elif char == '"':
                    in_string = False
                continue
            if char == '"':
                in_string = True
            elif char == "{":
                object_depth += 1
            elif char == "}":
                object_depth -= 1
            elif char == "[":
                array_depth += 1
            elif char == "]":
                array_depth -= 1

        # A cut landing inside a string literal cannot be closed safely --
        # appending a quote would invent content. Try an earlier cut instead.
        if in_string or object_depth < 0 or array_depth < 0:
            continue

        closed = candidate + ("]" * array_depth) + ("}" * object_depth)
        try:
            parsed = json.loads(closed)
        except json.JSONDecodeError:
            continue
        if isinstance(parsed, dict):
            return parsed

    return None


# --- Backend: Ollama (local) ---

def list_ollama_models() -> list[str]:
    """Return the model tags currently pulled into the local Ollama server."""
    try:
        response = requests.get(
            f"{config.OLLAMA_BASE_URL}/api/tags", timeout=5
        )
        response.raise_for_status()
        return sorted(m["name"] for m in response.json().get("models", []))
    except Exception:  # noqa: BLE001 - unreachable server is an expected state
        return []


def ollama_available() -> bool:
    """True if the local Ollama server answers. Used for UI status only."""
    try:
        return requests.get(
            f"{config.OLLAMA_BASE_URL}/api/tags", timeout=5
        ).ok
    except Exception:  # noqa: BLE001
        return False


def _chat_ollama(model: str, system: str, user: str, schema: dict,
                 max_tokens: int) -> ChatResult:
    """Call the local Ollama chat endpoint with grammar-guided JSON output."""
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "stream": False,
        "format": schema,
        "options": {
            "num_predict": max_tokens,
            # Some determinism helps reproducibility without collapsing the
            # variety of programs the generator invents.
            "temperature": 0.7,
            # A generation call must fit two whole programs plus the prompt;
            # the 2048-token default context would silently truncate them.
            "num_ctx": 8192,
            # Same whitespace-loop guard as the vLLM path; `format` here is
            # grammar-guided too, so the same stall is possible.
            "stop": token_budgets.stop_sequences(),
            # Thread count and GPU offload, and empty unless config overrides
            # them. Ollama's own detection measured correct on the hardware
            # this was built on -- 7.16 tok/s against 7.26 for the best
            # explicit thread count, while all 12 logical threads managed
            # 5.71. See src/hardware.py.
            **hardware.ollama_options(),
        },
    }

    try:
        response = requests.post(
            f"{config.OLLAMA_BASE_URL}/api/chat",
            json=payload,
            timeout=config.OLLAMA_TIMEOUT_SECONDS,
        )
    except requests.RequestException as exc:
        raise ProviderError(
            f"Could not reach Ollama at {config.OLLAMA_BASE_URL}: {exc}\n"
            "Is the Ollama server running? Try: ollama serve"
        ) from exc

    if not response.ok:
        raise ProviderError(
            f"Ollama returned HTTP {response.status_code}: {response.text[:300]}"
        )

    body = response.json()
    text = body.get("message", {}).get("content", "")

    return ChatResult(
        data=extract_json(text),
        raw_text=text,
        # Ollama reports counts under these names; absent on older versions.
        input_tokens=body.get("prompt_eval_count", 0),
        output_tokens=body.get("eval_count", 0),
        model=model,
        # `done_reason` is Ollama's spelling; it is also mirrored under the
        # name the other backends use, so a caller reasoning about why
        # generation ended does not need a per-provider branch.
        meta={
            "done_reason": body.get("done_reason", ""),
            "finish_reason": body.get("done_reason", ""),
        },
    )


# --- Backend: uni-hosted (OpenAI-compatible vLLM) ---

def _chat_uni(model: str, system: str, user: str, schema: dict,
              max_tokens: int) -> ChatResult:
    """Call the shipped judgment endpoint with json_schema decoding."""
    return _chat_openai_compatible(
        "judgment", model, system, user, schema, max_tokens
    )


def _chat_openai_compatible(endpoint: str, model: str, system: str, user: str,
                            schema: dict, max_tokens: int) -> ChatResult:
    """Call any OpenAI-compatible chat endpoint with json_schema decoding."""
    creds = endpoint_credentials(endpoint)

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "max_tokens": max_tokens,
        # Low but non-zero: verdicts should be stable across repeats, while
        # leaving the model enough freedom not to lock onto one phrasing.
        "temperature": 0.2,
        # Cuts a grammar-guided whitespace loop short. Guided decoding permits
        # unlimited whitespace between structural tokens, so a stalled model
        # can emit newlines until the budget is gone -- see token_budgets.
        "stop": token_budgets.stop_sequences(),
        "response_format": {
            "type": "json_schema",
            "json_schema": {
                "name": "structured_output",
                "schema": schema,
            },
        },
    }

    try:
        response = requests.post(
            f"{creds['base_url']}/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {creds['api_key']}",
                "Content-Type": "application/json",
            },
            json=payload,
            timeout=180,
        )
    except requests.RequestException as exc:
        raise ProviderError(
            f"Could not reach the {endpoint} API at {creds['base_url']}: "
            f"{exc}"
        ) from exc

    if not response.ok:
        raise ProviderError(
            f"{endpoint} API returned HTTP {response.status_code}: "
            f"{response.text[:300]}"
        )

    body = response.json()
    choice = body["choices"][0]
    text = choice["message"]["content"] or ""
    usage = body.get("usage", {})

    return ChatResult(
        data=extract_json(text),
        raw_text=text,
        input_tokens=usage.get("prompt_tokens", 0),
        output_tokens=usage.get("completion_tokens", 0),
        model=body.get("model", model),
        meta={"finish_reason": choice.get("finish_reason", "")},
    )




# --- Backend: OpenAI ---
# Not merely another OpenAI-compatible endpoint: against the live API, every
# GPT-5 and GPT-6 model refuses `max_tokens` (wanting `max_completion_tokens`,
# which vLLM also accepts, so there is no per-model branch) and refuses any
# non-default `temperature`. This backend therefore sends none, giving up the
# 0.2 the others use for verdict stability; a list of ids that still accept one
# would go wrong silently the next time a family ships.
#
# `strict: true` is sent here, unlike on the vLLM path: OpenAI then enforces
# the schema by construction, and every schema here was checked against it.
def _chat_openai(model: str, system: str, user: str, schema: dict,
                 max_tokens: int) -> ChatResult:
    """Call the OpenAI Chat Completions API, constrained to `schema`."""
    key = load_openai_key()
    if not key:
        raise ProviderError(
            "No OpenAI key found. Add it to api-keys.txt as:\n"
            'openai.key = "sk-..."'
        )

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        # See the note above for why this is not `max_tokens`, and why no
        # temperature is sent.
        "max_completion_tokens": max_tokens,
        "response_format": {
            "type": "json_schema",
            "json_schema": {
                "name": "structured_output",
                "schema": schema,
                "strict": True,
            },
        },
    }

    try:
        response = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json",
            },
            json=payload,
            timeout=300,
        )
    except requests.RequestException as exc:
        raise ProviderError(f"Could not reach the OpenAI API: {exc}") from exc

    if not response.ok:
        raise ProviderError(
            f"OpenAI API returned HTTP {response.status_code}: "
            f"{response.text[:300]}"
        )

    body = response.json()
    choice = body["choices"][0]
    text = choice["message"]["content"] or ""
    usage = body.get("usage", {})
    finish = choice.get("finish_reason", "")
    # Counted separately because it is charged separately, and because it
    # explains an otherwise baffling bill: a one-line verdict from a reasoning
    # model can cost several hundred tokens that never appear in the output.
    reasoning_tokens = (
        (usage.get("completion_tokens_details") or {}).get("reasoning_tokens", 0)
    )

    if not text.strip():
        # Told apart from a parse failure, because the remedy differs: a
        # truncated answer needs a larger budget or a model that thinks less,
        # not a better prompt.
        detail = (
            f"spent its whole {max_tokens}-token budget on reasoning "
            f"({reasoning_tokens} reasoning tokens) and returned no answer"
            if finish == "length"
            else f"returned an empty reply (finish_reason={finish!r})"
        )
        raise ProviderError(f"{model} {detail}")

    return ChatResult(
        data=extract_json(text),
        raw_text=text,
        input_tokens=usage.get("prompt_tokens", 0),
        output_tokens=usage.get("completion_tokens", 0),
        model=body.get("model", model),
        meta={"finish_reason": finish, "reasoning_tokens": reasoning_tokens},
    )


def embed_texts(texts: list[str], model: str | None = None) -> list[list[float]]:
    """Embed a batch of source files using the endpoint's embedding model."""
    creds = load_judgment_credentials()
    model = model or config.EMBEDDING_MODEL

    try:
        response = requests.post(
            f"{creds['base_url']}/v1/embeddings",
            headers={
                "Authorization": f"Bearer {creds['api_key']}",
                "Content-Type": "application/json",
            },
            json={"model": model, "input": texts},
            timeout=180,
        )
    except requests.RequestException as exc:
        raise ProviderError(f"Embedding request failed: {exc}") from exc

    if not response.ok:
        raise ProviderError(
            f"Embedding API returned HTTP {response.status_code}: "
            f"{response.text[:300]}"
        )

    body = response.json()
    # The response may come back out of order, so entries are sorted by their
    # `index` field rather than trusted to match the request order.
    entries = sorted(body["data"], key=lambda item: item.get("index", 0))
    return [entry["embedding"] for entry in entries]


# --- Backend: Anthropic ---

def _chat_anthropic(model: str, system: str, user: str, schema: dict,
                    max_tokens: int) -> ChatResult:
    """Call the Anthropic Messages API, asking for schema-shaped JSON."""
    key = load_anthropic_key()
    if not key:
        raise ProviderError(
            "No Anthropic key found. Add it to api-key-llm.txt as:\n"
            'anthropic api key:\n"sk-ant-..."'
        )

    try:
        import anthropic
    except ImportError as exc:
        raise ProviderError(
            "The 'anthropic' package is not installed: pip install anthropic"
        ) from exc

    client = anthropic.Anthropic(api_key=key)

    # The schema is appended to the system prompt rather than passed as a tool.
    # It keeps this backend's call shape identical to the other two, which is
    # the whole point of the wrapper.
    system_with_schema = (
        f"{system}\n\n"
        "Reply with a single JSON object and nothing else. It must conform to "
        f"this JSON schema:\n{json.dumps(schema, indent=2)}"
    )

    try:
        message = client.messages.create(
            model=model,
            max_tokens=max_tokens,
            system=system_with_schema,
            messages=[{"role": "user", "content": user}],
        )
    except Exception as exc:  # noqa: BLE001 - SDK raises many concrete types
        raise ProviderError(f"Anthropic API call failed: {exc}") from exc

    text = "".join(
        block.text for block in message.content if block.type == "text"
    )

    return ChatResult(
        data=extract_json(text),
        raw_text=text,
        input_tokens=message.usage.input_tokens,
        output_tokens=message.usage.output_tokens,
        model=model,
        meta={"stop_reason": message.stop_reason},
    )




# --- System One: typed decisions instead of chat ---
# Wire format, identical for both models -- TypeSafe document it and
# laya-serve implements the same shape:
#
#   POST /v1/systemone
#   {"model": ..., "state": <the text being judged>,
#    "questions": {"<id>": {"type": "choice"|"score"|"noul", ...}}}
#
#   -> {"model": ..., "usage": {"input_tokens": n, "output_tokens": n},
#       "answers": {"<id>": {"type": "choice", "choice": ...,
#                            "confidence": 0-1, "probabilities": {...}}}}
@dataclass
class TypedResult:
    """One System One response, normalised across the hosted and local models.
    """

    answers: dict
    input_tokens: int = 0
    output_tokens: int = 0
    model: str = ""


def systemone_available(model: str) -> tuple[bool, str]:
    """Report whether a System One model can be called, and why not if it cannot.
    """
    if model not in config.SYSTEMONE_MODELS:
        return False, f"{model} is not a System One model"

    if model in config.LAYA_CHECKPOINTS:
        if importlib.util.find_spec("laya") is None:
            return False, "the 'laya' package is not installed (pip install laya)"
        return True, ""

    if load_typesafe_key() is None:
        return False, "no TypeSafe key in api-key-typesafe.txt"
    return True, ""


def _decide_jev(model: str, state: str, questions: dict,
                timeout: int) -> TypedResult:
    """Call the hosted TypeSafe endpoint."""
    key = load_typesafe_key()
    if not key:
        raise ProviderError(
            "No TypeSafe key found. Add it to api-key-typesafe.txt as:\n"
            '"<your key>"\n'
            "Jev is in early access; a key comes from the waitlist at "
            "typesafe.ai."
        )

    try:
        response = requests.post(
            f"{config.TYPESAFE_BASE_URL}/v1/systemone",
            headers={
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json",
            },
            json={"model": model, "state": state, "questions": questions},
            timeout=timeout,
        )
    except requests.RequestException as exc:
        raise ProviderError(f"TypeSafe request failed: {exc}") from exc

    if response.status_code != 200:
        # The body carries the reason -- an unknown question type, a state over
        # the context limit, an expired key -- and is far more useful than the
        # status code alone.
        raise ProviderError(
            f"TypeSafe HTTP {response.status_code}: {response.text[:300]}"
        )

    try:
        payload = response.json()
    except ValueError as exc:
        raise ProviderError(
            f"TypeSafe returned non-JSON: {response.text[:200]}"
        ) from exc

    answers = payload.get("answers")
    if not isinstance(answers, dict) or not answers:
        raise ProviderError(f"TypeSafe returned no answers: {str(payload)[:200]}")

    usage = payload.get("usage") or {}
    return TypedResult(
        answers=answers,
        input_tokens=int(usage.get("input_tokens", 0) or 0),
        output_tokens=int(usage.get("output_tokens", 0) or 0),
        model=payload.get("model", model),
    )


_LAYA_CACHE: dict[str, object] = {}

# Warnings the checkpoint emitted while loading, per model id. Captured rather
# than left on stderr: these are statements about how far its confidence can
# be trusted, and a web run never shows stderr to anyone.
_LAYA_NOTES: dict[str, list[str]] = {}


def _laya_agent(model: str):
    """Load, and then reuse, the local Laya checkpoint for `model`."""
    if model in _LAYA_CACHE:
        return _LAYA_CACHE[model]

    try:
        import laya
    except ImportError as exc:
        raise ProviderError(
            "The 'laya' package is not installed: pip install laya"
        ) from exc

    checkpoint = config.LAYA_CHECKPOINTS[model]
    try:
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            agent = laya.load(checkpoint)
    except Exception as exc:  # noqa: BLE001 - torch/HF raise many types
        raise ProviderError(
            f"Could not load Laya checkpoint {checkpoint}: {exc}"
        ) from exc

    _LAYA_NOTES[model] = [str(item.message) for item in caught]
    _LAYA_CACHE[model] = agent
    return agent


def systemone_load_notes(model: str) -> list[str]:
    """Warnings the model's checkpoint emitted when it was loaded."""
    return list(_LAYA_NOTES.get(model, []))


def _decide_laya(model: str, state: str, questions: dict) -> TypedResult:
    """Run the local Laya checkpoint over one state."""
    agent = _laya_agent(model)

    try:
        result = agent.predict(state, questions)
    except Exception as exc:  # noqa: BLE001 - torch raises many types
        raise ProviderError(f"Laya inference failed: {exc}") from exc

    # The package returns either a plain dict or an object exposing one; both
    # are accepted so a minor release that changes the wrapper does not break
    # the judge.
    if hasattr(result, "model_dump"):
        payload = result.model_dump()
    elif isinstance(result, dict):
        payload = result
    else:
        payload = {"answers": getattr(result, "answers", None)}

    answers = payload.get("answers", payload)
    if not isinstance(answers, dict) or not answers:
        raise ProviderError(f"Laya returned no answers: {str(payload)[:200]}")

    return TypedResult(answers=answers, model=payload.get("model", model))


def decide_typed(model: str, state: str, questions: dict,
                 timeout: int = 90) -> TypedResult:
    """Ask a System One model a set of typed questions about one state."""
    if not questions:
        raise ProviderError("decide_typed needs at least one question")

    if model in config.LAYA_CHECKPOINTS:
        return _decide_laya(model, state, questions)
    if model in config.SYSTEMONE_MODELS:
        return _decide_jev(model, state, questions, timeout)
    raise ProviderError(f"Unknown System One model: {model}")


def answer_confidence(answer: dict) -> float:
    """How much probability the model put on the answer it gave, 0.0-1.0.

    Prefers the backend's calibrated field, then max(p) from the distribution,
    and only then `confidence`, which is an entropy measure rather than the
    mass on the answer. Returns 0.0 when the answer carries nothing usable.
    See docs/decisions.md for why the order matters.
    """
    value = answer.get("answer_confidence")
    if isinstance(value, (int, float)):
        return max(0.0, min(1.0, float(value)))

    probabilities = answer.get("probabilities")
    if isinstance(probabilities, dict) and probabilities:
        numeric = [v for v in probabilities.values()
                   if isinstance(v, (int, float))]
        if numeric:
            return max(0.0, min(1.0, float(max(numeric))))

    value = answer.get("confidence")
    if isinstance(value, (int, float)):
        return max(0.0, min(1.0, float(value)))
    return 0.0


# --- Public entry point ---

def chat_json(provider: str, model: str, system: str, user: str,
              schema: dict, max_tokens: int = 4000) -> ChatResult:
    """Send one prompt to one model and get a schema-conforming object back."""
    # A registered per-model budget overrides the stage default: one constant
    # cannot fit a model that answers in ~610 output tokens and one that spends
    # 6,200-8,000 reasoning first. See docs/operations.md.
    wire_name, budget = _registry_overrides(model)
    max_tokens = budget or max_tokens

    sent = token_budgets.budget_for(model, max_tokens)
    result = _dispatch(provider, wire_name, system, user, schema, sent)
    token_budgets.observe(model, max_tokens, sent, result)
    return result


def _registry_overrides(model: str) -> tuple[str, int | None]:
    """What the installation's registry says to send for this model."""
    try:
        import model_registry

        return (model_registry.api_model_for(model) or model,
                model_registry.max_tokens_for(model))
    except Exception:                                        # noqa: BLE001
        return model, None


# The uni-hosted backend was called "passau" until it was renamed. A
# models.local.json written before the rename still carries the old name, and
# that file belongs to the installation rather than to the project, so the old
# spelling is accepted rather than made into an error the user has to fix.
LEGACY_PROVIDER_NAMES = {"passau": "uni"}


def _dispatch(provider: str, model: str, system: str, user: str,
              schema: dict, max_tokens: int) -> ChatResult:
    """Route one call to its backend. Split out so `chat_json` can wrap it."""
    provider = LEGACY_PROVIDER_NAMES.get(provider, provider)
    if provider == "ollama":
        return _chat_ollama(model, system, user, schema, max_tokens)
    if provider == "uni":
        return _chat_uni(model, system, user, schema, max_tokens)
    if provider == "anthropic":
        return _chat_anthropic(model, system, user, schema, max_tokens)
    if provider == "openai":
        return _chat_openai(model, system, user, schema, max_tokens)
    if provider == "systemone":
        # In PROVIDERS, but not reachable from here: these models
        # generate no text, so there is no completion to constrain to a schema.
        # Callers use decide_typed() and ask typed questions instead.
        raise ProviderError(
            f"{model} is a System One model and cannot answer a chat prompt. "
            "Use decide_typed() with typed questions."
        )
    # Anything else must be an endpoint the installation added to api-keys.txt.
    # Checked last so a user-added entry can never shadow a shipped provider,
    # whatever it is called.
    if provider in custom_endpoints():
        return _chat_openai_compatible(
            provider, model, system, user, schema, max_tokens
        )
    raise ProviderError(
        f"Unknown provider {provider!r}; expected one of "
        f"{', '.join(all_providers())}. A provider added to api-keys.txt "
        "needs both a url and a key before it can be called."
    )
