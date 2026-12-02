"""Stage 3 of the pipeline -- run the tools under test.

Takes the samples that survived judging and runs any selection of detectors
over them, writing one result file per detector into the run directory. A
detector that cannot run is skipped and recorded, never scored as "safe".
"""

from __future__ import annotations

import inspect
import sys
import time
import traceback

import config
import runstore
from common import get_logger, write_json
from detectors import DETECTOR_REGISTRY
from detectors.detectvul import run_detectvul
from detectors.llm_tools import run_llm_detector
from detectors.ml_models import (InsufficientData, run_embedding,
                                 run_farasat, run_tfidf)
from detectors.lstm_pipeline import ModelUnavailable
from detectors.static_tools import run_bandit, run_codeql, run_semgrep

# Maps a registry key to the function that runs it. Kept out of
# DETECTOR_REGISTRY so that module -- which the web layer imports just to
# render the Tools panel -- does not pull in scikit-learn and the HTTP
# clients. Importing this module is what pulls in the heavy dependencies.
RUNNERS = {
    "static_bandit": run_bandit,
    "static_semgrep": run_semgrep,
    "static_codeql": run_codeql,
    "ml_farasat": run_farasat,
    "ml_detectvul": run_detectvul,
    "ml_tfidf": run_tfidf,
    "ml_embedding": run_embedding,
    "llm_detector": run_llm_detector,
}

# The trained pair is opt-in, and an unlisted key is refused by name further
# down rather than running something the registry does not describe.
if not config.ENABLE_TRAINED_ML:
    for _trained in config.TRAINED_ML_DETECTORS:
        RUNNERS.pop(_trained, None)

# Families registered in models.local.json get a runner built for them, so a
# model added through the /models page or manage_models.py is actually
# executable rather than merely listed. Shipped keys are never overwritten.
try:
    from detectors.ml_models import runner_for, user_family_keys

    for _key in user_family_keys():
        RUNNERS.setdefault(_key, runner_for(_key))
except Exception as _exc:                                    # noqa: BLE001
    # A broken overlay must not stop the shipped detectors from running.
    print(f"WARNING: registered ML detectors unavailable ({_exc})")

# What runs when the caller does not choose: all three static analysers, one
# tool from EACH ML family, and one LLM, so a default run always produces the
# full cross-paradigm comparison. ml_embedding is left out even where the
# trained pair is enabled, because it is the only ML detector that costs an
# API call per sample and ml_tfidf answers the same "what is learnable from
# these samples" question for free.
# CodeQL is a default despite needing a separate install, because it is the
# only static tool here that tracks taint through a framework model and
# leaving it out of the default pass made the static toolset look weaker than
# the tooling actually is. Its licence restricts analysis to open-source
# codebases -- see README.
#
# ml_detectvul is a default on the same reasoning, and for a second one. It is
# a transformer where ml_farasat is recurrent, so a default pass separates
# architecture from training data rather than leaving the pretrained toolset
# represented by one shape of model; and it is the only pretrained detector
# here that localises a statement natively, so without it a default run has no
# line-level ML prediction to score at all. Its checkpoint is a separate
# 586 MB download.
#
# Neither costs a silent wrong number when its prerequisite is missing: the
# runner raises ModelUnavailable, the run logs one warning and records the
# tool as unavailable, and it is never scored as having found the files clean.
DEFAULT_TOOLS = [
    "static_bandit", "static_semgrep", "static_codeql",
    "ml_farasat", "ml_detectvul", "llm_detector",
]
if config.ENABLE_TRAINED_ML:
    DEFAULT_TOOLS.insert(4, "ml_tfidf")


def _takes_on_count(runner) -> bool:
    """Whether a detector's runner accepts the per-sample progress counter."""
    try:
        return "on_count" in inspect.signature(runner).parameters
    except (TypeError, ValueError):                 # not introspectable
        return False


def run_detection(
    run_id: str,
    tools: list[str] | None = None,
    llm_provider: str | None = None,
    llm_models: list[str] | None = None,
    on_progress=None,
    on_count=None,
    should_stop=None,
) -> dict:
    """Run the selected detectors over a run's verified samples."""
    run = runstore.load_run(run_id)
    log = get_logger(run_id, on_progress)

    manifest = run.read_verified_manifest()
    if not manifest:
        raise SystemExit(
            f"Run {run_id} has no samples to analyse. Generate and judge first."
        )

    tools = tools or list(DEFAULT_TOOLS)
    unknown = [t for t in tools if t not in RUNNERS]
    if unknown:
        raise SystemExit(f"Unknown detector(s): {', '.join(unknown)}")

    # A model graded on a run it helped certify is REPORTED, not refused: it is
    # unusually good at finding the vulnerability it just confirmed, and no
    # metric in its row shows a symptom. The overlap is logged here and
    # recorded in the run so the row can be read with it in hand. See
    # docs/decisions.md.
    run_judges = set(run.metadata().get("judges") or [])
    overlap = sorted(run_judges.intersection(llm_models or []))
    if overlap:
        log.warning(
            f"  NOTE: {', '.join(overlap)} also judged this run, so its "
            "detector row is scored against labels it helped certify. "
            "Expect it to read better than it is; cite it with that said."
        )

    judged = run.verified_manifest_file.exists()

    log.info("")
    log.info("=== Stage 3: detection ===")
    log.info(
        f"Running {len(tools)} detector(s) over {len(manifest)} "
        f"{'verified' if judged else 'unverified'} samples"
    )
    if not judged:
        log.warning(
            "This run has not been judged, so detectors are being scored "
            "against unverified generator labels."
        )

    succeeded: list[str] = []
    failed: list[dict] = []

    for tool_key in tools:
        # Between detectors, not between samples: each detector writes one result
        # file covering every sample, so stopping inside one would leave it
        # scored on a subset while its neighbours were scored on all of it, and
        # the comparison table gives no sign of that.
        if should_stop is not None and should_stop():
            log.warning(
                f"  Stop requested; skipping {tool_key} and every detector "
                "after it. The detectors that finished are kept and can be "
                "evaluated."
            )
            break

        started = time.time()
        try:
            if tool_key == "llm_detector":
                if llm_models is not None and not llm_models:
                    log.info(
                        "  skipping the LLM toolset: no model selected"
                    )
                    continue

                # The LLM toolset expands into one detector per selected model, so
                # several models can appear side by side in one comparison.
                # None and [] mean different things, and the distinction is what lets
                # the toolset be switched off: None is "the caller did not say" and
                # falls through to the configured default, while [] is "no models
                # were selected" and skips the toolset rather than spending budget
                # the user has just declined.
                for model in (llm_models or [None]):
                    result = run_llm_detector(
                        run, manifest, log,
                        provider=llm_provider, model=model,
                        on_count=on_count,
                    )
                    result["runtime_seconds"] = round(time.time() - started, 2)
                    write_json(
                        run.detection_file(result["detector_key"]), result
                    )
                    succeeded.append(result["detector_key"])
                    started = time.time()
            else:
                runner = RUNNERS[tool_key]
                result = (runner(run, manifest, log, on_count=on_count)
                          if _takes_on_count(runner)
                          else runner(run, manifest, log))
                result["runtime_seconds"] = round(time.time() - started, 2)
                write_json(run.detection_file(tool_key), result)
                succeeded.append(tool_key)

        except (InsufficientData, ModelUnavailable) as exc:
            # Expected outcomes rather than defects: a run too small to train on,
            # or a pretrained model whose weights were never downloaded. Logged
            # without a traceback, and skipped rather than emitting "safe" for
            # every sample -- a model that never loaded has not found the files
            # clean, and scoring its silence would award it perfect specificity
            # for doing nothing.
            reason = ("insufficient_data" if isinstance(exc, InsufficientData)
                      else "model_unavailable")
            log.warning(f"  {tool_key} skipped: {exc}")
            failed.append({
                "tool": tool_key, "reason": reason, "detail": str(exc),
            })

        except Exception as exc:  # noqa: BLE001 - one toolset must not kill the run
            log.warning(f"  {tool_key} failed: {exc}")
            # Full traceback to the run log only; the browser sees the message.
            log.info(traceback.format_exc())
            failed.append({
                "tool": tool_key, "reason": "error", "detail": str(exc)[:500],
            })

    # Keep this pass as a round of its own. Re-analysing a run is how one
    # tool selection is compared against another, so each pass has to remain
    # readable after the next one has written over the flat result files.
    round_id = run.record_detection_round(
        succeeded,
        label=", ".join(tools),
        extra={
            "llm_models": list(llm_models or []),
            "failed": [f["tool"] for f in failed],
            # Recorded on the round, not only logged: a reader coming to
            # these numbers later has to be able to see that a detector row
            # was scored against labels the same model helped certify.
            "also_judged": overlap,
        },
    )
    if round_id:
        log.info(f"Recorded this pass as {round_id}")

    run.update_metadata(
        status="detected",
        detectors_run=succeeded,
        detectors_failed=[f["tool"] for f in failed],
        detection_sample_count=len(manifest),
        # Empty on almost every run. Non-empty means at least one detector
        # row is inflated by having judged the set it is scored on.
        detectors_that_also_judged=overlap,
        # Cleared because this pass ran against the current labels. Judging sets
        # the flag, and the evaluation reads it to decide whether the newest
        # archived round is still "this pass".
        detection_stale_after_judging=False,
    )

    log.info(
        f"Detection complete: {len(succeeded)} succeeded, {len(failed)} failed"
    )

    return {
        "run_id": run_id,
        "samples": len(manifest),
        "succeeded": succeeded,
        "failed": failed,
        "also_judged": overlap,
    }


# The LLM toolset has five possible backends and needs only one: the Judgment
# API, Anthropic, OpenAI, a local Ollama tag, or a typed System One model.
# Laya needs no credential at all, so gating the toolset on the Judgment API key
# would mark it unavailable for a user whose selection would have worked.
# WHICH model is reachable is checked at selection time and again on the first
# call.
def available_tools() -> dict[str, bool]:
    """Report which detectors can actually run in this environment."""
    status: dict[str, bool] = {}

    try:
        from detectors.static_tools import tool_available
        status["static_bandit"] = tool_available("bandit")
        status["static_semgrep"] = tool_available("semgrep")
        # CodeQL is a standalone CLI, not a console script in the virtualenv,
        # so it has its own lookup. This only stats paths.
        from detectors.static_tools import codeql_available
        status["static_codeql"] = codeql_available()
    except Exception:  # noqa: BLE001
        status["static_bandit"] = status["static_semgrep"] = False
        status["static_codeql"] = False

    # The pretrained detectors need their downloaded weights. This only stats
    # files -- it does not load TensorFlow -- so the Tools page stays fast.
    try:
        from detectors.ml_models import family_available
        status["ml_farasat"] = family_available("ml_farasat")
    except Exception:  # noqa: BLE001
        status["ml_farasat"] = False

    # DetectVul keeps its weights elsewhere and in another format, so it has
    # its own check. This also only stats files.
    try:
        from detectors.detectvul import available as detectvul_available
        status["ml_detectvul"] = detectvul_available()
    except Exception:  # noqa: BLE001
        status["ml_detectvul"] = False

    # The lexical detector needs only scikit-learn, which is a hard dependency
    # of the evaluation code anyway -- so in practice it is always available.
    try:
        import sklearn  # noqa: F401
        status["ml_tfidf"] = True
    except ImportError:
        status["ml_tfidf"] = False

    # Only credential presence is checked here, because probing the network on
    # every page load would make the interface sluggish. The embedding
    # detector needs scikit-learn AND a reachable endpoint to vectorise with.
    try:
        from common import credential_status
        creds = credential_status()
        has_api = bool(creds["judgment_url"] and creds["judgment_key"])
        status["ml_embedding"] = status["ml_tfidf"] and has_api

        import config
        from providers import systemone_available
        has_typed = any(
            systemone_available(model)[0] for model in config.SYSTEMONE_MODELS
        )
        status["llm_detector"] = bool(
            has_api or creds["anthropic_key"] or creds["openai_key"]
            or has_typed
        )
    except Exception:  # noqa: BLE001
        status["ml_embedding"] = status["llm_detector"] = False

    return status


def main() -> None:
    """Run detection from the command line."""
    args = sys.argv[1:]

    if args:
        run_id, tools = args[0], (args[1:] or None)
    else:
        latest = runstore.latest_run()
        if latest is None:
            raise SystemExit("No runs found. Run 'python src/generate.py' first.")
        run_id, tools = latest.run_id, None
        print(f"No run id given; using the most recent: {run_id}")

    summary = run_detection(run_id, tools=tools, on_progress=print)
    if summary["failed"]:
        for failure in summary["failed"]:
            print(f"  ! {failure['tool']}: {failure['detail'][:200]}")


if __name__ == "__main__":
    main()
