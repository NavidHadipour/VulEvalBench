"""Web interface for VulEvalBench.

A thin Flask layer over the pipeline modules in src/, holding no benchmark
logic of its own: the browser and the command line run the same code. Stages
run on one background worker thread, and the app binds to 127.0.0.1 only.
"""

from __future__ import annotations

import sys
import threading
import traceback
from datetime import datetime, timezone
from pathlib import Path

from flask import Flask, abort, jsonify, render_template, request

# src/ is not a package and is not on the import path when this file runs
# directly; adding it here keeps packaging boilerplate out of src/.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import config                                              # noqa: E402
from balance import balance_run                            # noqa: E402
import common                                              # noqa: E402
import model_registry                                      # noqa: E402
import runstore                                            # noqa: E402
from common import credential_status, read_json            # noqa: E402
from detect import DEFAULT_TOOLS, available_tools, run_detection          # noqa: E402
from detectors import (DETECTOR_REGISTRY, TOOLSET_NAMES,  # noqa: E402
                       detectors_by_toolset)
from evaluate import build_report, evaluate_run            # noqa: E402
from generate import generate_dataset                      # noqa: E402
from ingest import ingest
from perturb import (DEFAULT_PERTURBATIONS, PERTURBATIONS,
                     PERTURBATION_LABELS, perturb_run)                                  # noqa: E402
from judge import run_judgement                            # noqa: E402
from providers import (  # noqa: E402
    list_ollama_models,
    ollama_available,
    systemone_available,
)

app = Flask(__name__)

# Guard rail rather than a technical limit; the command line has no cap. A
# request above it is refused rather than clamped.
MIN_PAIRS = 1
MAX_PAIRS = 1000

# Cap on files taken from an ingested repository, for the same reason: each
# file costs one embedding call and one LLM call per LLM detector.
MAX_INGEST_FILES = 100

# Three is where the consensus rule stops changing meaning: one judge is no
# agreement check, two make "all" and "majority" identical, and a fourth only
# reintroduces ties. Enforced here too; the browser's copy is a convenience.
MAX_JUDGES = 3



# --- Job state ---
# `state` drives the UI: idle, generating, judging, selecting (stage 2b,
# PAUSED), balancing (2c), detecting, evaluating, done, error.
JOB: dict = {
    "state": "idle",
    "log": [],
    "error": None,
    "run_id": None,
    "started_at": None,
    "finished_at": None,
    # Which halves of the stage-2b panel this run asked for. Read by
    # /api/status so a reloaded page shows the same panel it was showing.
    "reviewing": False,
    "balancing": False,
    # How far the stage in flight has got through its samples, or None when
    # nothing countable is running. See `set_progress`.
    "progress": None,
}

# Manual sample selection. The worker stops after judging and waits on
# SELECTION_READY; POST /api/selection fills SELECTION and sets the event. The
# balancing choice travels on the same POST, because its cost is not knowable
# before the review. The timeout keeps a closed tab from pinning the worker.
SELECTION_TIMEOUT_SECONDS = 30 * 60

SELECTION_READY = threading.Event()
SELECTION: dict = {
    "kept": None, "cancelled": False,
    "balance_labels": False, "balance_classes": False,
}

# Stopping is cooperative: the worker holds open files and half-written
# manifests, so each stage consults this flag and stops at its next consistent
# point. See docs/operations.md.
STOP_REQUESTED = threading.Event()

# Guards every read and write of JOB: a partially-updated dict served to the
# browser would show a finished job with a half-written log.
JOB_LOCK = threading.Lock()


def log_line(message: str) -> None:
    """Append one line to the job log, from either thread."""
    with JOB_LOCK:
        JOB["log"].append(message)


def _progress_for_client(info: dict | None) -> dict | None:
    """The stored progress figure, timed from now and stripped for the wire."""
    snapshot = common.progress_snapshot(info)
    if snapshot is not None:
        snapshot.pop("monotonic_start", None)
    return snapshot


def set_progress(info: dict | None) -> None:
    """Record how far the stage in flight has got, or None to clear it."""
    with JOB_LOCK:
        JOB["progress"] = info


def set_state(state: str, error: str | None = None, run_id: str | None = None) -> None:
    """Move the job to a new state, stamping the finish time when terminal."""
    with JOB_LOCK:
        JOB["state"] = state
        JOB["error"] = error
        # Whatever was being counted belonged to the stage just left.
        JOB["progress"] = None
        if run_id:
            JOB["run_id"] = run_id
        if state in ("done", "error", "stopped"):
            JOB["finished_at"] = datetime.now(timezone.utc).isoformat()


def job_is_running() -> bool:
    """True while a pipeline job occupies the worker thread."""
    return JOB["state"] in (
        "starting", "generating", "selecting", "balancing", "judging",
        "detecting", "evaluating", "ingesting", "perturbing",
    )


def stop_requested() -> bool:
    """Whether the user has asked for the running job to stop."""
    return STOP_REQUESTED.is_set()


# --- Worker ---

def await_selection(run_id: str, reviewing: bool = True,
                    balancing: bool = False) -> dict | None:
    """Pause the pipeline while the user keeps or drops each sample."""
    run = runstore.load_run(run_id)
    manifest = run.read_generation_manifest()
    # From the judgement file, not read_verified_manifest(): that would return
    # an earlier review's selection and report it as the judges' decision.
    admitted = (len(read_json(run.verified_manifest_file))
                if run.verified_manifest_file.exists() else None)

    SELECTION.update({
        "kept": None, "cancelled": False,
        "balance_labels": False, "balance_classes": False,
    })
    SELECTION_READY.clear()
    set_state("selecting", run_id=run_id)
    log_line("")
    # Named for what was actually asked for, so the log of a balance-only run
    # does not claim a review that never happened.
    heading = ("review samples" if reviewing and not balancing
               else "balance the dataset" if balancing and not reviewing
               else "review samples and balance")
    log_line(f"=== Stage 2b: {heading} ===")
    if admitted is None:
        log_line(f"{len(manifest)} samples, not judged. "
                 "Waiting for your selection.")
    else:
        log_line(f"{len(manifest)} samples, {admitted} admitted by the judges. "
                 "Waiting for your selection.")

    if not SELECTION_READY.wait(timeout=SELECTION_TIMEOUT_SECONDS):
        # Not an error in the run -- the samples are on disk and the run can be
        # re-analysed later -- so it ends quietly rather than as a failure.
        log_line(
            f"No selection after {SELECTION_TIMEOUT_SECONDS // 60} minutes. "
            "Stopping; the generated samples are kept and this run can be "
            "re-analysed from the 'existing run' source."
        )
        return None

    if SELECTION["cancelled"]:
        return None

    kept = run.write_selected_manifest(SELECTION["kept"] or [])
    dropped = [e["id"] for e in manifest if e["id"] not in {k["id"] for k in kept}]
    run.update_metadata(manual_selection={
        "kept": [e["id"] for e in kept],
        "dropped": dropped,
        "reviewed_at": datetime.now(timezone.utc).isoformat(),
    })

    log_line(f"Kept {len(kept)} of {len(manifest)} samples.")
    if dropped:
        log_line(f"Dropped by hand: {', '.join(dropped)}")

    # Restoring a judge-rejected sample is legitimate -- overriding a judge is
    # the point of the review -- but it admits a label no judge agreed with, so
    # it is recorded.
    if run.verified_manifest_file.exists():
        admitted_ids = {e["id"] for e in read_json(run.verified_manifest_file)}
        restored = [e["id"] for e in kept if e["id"] not in admitted_ids]
        if restored:
            log_line(
                f"Restored against the judges' decision: {', '.join(restored)}"
            )
    return {
        "kept": kept,
        "balance_labels": bool(SELECTION["balance_labels"]),
        "balance_classes": bool(SELECTION["balance_classes"]),
    }


def run_pipeline(options: dict) -> None:
    """Execute the selected pipeline stages. Runs on a background thread."""
    # Cleared here, not in the endpoint: a stop asked for while the previous
    # job was finishing must not cancel this one before it starts.
    STOP_REQUESTED.clear()

    try:
        run_id = options.get("run_id")

        # --- stage 0/1: obtain a dataset ---------------------------------
        if options["source"] == "generated":
            set_state("generating")
            log_line("=== Stage 1: generating benchmark ===")
            summary = generate_dataset(
                # The form's count is a count of REQUESTS: pairs when twinned,
                # programs when not, so it is doubled only in the first case.
                n_samples=(options["pairs"] * 2 if options["twins"]
                           else options["pairs"]),
                seed=options["seed"],
                generator_model=options["generator_model"],
                cwe_selection=options["cwe_selection"],
                cwe_subset=options["cwe_subset"],
                twins=options["twins"],
                label=options["label"],
                on_progress=log_line,
                on_count=set_progress,
                should_stop=stop_requested,
            )
            run_id = summary["run_id"]

        elif options["source"] in ("github", "local"):
            set_state("ingesting")
            log_line("=== Stage 1: ingesting external code ===")
            summary = ingest(
                options["ingest_source"],
                max_files=options["max_files"],
                label=options["label"],
                on_progress=log_line,
            )
            run_id = summary["run_id"]

        # `existing` reuses a previous run's samples: how a run is re-analysed
        # with a different tool selection without paying to regenerate it.
        elif not run_id:
            raise ValueError("No run selected to analyse.")

        # Optional robustness step. The perturbed samples become a NEW run
        # linked back to the original, so clean results are never overwritten
        # and the two compare like any other pair of runs.
        if options.get("perturb") and options["source"] in ("existing",
                                                            "generated"):
            set_state("perturbing", run_id=run_id)
            log_line("=== Stage 1b: perturbing samples ===")
            summary = perturb_run(
                run_id,
                kinds=options.get("perturb_kinds") or None,
                seed=options["seed"],
                label=options["label"],
                on_progress=log_line,
            )
            # Everything downstream -- judging, detection, evaluation -- now
            # operates on the perturbed copy.
            run_id = summary["run_id"]

        # Recorded so the browser can fetch the report when the job finishes;
        # the state itself is set by whichever stage runs next.
        with JOB_LOCK:
            JOB["run_id"] = run_id
        log_line(f"Run id: {run_id}")

        # A stop during stage 1 ends the pipeline: the samples are on disk and
        # can be judged later, and judging costs calls just declined.
        if stop_requested():
            log_line("")
            log_line(
                "Stopped after stage 1. The samples are kept; judge or "
                "analyse them later with the 'existing run' source."
            )
            set_state("stopped", run_id=run_id)
            return

        # --- stage 2: judging ---------------------------------------------
        if options["do_judge"] and options["judge_models"]:
            set_state("judging", run_id=run_id)
            run_judgement(
                run_id,
                judge_models=options["judge_models"],
                on_progress=log_line,
                on_count=set_progress,
                should_stop=stop_requested,
            )

        # --- stage 2b: manual selection ------------------------------------
        # After judging, so the reviewer sees each sample with the verdicts it
        # collected, and their decision is the last word in either direction.
        # Runs for every source; a skipped judging stage only means there are
        # no verdicts to show. Both balancing steps default to off for a run
        # that is not reviewed, because it was never asked the question.
        balance_labels = balance_classes = False

        if stop_requested():
            log_line("")
            log_line("Stopped after judging. The run is kept as it stands.")
            set_state("stopped", run_id=run_id)
            return

        # One pause serves both halves of the panel, so asking for the review and
        # for balancing together stops the run once rather than twice.
        if options.get("manual_selection") or options.get("balance_review"):
            review = await_selection(
                run_id,
                reviewing=bool(options.get("manual_selection")),
                balancing=bool(options.get("balance_review")),
            )
            if review is None:
                # Cancel, Stop and the review timing out all land here, and are
                # reported apart because they mean different things in the log.
                if stop_requested():
                    log_line("Stopped during sample review.")
                    set_state("stopped", run_id=run_id)
                else:
                    log_line("Run cancelled during sample review.")
                    set_state("idle", run_id=run_id)
                return
            balance_labels = review["balance_labels"]
            balance_classes = review["balance_classes"]

        # --- stage 2c: balancing -------------------------------------------
        # On the set the review produced: the reviewer decides what is
        # admissible and balancing what is comparable. Called even when neither
        # step is selected, because its report is the only place the live log
        # states the dataset's composition. See docs/decisions.md.
        set_state("balancing", run_id=run_id)
        balance_run(
            run_id,
            by_label=balance_labels,
            by_class=balance_classes,
            on_progress=log_line,
        )

        # --- stage 3: detection -------------------------------------------
        if options["tools"]:
            set_state("detecting", run_id=run_id)
            run_detection(
                run_id,
                tools=options["tools"],
                llm_provider=options["llm_provider"],
                llm_models=options["llm_models"],
                on_progress=log_line,
                on_count=set_progress,
                should_stop=stop_requested,
            )

            # --- stage 4: evaluation --------------------------------------
            # Runs even after a stop, on whichever detectors finished: a
            # detector that completed has a result worth reading, and
            # evaluation is local and free.
            set_state("evaluating", run_id=run_id)
            evaluate_run(run_id, on_progress=log_line)

        log_line("")
        if stop_requested():
            log_line("=== Stopped. Results for the stages that ran. ===")
            set_state("stopped", run_id=run_id)
        else:
            log_line("=== Done. Results ready. ===")
            set_state("done", run_id=run_id)

    # SystemExit is caught alongside Exception because the pipeline modules
    # raise it for configuration errors and it does not inherit from Exception.
    # Without it the worker dies silently and the UI polls forever.
    except (Exception, SystemExit) as exc:  # noqa: BLE001
        # A stage can raise when a stop lands early -- before the first usable
        # sample, say. That is the stop being carried out, not a failure.
        if stop_requested():
            log_line("")
            log_line(f"Stopped: {exc}")
            set_state("stopped", run_id=options.get("run_id"))
            return
        log_line("")
        log_line(f"ERROR: {exc}")
        # Full traceback to the server console; only the message to the browser.
        traceback.print_exc()
        set_state("error", str(exc))


# --- Shared template context ---

def sidebar_context() -> dict:
    """Everything the sidebar needs, on every page."""
    tools_status = available_tools()
    return {
        "toolsets": detectors_by_toolset(),
        "toolset_names": TOOLSET_NAMES,
        "tool_status": tools_status,
        "credentials": credential_status(),
        "ollama_up": ollama_available(),
        "run_count": len(runstore.list_runs()),
    }


# --- Pages ---

@app.route("/")
def page_index():
    """The run page: configuration in the sidebar, progress in the main area."""
    ollama_models = list_ollama_models()

    # Built from the overlay rather than config, since the overlay can hide
    # shipped models and add new ones: `hidden` is subtracted from each shipped
    # group and `registered` becomes its own optgroup.
    hidden = model_registry.disabled_ids()
    shipped_ids = (set(config.JUDGMENT_MODELS) | set(config.ANTHROPIC_MODELS)
                   | set(config.OPENAI_MODELS) | set(config.SYSTEMONE_MODELS))
    registered_models = {
        model: name
        for model, name in model_registry.models_for("llm_detector").items()
        if model not in shipped_ids
    }
    registered_judges = {
        model: name
        for model, name in model_registry.models_for("judge").items()
        if model not in shipped_ids
    }
    # A generator must actually be pulled, so added Ollama tags appear only if
    # the server reports them.
    generator_choices = [m for m in ollama_models if m not in hidden]

    return render_template(
        "index.html",
        active_page="run",
        registered_models=registered_models,
        registered_judges=registered_judges,
        # Generator options come from what Ollama actually has pulled, so the
        # dropdown can never offer a model that will fail at run time.
        ollama_models=generator_choices,
        default_generator=(
            config.GENERATOR_MODEL
            if config.GENERATOR_MODEL in generator_choices
            else (generator_choices[0] if generator_choices else "")
        ),
        judgment_models={k: v for k, v in config.JUDGMENT_MODELS.items()
                         if k not in hidden},
        anthropic_models={k: v for k, v in config.ANTHROPIC_MODELS.items()
                          if k not in hidden},
        openai_models={k: v for k, v in config.OPENAI_MODELS.items()
                       if k not in hidden},
        # The typed, non-generative judges, each carrying the reason it cannot
        # be used if it cannot: better disabled and explained than accepted and
        # failing on the first sample of a run already paid for.
        systemone_models={k: v for k, v in config.SYSTEMONE_MODELS.items()
                          if k not in hidden},
        systemone_status={
            model: systemone_available(model)[1]
            for model in config.SYSTEMONE_MODELS
        },
        # The semantics-preserving transformations, sourced from perturb.py so
        # the form cannot offer one the backend does not implement.
        perturbations=PERTURBATION_LABELS,
        default_perturbations=DEFAULT_PERTURBATIONS,
        # The judges ticked on page load, empties dropped. A list rather than
        # named slots, so which config entries are set cannot change its shape.
        judge_defaults=[
            m for m in (config.DEFAULT_JUDGE_A, config.DEFAULT_JUDGE_B,
                        config.DEFAULT_JUDGE_C)
            if m and m not in hidden
        ][:MAX_JUDGES],
        # Why an Anthropic entry is unselectable, in the same shape as
        # systemone_status so one macro renders both families.
        anthropic_blocked={
            model: "no Anthropic key" for model in config.ANTHROPIC_MODELS
        },
        openai_blocked={
            model: "no OpenAI key" for model in config.OPENAI_MODELS
        },
        judge_consensus=config.JUDGE_CONSENSUS,
        # Both detector slots, empties dropped. The toolset takes any number of
        # models including none, so the template must not assume a selection.
        default_llm_detectors=[
            m for m in (config.DEFAULT_LLM_DETECTOR,
                        config.DEFAULT_LLM_DETECTOR_B) if m
        ],
        # The catalogue is offered as OWASP Top 10:2025 categories rather than
        # as individual CWEs, so each button carries the CWE ids it stands for
        # and the payload still arrives as a flat list.
        owasp=config.owasp_groups(),
        min_pairs=MIN_PAIRS,
        max_pairs=MAX_PAIRS,
        max_judges=MAX_JUDGES,
        # One request, one sample: the field counts samples directly.
        default_pairs=config.N_SAMPLES,
        max_ingest_files=MAX_INGEST_FILES,
        # From detect.DEFAULT_TOOLS rather than repeated here, so the boxes
        # ticked in the browser cannot drift from what the CLI runs.
        default_tools=DEFAULT_TOOLS,
        **sidebar_context(),
    )


@app.route("/runs")
def page_runs():
    """Every previous run, newest first."""
    return render_template(
        "runs.html",
        active_page="runs",
        runs=[run.summary() for run in runstore.list_runs()],
        **sidebar_context(),
    )


@app.route("/runs/<run_id>")
def page_run_detail(run_id: str):
    """One run in full: its samples, both judges' verdicts, and its results."""
    if not runstore.is_valid_run_id(run_id):
        abort(404)
    try:
        run = runstore.load_run(run_id)
    except (FileNotFoundError, ValueError):
        abort(404)

    return render_template(
        "run_detail.html",
        active_page="runs",
        run_id=run_id,
        summary=run.summary(),
        metadata=run.metadata(),
        **sidebar_context(),
    )


ROLE_HELP = {
    "generator": "writes the benchmark pairs; needs long schema-valid JSON, "
                 "normally a local Ollama tag",
    "judge": "votes on whether a sample really carries its stated label",
    "llm_detector": "is scored as a tool under test",
    "ml": "a pretrained word2vec + recurrent family loaded from models/",
}


@app.route("/models", methods=["GET", "POST"])
def page_models():
    """Add, delete or hide models, per installation."""
    messages: list[str] = []
    errors = False

    if request.method == "POST":
        form = request.form
        action = form.get("action", "")

        if action == "add":
            roles = form.getlist("roles")
            entry = {
                "id": (form.get("id") or "").strip(),
                "name": (form.get("name") or "").strip(),
                "roles": roles,
                "note": (form.get("note") or "").strip(),
            }
            # Only the fields the chosen roles need are stored, so an ml
            # directory typed into an api-only entry is not kept.
            if any(role != "ml" for role in roles):
                entry["provider"] = (form.get("provider") or "").strip()
                # Stored only when given, so an untouched field does not look
                # like a setting. api_model is how a namespaced endpoint id is
                # reached: the id itself may not carry a slash.
                entry["api_model"] = (form.get("api_model") or "").strip()
                entry["max_tokens"] = (form.get("max_tokens") or "").strip()
            if "ml" in roles:
                entry["directory"] = (form.get("directory") or "").strip()
                entry["word2vec"] = (form.get("word2vec") or "").strip()
                entry["dimensions"] = (form.get("dimensions") or "").strip()

            problems = model_registry.add(
                entry, replace=bool(form.get("replace"))
            )
            blocking = [p for p in problems if not p.startswith("note:")]
            if blocking:
                errors = True
                messages = blocking
            else:
                messages = [
                    f"Registered {entry['id']} for {', '.join(roles)}."
                ] + problems

        elif action == "remove":
            model_id = (form.get("id") or "").strip()
            problems = model_registry.remove(model_id)
            errors = bool(problems)
            messages = problems or [f"{model_id} removed or hidden."]

        elif action == "enable":
            model_id = (form.get("id") or "").strip()
            problems = model_registry.enable(model_id)
            errors = bool(problems)
            messages = problems or [f"{model_id} is visible again."]

        # --- credentials ---------------------------------------------------
        # The value arrives in a POST body and is written straight to
        # api-keys.txt. It is never echoed back: the response re-renders from
        # the store, which only ever yields masked values.
        elif action == "set_key":
            name = (form.get("key_name") or "").strip()
            field = (form.get("key_field") or "").strip()
            problems = common.set_key(name, field, form.get("key_value") or "")
            errors = bool(problems)
            messages = problems or [
                f"Saved {name.lower()}.{field.lower()} to api-keys.txt."
            ]

        elif action == "delete_key":
            name = (form.get("key_name") or "").strip()
            field = (form.get("key_field") or "").strip() or None
            problems = common.delete_key(name, field)
            blocking = [p for p in problems if not p.startswith("note:")]
            errors = bool(blocking)
            if blocking:
                messages = blocking
            else:
                target = f"{name}.{field}" if field else name
                messages = [f"Removed {target}."] + problems

        elif action == "import_keys":
            messages = common.import_legacy_keys()

        else:
            errors = True
            messages = [f"Unknown action {action!r}."]

    return render_template(
        "models.html",
        active_page="models",
        registry=model_registry.summary(),
        roles=model_registry.ROLES,
        api_providers=model_registry.api_providers(),
        role_help=ROLE_HELP,
        messages=messages,
        errors=errors,
        # Masked values only -- keys_summary() never returns a secret, so the
        # rendered page cannot leak one into a browser cache or a screenshot.
        key_rows=common.keys_summary(),
        key_fields=common.KEY_FIELDS,
        reserved_entries=common.RESERVED_ENTRIES,
        keys_file=common.KEYS_FILE.name,
        keys_file_exists=common.KEYS_FILE.exists(),
        has_legacy_keys=any(r["source"] == "legacy file"
                            for r in common.keys_summary()),
        custom_endpoints=sorted(common.custom_endpoints()),
        **sidebar_context(),
    )


@app.route("/tools")
def page_tools():
    """The detector catalogue: what each tool is and whether it can run here."""
    return render_template(
        "tools.html",
        active_page="tools",
        registry=DETECTOR_REGISTRY,
        **sidebar_context(),
    )


@app.route("/compare")
def page_compare():
    """Cross-run comparison of tool performance."""
    return render_template(
        "compare.html",
        active_page="compare",
        **sidebar_context(),
    )


# --- API -- running the pipeline ---

def _clean_string_list(value, allowed: dict | list) -> list[str]:
    """Filter a browser-supplied list down to values on an allow-list."""
    if not isinstance(value, list):
        return []
    seen: set[str] = set()
    return [
        item for item in value
        if isinstance(item, str) and item in allowed
        and not (item in seen or seen.add(item))
    ]


@app.route("/api/run", methods=["POST"])
def api_run():
    """Start a pipeline job. Returns immediately; poll /api/status."""
    with JOB_LOCK:
        if job_is_running():
            return jsonify({"error": "A run is already in progress."}), 409

    payload = request.get_json(silent=True) or {}

    # --- validate every field ----------------------------------------------
    source = payload.get("source", "generated")
    if source not in ("generated", "github", "local", "existing"):
        source = "generated"

    try:
        pairs = int(payload.get("pairs", config.N_SAMPLES // 2))
    except (TypeError, ValueError):
        pairs = config.N_SAMPLES // 2
    if source == "generated" and not MIN_PAIRS <= pairs <= MAX_PAIRS:
        return jsonify({"error": (
            f"Run size must be between {MIN_PAIRS} and {MAX_PAIRS}; "
            f"you asked for {pairs}. The command line has no cap: "
            f"python src/generate.py {pairs}"
        )}), 400

    try:
        max_files = int(payload.get("max_files", 40))
    except (TypeError, ValueError):
        max_files = 40
    max_files = max(1, min(MAX_INGEST_FILES, max_files))

    # The page offers no seed control, so a browser-started run always draws
    # fresh categories. `config.SEED` still applies to a CLI run, and a seed
    # sent by any other client is honoured.
    raw_seed = payload.get("seed")
    try:
        seed = int(raw_seed) if raw_seed not in (None, "") else None
    except (TypeError, ValueError):
        seed = None

    ollama_models = list_ollama_models()
    generator_model = payload.get("generator_model")
    if generator_model not in ollama_models:
        generator_model = (
            config.GENERATOR_MODEL if config.GENERATOR_MODEL in ollama_models
            else (ollama_models[0] if ollama_models else config.GENERATOR_MODEL)
        )

    # The backend is derived per model by providers.provider_for_model(), so
    # the request carries model names only, and both lists come from the overlay
    # so the menus and this validation cannot disagree about a hidden model.
    # The typed models serve both stages through their own paths, routed by id.
    judge_selectable = model_registry.models_for("judge")

    # At most three: a fourth cannot widen the admitted set under "all" and
    # makes ties possible under "majority". Refused rather than truncated.
    judge_models = _clean_string_list(
        payload.get("judge_models"), judge_selectable
    )
    if len(judge_models) > MAX_JUDGES:
        return jsonify({"error": (
            f"Pick at most {MAX_JUDGES} judges; you picked "
            f"{len(judge_models)}. A fourth judge cannot widen the admitted "
            f"set under the '{config.JUDGE_CONSENSUS}' rule, and makes a tie "
            "possible under 'majority'."
        )}), 400

    # Local tags are additionally allowed for the detector toolset, so a locally
    # served model can be compared against the remote ones.
    allowed_llm = {
        **model_registry.models_for("llm_detector"),
        **{m: m for m in ollama_models},
    }
    # An empty selection means "no LLM toolset" and is honoured: the caller tells
    # it from "unset" by whether `llm_detector` is in the tool list.
    llm_models = _clean_string_list(payload.get("llm_models"), allowed_llm)

    # None means "resolve from each model id". "systemone" is not accepted as a
    # forced provider: it is two backends, and only the id says which.
    llm_provider = payload.get("llm_provider")
    if llm_provider not in ("passau", "anthropic", "ollama"):
        llm_provider = None

    tools = _clean_string_list(payload.get("tools"), DETECTOR_REGISTRY)

    # Pausing for a review only makes sense with a browser waiting, which is
    # always true here; the CLI stages run straight through.
    manual_selection = bool(payload.get("manual_selection"))

    # Asked for here but chosen later: ticking it stops the pipeline after
    # judging and offers the balancing steps against what actually survived,
    # which is a decision rather than a guess.
    balance_review = bool(payload.get("balance_review"))

    # Offered for a fresh generation as well as a re-analysis: both have
    # samples on disk by the time stage 1b runs. Ingested code carries no
    # label for a rewrite to preserve, so it is excluded.
    perturb = (bool(payload.get("perturb"))
               and source in ("existing", "generated"))
    perturb_kinds = _clean_string_list(
        payload.get("perturb_kinds"), PERTURBATIONS
    ) or list(DEFAULT_PERTURBATIONS)

    cwe_subset = _clean_string_list(
        payload.get("cwe_subset"), config.CWE_CATEGORIES
    )

    # One mode. Kept in the options dict so a run's config_snapshot records
    # the field, and so snapshots stay comparable across runs.
    cwe_selection = "random"

    run_id = payload.get("run_id")
    if run_id is not None and not runstore.is_valid_run_id(str(run_id)):
        run_id = None

    ingest_source = str(payload.get("ingest_source", "")).strip()
    if source in ("github", "local") and not ingest_source:
        return jsonify({"error": "No source path or URL was given."}), 400

    # Pinned here rather than read from the request: the browser always asks
    # for independent samples, and the paired path is reached only from the
    # command line (`python src/generate.py --twins`).
    twins = False

    # --- the generator may not grade its own work --------------------------
    # The only role conflict that is refused. A judge may also be a detector:
    # that overlap is logged and recorded rather than blocked, because how a
    # model scores against labels it voted on is a question about that model.
    # The generator is different in kind -- it wrote the program knowing where
    # it put the flaw, so asking it to confirm the label measures recall of its
    # own intent. Checked here, before a single call is paid for.
    if source == "generated" and generator_model:
        clash = []
        if generator_model in judge_models:
            clash.append("a judge")
        if generator_model in llm_models:
            clash.append("an LLM detector")
        if clash:
            return jsonify({"error": (
                f"{generator_model} is the generator, so it cannot also be "
                f"{' and '.join(clash)} on this run. It wrote these "
                "programs and knows where it put each flaw, so it would be "
                "recalling its own intent rather than analysing the code. "
                "Pick a different model for that role."
            )}), 400

    options = {
        "source": source,
        "run_id": run_id,
        "pairs": pairs,
        "twins": twins,
        "seed": seed,
        "generator_model": generator_model,
        "cwe_selection": cwe_selection,
        "cwe_subset": cwe_subset or None,
        "label": str(payload.get("label", ""))[:200],
        "do_judge": bool(payload.get("do_judge", True)),
        "manual_selection": manual_selection,
        "balance_review": balance_review,
        "judge_models": judge_models,
        "tools": tools,
        "llm_provider": llm_provider,
        "llm_models": llm_models,
        "ingest_source": ingest_source,
        "max_files": max_files,
        "perturb": perturb,
        "perturb_kinds": perturb_kinds,
    }

    # Re-checked under the lock and claimed in the same breath: the check at
    # the top of the function is only a cheap early refusal.
    with JOB_LOCK:
        if job_is_running():
            return jsonify({"error": "A run is already in progress."}), 409

        JOB.update({
            "state": "starting",
            "log": [],
            "error": None,
            "run_id": None,
            "started_at": datetime.now(timezone.utc).isoformat(),
            "finished_at": None,
            "reviewing": manual_selection,
            "balancing": balance_review,
            "progress": None,
        })

    # daemon=True so the thread cannot keep the process alive on shutdown --
    # important in a container, where a lingering thread delays SIGTERM.
    threading.Thread(
        target=run_pipeline, args=(options,), daemon=True
    ).start()

    return jsonify({"started": True, **options})


@app.route("/api/selection", methods=["POST"])
def api_selection():
    """Hand the worker the samples to keep, releasing the paused pipeline."""
    with JOB_LOCK:
        if JOB["state"] != "selecting":
            return jsonify({"error": "No run is waiting for a selection."}), 409
        run_id = JOB["run_id"]

    payload = request.get_json(silent=True) or {}

    if payload.get("cancel"):
        SELECTION.update({"kept": [], "cancelled": True})
        SELECTION_READY.set()
        return jsonify({"cancelled": True})

    run = _load_run_or_404(run_id)
    known = {entry["id"] for entry in run.read_generation_manifest()}

    # Intersected with the manifest rather than trusted: the ids come from a
    # page that may have been open since before this run started.
    keep = [sid for sid in (payload.get("keep") or []) if sid in known]
    if not keep:
        return jsonify({
            "error": "Keep at least one sample, or cancel the run."
        }), 400

    # Stage 2c's two steps, chosen here because this is the first point at
    # which their cost is knowable: they act on the set being submitted.
    SELECTION.update({
        "kept": keep, "cancelled": False,
        "balance_labels": bool(payload.get("balance_labels")),
        "balance_classes": bool(payload.get("balance_classes")),
    })
    SELECTION_READY.set()
    return jsonify({"kept": len(keep), "dropped": len(known) - len(keep)})


@app.route("/api/stop", methods=["POST"])
def api_stop():
    """Ask the running job to stop at its next safe point."""
    with JOB_LOCK:
        if not job_is_running():
            return jsonify({"error": "No run is in progress."}), 409
        state = JOB["state"]

    STOP_REQUESTED.set()
    log_line("")
    log_line("Stop requested.")

    if state == "selecting":
        # Parked, waiting on a POST that is not coming. Release it through the
        # same path the Cancel button uses, or the worker would sit here until
        # the review timeout.
        SELECTION.update({"kept": [], "cancelled": True})
        SELECTION_READY.set()

    return jsonify({"stopping": True, "state": state})


@app.route("/api/status")
def api_status():
    """Current job state and the log so far."""
    with JOB_LOCK:
        return jsonify({
            "state": JOB["state"],
            "log": list(JOB["log"]),      # a copy, so callers cannot mutate it
            "error": JOB["error"],
            "run_id": JOB["run_id"],
            "started_at": JOB["started_at"],
            "finished_at": JOB["finished_at"],
            # What the pause is for. Carried by the server rather than
            # remembered in the page, so reloading the browser mid-run still
            # shows the right half of the panel.
            "reviewing": JOB.get("reviewing", False),
            "balancing": JOB.get("balancing", False),
            # Snapshotted on the way out: elapsed time and the estimate come from
            # the clock now, so they keep moving while a stalled model completes
            # nothing. The monotonic start means nothing in a browser.
            "progress": _progress_for_client(JOB.get("progress")),
        })


# --- API -- reading runs ---

def _load_run_or_404(run_id: str):
    """Resolve a run id from the URL, refusing anything malformed."""
    try:
        return runstore.load_run(run_id)
    except (FileNotFoundError, ValueError):
        abort(404)


@app.route("/api/runs")
def api_runs():
    """Summaries of every run, newest first."""
    return jsonify({"runs": [run.summary() for run in runstore.list_runs()]})


@app.route("/api/runs/<run_id>/report")
def api_run_report(run_id: str):
    """The full evaluation report for one run."""
    run = _load_run_or_404(run_id)
    if not run.detection_results():
        return jsonify({"error": "This run has no detector results yet."}), 404
    return jsonify(build_report(run_id))


@app.route("/api/runs/<run_id>/samples")
def api_run_samples(run_id: str):
    """Every sample in a run, with its judging outcome."""
    run = _load_run_or_404(run_id)

    generated = run.read_generation_manifest()

    # The two files directly rather than read_verified_manifest(), which merges
    # them: the review page must show "the judges admitted this" and "I kept
    # this last time" apart.
    admitted_ids = {
        entry["id"] for entry in
        (read_json(run.verified_manifest_file)
         if run.verified_manifest_file.exists() else [])
    }
    judged = run.verified_manifest_file.exists()

    selected_ids = {
        entry["id"] for entry in
        (read_json(run.selected_manifest_file)
         if run.selected_manifest_file.exists() else [])
    }
    reviewed = run.selected_manifest_file.exists()

    # Judge verdicts, indexed per model, so the page can render them side by
    # side without another round trip.
    judgements: dict[str, dict] = {}
    for record in run.judgement_results():
        judgements[record["judge_model"]] = {
            verdict["id"]: verdict for verdict in record["verdicts"]
        }

    return jsonify({
        "run_id": run_id,
        "judges": list(judgements),
        # Whether either stage ran at all: without these, "judged and rejected"
        # and "never judged" both arrive as admitted=False.
        "judged": judged,
        "reviewed": reviewed,
        "samples": [
            {
                **entry,
                "admitted": entry["id"] in admitted_ids,
                "selected": entry["id"] in selected_ids,
                "judge_verdicts": {
                    model: verdicts.get(entry["id"])
                    for model, verdicts in judgements.items()
                },
            }
            for entry in generated
        ],
    })


@app.route("/api/runs/<run_id>/sample/<sample_id>")
def api_run_sample(run_id: str, sample_id: str):
    """The source of one sample, plus its metadata."""
    run = _load_run_or_404(run_id)

    entry = next(
        (e for e in run.read_generation_manifest() if e["id"] == sample_id),
        None,
    )
    if entry is None:
        return jsonify({"error": "Unknown sample id."}), 404

    return jsonify({
        **entry,
        "code": run.read_sample_code(entry),
    })


@app.route("/api/runs/<run_id>/judgement")
def api_run_judgement(run_id: str):
    """Every judge's verdict side by side, with the admission decision."""
    run = _load_run_or_404(run_id)

    comparison = run.judgement_dir / "judgement_comparison.json"
    if not comparison.exists():
        return jsonify({"error": "This run has not been judged."}), 404

    from common import read_json
    return jsonify(read_json(comparison))


@app.route("/api/compare")
def api_compare():
    """Every evaluated run's ranking, for cross-run comparison."""
    from common import read_json

    rows = []
    for run in runstore.list_runs():
        if not run.comparison_report_file.exists():
            continue
        try:
            report = read_json(run.comparison_report_file)
        except (OSError, ValueError):
            # A truncated report from an interrupted run should not break the
            # whole comparison page.
            continue
        rows.append({
            "run_id": run.run_id,
            "created_at": run.metadata().get("created_at", ""),
            "source": report.get("dataset", {}).get("source", ""),
            # From the run's own metadata; the report does not carry this field,
            # and reading a perturbed run as an original is a wrong conclusion.
            "sample_state": runstore.sample_state(run.metadata()),
            "samples": report.get("dataset", {}).get("labelled_samples", 0),
            "ranking": report.get("ranking", []),
            "agreement": report.get("agreement", []),
        })

    return jsonify({"runs": rows})



# ---------------------------------------------------------------------------
# Local development entry point -- `python web/app.py` only. In the container
# the app is served by waitress (see Dockerfile).
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # 127.0.0.1 for local runs: no reason to accept connections from the
    # network when the browser is on the same machine.
    # debug=False because debug mode exposes an interactive debugger that
    # executes arbitrary code -- unacceptable in a tool holding API keys.
    app.run(host="127.0.0.1", port=8000, debug=False, threaded=True)
