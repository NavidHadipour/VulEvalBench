"""Toolset 1 -- static analysis detectors: Bandit, Semgrep and CodeQL.

All four scan Python source for known-bad patterns and report findings with
line numbers; none produces a per-file verdict, so this module converts
findings into the benchmark's label and CWE answer. Each runs as a subprocess
with an argument list and no shell.

They share `_verdict_from_findings` deliberately: the conversion from findings
to a verdict is the one place a static tool could be handed an advantage, so
there is exactly one implementation of it and every tool in this toolset goes
through it.

CodeQL differs from the other three in two ways that the code has to handle.
It is not a pip package, so it is discovered separately (`codeql_path`), and
it needs a database built from the source before any query runs -- the other
three read the files directly.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import config
import cwe_taxonomy
from common import PROJECT_ROOT
from detectors import build_result, make_prediction


# --- Tool discovery ---
# Executables are looked up next to the running interpreter rather than on
# PATH: the tools are installed into the project virtualenv, and the web app
# may be launched by a process whose PATH does not include that venv's
# Scripts/bin directory.
def _tool_path(tool: str) -> Path | None:
    """Locate a console script installed alongside the current interpreter."""
    bin_dir = Path(sys.executable).parent
    for candidate in (bin_dir / f"{tool}.exe", bin_dir / tool):
        if candidate.exists():
            return candidate
    return None


def tool_available(tool: str) -> bool:
    """True if `tool` can be executed. Used to grey out unavailable tools."""
    return _tool_path(tool) is not None


SEMGREP_CONFIG = "p/python"

# Both tools report their own confidence per finding; these map onto the
# 0.0-1.0 scale the framework uses. The two happen to share vocabulary, so one
# table serves both.
TOOL_CONFIDENCE = {"HIGH": 0.9, "MEDIUM": 0.6, "LOW": 0.35}


# --- Shared finding -> verdict logic ---

# The benchmark catalogue expanded down MITRE's ChildOf tree, computed once at
# import. Descendants only -- see cwe_taxonomy for why ancestors are excluded.
_CATALOGUE_WITH_DESCENDANTS = cwe_taxonomy.descendants_of(config.CWE_CATEGORIES)

# The two scoring policies, computed side by side on every run so neither is
# hidden. "strict" is exact-id matching; "hierarchy" also accepts a more
# specific child of a catalogue entry.
POLICY_STRICT = "strict"
POLICY_HIERARCHY = "hierarchy"


def _in_scope(cwe: str | None, policy: str = POLICY_HIERARCHY) -> bool:
    """True if a finding with this CWE should count towards a verdict."""
    if not config.STATIC_SCOPE_TO_BENCHMARK_CWES:
        return True
    if policy == POLICY_STRICT:
        return cwe in config.CWE_CATEGORIES
    return cwe in _CATALOGUE_WITH_DESCENDANTS


def _verdict_from_findings(sample_id: str, findings: list[dict],
                           tool_name: str,
                           policy: str = POLICY_HIERARCHY) -> dict:
    """Turn one file's findings into one prediction."""
    in_scope = [f for f in findings if _in_scope(f.get("cwe"), policy)]

    if not in_scope:
        # No relevant finding is a positive claim that the file is clean --
        # that is what a linter reporting nothing means.
        note = (
            f"{tool_name} reported no findings in the benchmark's categories"
            + (f" ({len(findings)} out-of-scope finding(s) ignored)"
               if findings else "")
        )
        return make_prediction(sample_id, False, None, 0.6, note)

    best = max(in_scope, key=lambda f: f.get("confidence", 0.0))
    detail = "; ".join(
        f"{f.get('code', '?')} {f.get('message', '')}".strip()
        for f in in_scope[:3]
    )
    return make_prediction(
        sample_id,
        True,
        best.get("cwe"),
        best.get("confidence", 0.6),
        f"{tool_name}: {detail}",
        lines=[f.get("line") for f in in_scope if f.get("line")],
    )


def _empty_findings(manifest: list[dict]) -> dict[str, list[dict]]:
    """A findings map with an entry for every sample, so files with no findings
    still receive an explicit 'clean' verdict rather than being omitted."""
    return {entry["file"]: [] for entry in manifest}


def _package(tool_key: str, tool_name: str, manifest: list[dict],
             findings_by_file: dict[str, list[dict]], total: int,
             log, extra: dict) -> dict:
    """Build the result envelope, scoring under BOTH scoping policies."""
    predictions = [
        _verdict_from_findings(
            entry["id"], findings_by_file[entry["file"]], tool_name,
            POLICY_HIERARCHY,
        )
        for entry in manifest
    ]
    predictions_strict = [
        _verdict_from_findings(
            entry["id"], findings_by_file[entry["file"]], tool_name,
            POLICY_STRICT,
        )
        for entry in manifest
    ]

    all_findings = [f for fs in findings_by_file.values() for f in fs]
    in_hierarchy = sum(
        1 for f in all_findings if _in_scope(f["cwe"], POLICY_HIERARCHY)
    )
    in_strict = sum(
        1 for f in all_findings if _in_scope(f["cwe"], POLICY_STRICT)
    )

    log.info(
        f"    {total} finding(s); in benchmark categories: "
        f"{in_strict} exact, {in_hierarchy} including CWE descendants"
    )
    if in_hierarchy > in_strict:
        # Worth surfacing: these are findings the strict policy throws away
        # even though the tool named a child of a category we asked about.
        log.info(
            f"    {in_hierarchy - in_strict} finding(s) matched only via the "
            "MITRE CWE hierarchy"
        )

    result = build_result(tool_key, predictions, {
        "tool_version": _tool_version(extra.pop("executable")),
        "findings_total": total,
        "findings_in_scope": in_hierarchy,
        "findings_in_scope_strict": in_strict,
        "scoped_to_benchmark_cwes": config.STATIC_SCOPE_TO_BENCHMARK_CWES,
        "cwe_scope_policy": POLICY_HIERARCHY,
        "cwe_hierarchy_version": cwe_taxonomy.load_hierarchy().get("version"),
        **extra,
    })
    result["predictions_strict"] = predictions_strict
    return result


# --- Bandit ---

def run_bandit(run, manifest: list[dict], log) -> dict:
    """Run Bandit over a run's samples and convert its findings to verdicts."""
    executable = _tool_path("bandit")
    if executable is None:
        raise RuntimeError(
            "bandit is not installed in this environment: pip install bandit"
        )

    log.info("  running Bandit")

    # `-f json` for machine-readable output, `-q` to suppress the progress
    # banner, `-r` to recurse into the samples directory.
    process = subprocess.run(
        [str(executable), "-f", "json", "-q", "-r", str(run.samples_dir)],
        capture_output=True, text=True, timeout=600,
    )

    # Bandit exits 1 when it finds issues, which is not an error condition
    # here -- findings are the entire point. Only an unparseable stdout is a
    # real failure.
    try:
        report = json.loads(process.stdout or "{}")
    except json.JSONDecodeError as exc:
        raise RuntimeError(
            f"Could not parse Bandit output: {exc}. stderr: {process.stderr[:300]}"
        ) from exc

    findings_by_file = _empty_findings(manifest)
    total = 0

    for issue in report.get("results", []):
        # Bandit emits paths with mixed separators on Windows
        # ("dir/subdir\\sample_001.py"), so matching is done on the basename
        # rather than on the path as given.
        filename = Path(issue.get("filename", "").replace("\\", "/")).name
        if filename not in findings_by_file:
            continue

        cwe_id = (issue.get("issue_cwe") or {}).get("id")
        total += 1
        findings_by_file[filename].append({
            "cwe": f"CWE-{cwe_id}" if cwe_id else None,
            "code": issue.get("test_id", ""),
            "message": issue.get("issue_text", ""),
            "line": issue.get("line_number", 0),
            "confidence": TOOL_CONFIDENCE.get(
                issue.get("issue_confidence", "MEDIUM"), 0.6
            ),
        })

    return _package("static_bandit", "Bandit", manifest, findings_by_file,
                    total, log, {"executable": executable})


# --- Semgrep ---

# Semgrep reports CWEs as a list of descriptive strings, e.g.
# "CWE-918: Server-Side Request Forgery (SSRF)". Only the identifier before the
# colon is comparable with the benchmark's categories.
_CWE_ID_RE = re.compile(r"(CWE-\d+)")


def run_semgrep(run, manifest: list[dict], log) -> dict:
    """Run Semgrep over a run's samples and convert its findings to verdicts.
    """
    executable = _tool_path("semgrep")
    if executable is None:
        raise RuntimeError(
            "semgrep is not installed in this environment: pip install semgrep\n"
            "On older releases semgrep had no Windows build; 1.173 or newer does."
        )

    log.info(f"  running Semgrep ({SEMGREP_CONFIG})")

    process = subprocess.run(
        [
            str(executable), "scan",
            f"--config={SEMGREP_CONFIG}",
            "--json",
            "--quiet",
            # Sample directories are inside the project, which is gitignored;
            # without this semgrep would skip every file it was asked to scan.
            "--no-git-ignore",
            # Samples are standalone programs, so no project config should
            # influence their analysis.
            "--metrics=off",
            str(run.samples_dir),
        ],
        capture_output=True, text=True, timeout=900,
    )

    try:
        report = json.loads(process.stdout or "{}")
    except json.JSONDecodeError as exc:
        raise RuntimeError(
            f"Could not parse Semgrep output: {exc}. "
            f"stderr: {process.stderr[:400]}"
        ) from exc

    # A ruleset that failed to download yields zero findings, which is
    # indistinguishable from "every file is clean" once converted to verdicts.
    # Fail loudly instead of quietly scoring a tool that never ran.
    fatal = [
        e for e in report.get("errors", [])
        if e.get("level") in ("error", "fatal")
    ]
    if fatal and not report.get("results"):
        raise RuntimeError(
            "Semgrep produced no results and reported errors -- the ruleset "
            f"may have failed to download. First error: {str(fatal[0])[:300]}"
        )

    findings_by_file = _empty_findings(manifest)
    total = 0

    for issue in report.get("results", []):
        # Semgrep emits native separators, so match on the basename.
        filename = Path(issue.get("path", "").replace("\\", "/")).name
        if filename not in findings_by_file:
            continue

        extra = issue.get("extra", {}) or {}
        metadata = extra.get("metadata", {}) or {}

        # Take the first parseable CWE; a rule occasionally lists several, and
        # the benchmark asks for a single category per sample.
        cwe = None
        for entry in (metadata.get("cwe") or []):
            match = _CWE_ID_RE.search(str(entry))
            if match:
                cwe = match.group(1)
                break

        total += 1
        findings_by_file[filename].append({
            "cwe": cwe,
            "code": issue.get("check_id", "").split(".")[-1],
            "message": extra.get("message", "").strip().split("\n")[0][:160],
            "line": (issue.get("start") or {}).get("line", 0),
            "confidence": TOOL_CONFIDENCE.get(
                str(metadata.get("confidence", "MEDIUM")).upper(), 0.6
            ),
        })

    return _package("static_semgrep", "Semgrep", manifest, findings_by_file,
                    total, log,
                    {"executable": executable, "ruleset": SEMGREP_CONFIG})


def _tool_version(executable: Path) -> str:
    """Best-effort version string, recorded so a run stays reproducible."""
    try:
        out = subprocess.run(
            [str(executable), "--version"],
            capture_output=True, text=True, timeout=30,
        )
        return (out.stdout or out.stderr).strip().splitlines()[0][:80]
    except Exception:  # noqa: BLE001 - version reporting must never be fatal
        return "unknown"


# --- CodeQL ---
# The only tool in this toolset that is not a pip package: CodeQL ships as a
# standalone CLI from GitHub, so `_tool_path` -- which looks beside the running
# interpreter for a console script -- cannot find it. Three locations are
# tried, most specific first, so an installation can be pointed at explicitly
# without editing code.
#
# LICENCE. The CodeQL CLI is not open source. GitHub's terms permit academic
# research per user, but grant analysis only of an "Open Source Codebase", and
# restrict automated analysis outside that case. Running this detector is
# therefore a decision about the licence as much as about the method. It IS in
# DEFAULT_TOOLS -- leaving it out made the static toolset look weaker than the
# tooling actually is -- so the licence is surfaced where the decision is
# taken instead: src/fetch_codeql.py prints it on install, and the CLI is
# never fetched without that command being run. See docs/decisions.md.
def codeql_path() -> Path | None:
    """Locate the CodeQL CLI, or None if this installation has no copy."""
    explicit = (config.CODEQL_PATH or "").strip()
    if explicit:
        candidate = Path(explicit)
        # Accept either the binary itself or the directory holding it: the
        # distribution unpacks to a directory, and both are natural to paste
        # into a config value.
        if candidate.is_dir():
            for name in ("codeql.exe", "codeql"):
                if (candidate / name).exists():
                    return candidate / name
            return None
        return candidate if candidate.exists() else None

    # Unpacked inside the project. `tools/` is gitignored: the distribution is
    # several hundred megabytes and is not ours to redistribute.
    for name in ("codeql.exe", "codeql"):
        bundled = PROJECT_ROOT / "tools" / "codeql" / name
        if bundled.exists():
            return bundled

    found = shutil.which("codeql")
    return Path(found) if found else None


def codeql_available() -> bool:
    """True if the CodeQL CLI can be executed. Used to grey the tool out."""
    return codeql_path() is not None


# CodeQL tags each rule with the CWEs it addresses, zero-padded to three
# digits: `external/cwe/cwe-089`. Only the number is comparable with the
# benchmark's categories, and it has to lose the padding to match "CWE-89".
_CODEQL_CWE_TAG_RE = re.compile(r"external/cwe/cwe-0*(\d+)")


# CodeQL reports a numeric `security-severity` (the CVSS-style band it
# publishes per rule) and a categorical `problem.severity`. Both are mapped
# onto the same HIGH/MEDIUM/LOW vocabulary the other static tools report, so
# one confidence scale covers the whole toolset and no tool's numbers sit on a
# private scale. The cut-offs are GitHub's own published bands.
def _codeql_confidence(rule_props: dict) -> float:
    """Map a CodeQL rule's severity onto this framework's 0.0-1.0 scale."""
    raw = rule_props.get("security-severity")
    if raw is not None:
        try:
            severity = float(raw)
        except (TypeError, ValueError):
            severity = None
        if severity is not None:
            if severity >= 7.0:
                return TOOL_CONFIDENCE["HIGH"]
            if severity >= 4.0:
                return TOOL_CONFIDENCE["MEDIUM"]
            return TOOL_CONFIDENCE["LOW"]

    # No security severity: a non-security query, or an older pack. Fall back
    # on the categorical field every SARIF rule carries.
    bucket = {
        "error": "HIGH", "warning": "MEDIUM", "recommendation": "LOW",
    }.get(str(rule_props.get("problem.severity", "")).lower(), "MEDIUM")
    return TOOL_CONFIDENCE[bucket]


def _codeql_rule_index(sarif_run: dict) -> dict[str, dict]:
    """Build `rule id -> {cwe, confidence, name}` from a SARIF run's rules.

    A SARIF result carries only a `ruleId`; the CWE tags and the severity live
    once per rule in the tool's driver, so the two have to be joined here.
    """
    driver = (sarif_run.get("tool") or {}).get("driver") or {}
    index: dict[str, dict] = {}

    for rule in driver.get("rules") or []:
        rule_id = rule.get("id")
        if not rule_id:
            continue
        props = rule.get("properties") or {}

        # A rule may list several CWEs. The benchmark asks for one category per
        # sample, so the first tag wins -- the same rule the Semgrep path
        # follows, for the same reason.
        cwe = None
        for tag in props.get("tags") or []:
            match = _CODEQL_CWE_TAG_RE.search(str(tag))
            if match:
                cwe = f"CWE-{int(match.group(1))}"
                break

        index[rule_id] = {
            "cwe": cwe,
            "confidence": _codeql_confidence(props),
            "name": rule.get("name") or rule_id,
        }

    return index


def _codeql_env() -> dict:
    """Environment for a CodeQL subprocess, with a resolvable `python`.

    CodeQL's Python extractor shells out to its own autobuild.cmd, whose last
    line calls a BARE `python` from a fresh cmd.exe. That resolves against the
    system PATH, where a virtual environment does not appear -- so on a
    machine whose Python was installed only through the `py` launcher, or
    where `python` is the Microsoft Store stub, extraction dies with a bare
    "Exit status 4" that never mentions Python at all. Putting this
    interpreter's own directory first makes `python` resolve to the same
    interpreter that is running the framework, on every machine.

    CODEQL_PYTHON is set as well. The 2.27 launchers do not read it, but it is
    the documented knob and costs nothing if a later release restores it.
    """
    env = os.environ.copy()
    interpreter = Path(sys.executable).resolve()
    env["PATH"] = str(interpreter.parent) + os.pathsep + env.get("PATH", "")
    env.setdefault("CODEQL_PYTHON", str(interpreter))
    return env


def _codeql_database(executable: Path, samples_dir: Path, db_dir: Path,
                     log) -> None:
    """Build a CodeQL database over the samples directory."""
    log.info("    building the CodeQL database")
    process = subprocess.run(
        [
            str(executable), "database", "create", str(db_dir),
            "--language=python",
            f"--source-root={samples_dir}",
            "--overwrite",
            # 0 means one thread per core. Extraction is the slow half of a
            # CodeQL run over a directory of many small files.
            "--threads=0",
        ],
        capture_output=True, text=True, timeout=1800,
        env=_codeql_env(),
    )
    if process.returncode != 0:
        # Both streams: CodeQL reports the extractor's own failure on stdout
        # as "[build-stderr] ..." lines, so a stderr-only message hides the
        # one line that says what actually went wrong.
        detail = ((process.stdout or "") + (process.stderr or "")).strip()
        raise RuntimeError(
            "CodeQL could not build a database from the samples "
            f"(exit {process.returncode}).\n"
            f"{detail[-1200:]}"
        )


def _codeql_analyze(executable: Path, db_dir: Path, sarif_file: Path,
                    log) -> None:
    """Run the configured query suite and write SARIF."""
    log.info(f"    running {config.CODEQL_SUITE}")
    process = subprocess.run(
        [
            str(executable), "database", "analyze", str(db_dir),
            config.CODEQL_SUITE,
            "--format=sarif-latest",
            f"--output={sarif_file}",
            # Fetch the query pack if this machine does not have it yet, so a
            # first run works without a separate `codeql pack download`.
            "--download",
            "--threads=0",
        ],
        capture_output=True, text=True, timeout=3600,
    )
    if process.returncode != 0:
        stderr = (process.stderr or "")[-600:]
        hint = ""
        if "download" in stderr.lower() or "registry" in stderr.lower():
            hint = (
                "\nThe query pack may not be reachable. Fetch it once with: "
                "python src/fetch_codeql.py   (or directly: "
                f"codeql pack download {config.codeql_pack()})"
            )
        raise RuntimeError(
            f"CodeQL analysis failed (exit {process.returncode}). "
            f"stderr: {stderr}{hint}"
        )


def run_codeql(run, manifest: list[dict], log) -> dict:
    """Build a CodeQL database over a run's samples and score its findings."""
    executable = codeql_path()
    if executable is None:
        raise RuntimeError(
            "The CodeQL CLI was not found. Install it with: "
            "python src/fetch_codeql.py   -- which downloads GitHub's own "
            "release into tools/codeql/ and verifies it. Alternatively put an "
            "existing copy on PATH or set CODEQL_PATH in src/config.py. Note "
            "its licence "
            "terms before running it on a codebase that is not open source "
            "-- see docs/decisions.md."
        )

    log.info("  running CodeQL")

    # The database is rebuilt from the samples every time and is large, so it
    # goes to a temporary directory rather than into the run: an archived run
    # should not carry hundreds of megabytes of regenerable index.
    workspace = Path(tempfile.mkdtemp(prefix="vulevalbench-codeql-"))
    try:
        db_dir = workspace / "db"
        sarif_file = workspace / "results.sarif"

        _codeql_database(executable, run.samples_dir, db_dir, log)
        _codeql_analyze(executable, db_dir, sarif_file, log)

        try:
            report = json.loads(sarif_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise RuntimeError(
                f"Could not read CodeQL's SARIF output: {exc}"
            ) from exc
    finally:
        shutil.rmtree(workspace, ignore_errors=True)

    findings_by_file, total, engines = _codeql_findings(report, manifest)

    return _package("static_codeql", "CodeQL", manifest, findings_by_file,
                    total, log,
                    {"executable": executable,
                     "ruleset": config.CODEQL_SUITE,
                     "engine": "; ".join(dict.fromkeys(engines)) or None})


def _codeql_findings(report: dict, manifest: list[dict]) -> tuple:
    """Convert a SARIF report into this module's findings map.

    Split out from `run_codeql` so the SARIF shape can be tested without a
    CodeQL installation -- the parsing is the part most likely to break when
    the CLI changes its output.
    """
    findings_by_file = _empty_findings(manifest)
    total = 0
    engines = []

    for sarif_run in report.get("runs") or []:
        rules = _codeql_rule_index(sarif_run)
        driver = (sarif_run.get("tool") or {}).get("driver") or {}
        version = driver.get("semanticVersion") or driver.get("version")
        if version:
            engines.append(f"{driver.get('name', 'codeql')} {version}")

        for result in sarif_run.get("results") or []:
            locations = result.get("locations") or []
            if not locations:
                # A result with no location cannot be attributed to a sample,
                # so it is dropped rather than charged to an arbitrary file.
                continue

            physical = locations[0].get("physicalLocation") or {}
            uri = (physical.get("artifactLocation") or {}).get("uri", "")
            filename = Path(uri.replace("\\", "/")).name
            if filename not in findings_by_file:
                continue

            rule_id = result.get("ruleId") or ""
            rule = rules.get(rule_id, {})
            message = (result.get("message") or {}).get("text", "")

            total += 1
            findings_by_file[filename].append({
                "cwe": rule.get("cwe"),
                # CodeQL ids look like "py/sql-injection", which plays the same
                # role as Bandit's B608 in the other tools.
                "code": rule_id,
                "message": message.strip().split("\n")[0][:160],
                "line": (physical.get("region") or {}).get("startLine", 0),
                "confidence": rule.get("confidence", 0.6),
            })

    return findings_by_file, total, engines
