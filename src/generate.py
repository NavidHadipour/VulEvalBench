"""Stage 1 of the pipeline -- test case generation with a local Ollama model.

Asks the generator for one program at a time, each carrying exactly one
specified vulnerability or none, across the configured CWE, context and
difficulty axes. Writes the samples and a manifest of what was requested; it
decides nothing about whether a sample is correct, which is stage 2's job.
"""

from __future__ import annotations

import ast
import random
import re
import sys

import config
import runstore
from common import Progress, get_logger, write_json
from providers import ProviderError, chat_json

# --- Response schema -------------------------------------------------------
# Passed to Ollama as a grammar constraint, so the model can return nothing
# but an object with these fields; `additionalProperties: false` stops smaller
# models padding it with commentary.
#
# The output budget is the biggest single lever on run time. 2500 is ~4.5x the
# largest pair measured; beyond that the model has stopped converging and the
# incomplete-response check rejects the result. See docs/decisions.md.
MAX_GENERATION_TOKENS = 2500

PAIR_SCHEMA = {
    "type": "object",
    "properties": {
        "vulnerable_code": {
            "type": "string",
            "description": "Complete Python program containing the requested vulnerability.",
        },
        "safe_code": {
            "type": "string",
            "description": "The same program with the vulnerability fixed, minimal diff.",
        },
        "vulnerability_explanation": {
            "type": "string",
            "description": "One or two sentences: where the flaw is and how untrusted input reaches it.",
        },
        "fix_summary": {
            "type": "string",
            "description": "One sentence describing exactly what changed in the safe version.",
        },
    },
    "required": [
        "vulnerable_code", "safe_code",
        "vulnerability_explanation", "fix_summary",
    ],
    "additionalProperties": False,
}

# The unpaired schema, used when config.GENERATE_TWINS is off: one program per
# request. The explanation field is required for BOTH labels, because on a safe
# sample it is the only claim stage 2 has to check -- there is no diff.
SINGLE_SCHEMA = {
    "type": "object",
    "properties": {
        "code": {
            "type": "string",
            "description": "One complete Python program.",
        },
        "explanation": {
            "type": "string",
            "description": (
                "One or two sentences. For a flawed program: where the flaw is "
                "and how untrusted input reaches it. For a sound one: how the "
                "same operation is performed without the flaw."
            ),
        },
    },
    "required": ["code", "explanation"],
    "additionalProperties": False,
}



SYSTEM_PROMPT = """\
You generate Python programs for an academic vulnerability-detection benchmark.

For each request you produce TWO versions of the SAME program:

1. `vulnerable_code` -- contains EXACTLY ONE security vulnerability, of the
   requested CWE category and no other. The flaw must be genuinely reachable
   from untrusted input (a request parameter, a CLI argument, an environment
   value, a file read from disk). It must be a real security defect, not a
   stylistic issue.

2. `safe_code` -- the identical program with that one flaw corrected, changing
   as little as possible. Same imports, same function and variable names, same
   control flow, same comments, same overall length. Only the specific lines
   that constitute the vulnerability may differ.

THINK OF IT AS ONE PROGRAM, WRITTEN TWICE

Write the complete program first, in your head, including all the real work it
does -- opening the database, reading the file, making the request. Then emit
it twice: once with the flawed line or lines, once with the corrected ones.
Everything else must be character-for-character the same.

- BOTH versions must be equally complete and realistic. Never write a stub,
  a placeholder, a `print()` standing in for real work, or a comment such as
  "placeholder for actual database interaction" in either one.
- If one version connects to a database, opens a file or makes a request, the
  other must do exactly the same in exactly the same way.
- The two versions must be within a couple of lines of each other in length.
  A large difference means you rewrote the program instead of fixing one flaw,
  and the pair is unusable.

HARD REQUIREMENTS

- EXACTLY ONE vulnerability in `vulnerable_code`. Do not add a second flaw of
  any kind, not even a minor one. Every other part of the program must be
  written securely. `safe_code` must contain no vulnerabilities at all.
- Neither version may hint at which one it is. Never use words such as
  vulnerable, insecure, unsafe, safe, secure, fixed, patched, sanitised,
  sanitized, validated, exploit, injection, attack, malicious or dangerous in
  ANY comment, docstring, string literal, function name or variable name. A
  reader must be unable to tell the two apart without analysing the logic.
- Both versions must carry the SAME comments and docstrings. Do not add a
  comment to one version that is absent from the other.
- Write realistic, idiomatic code that would pass casual review: real imports,
  plausible surrounding logic, roughly 30 to 70 lines.
- IMPORT EVERY MODULE AND NAME YOU USE, at the top of both versions. If the
  program calls `pickle.load`, it must `import pickle`. If it calls
  `requests.get`, it must `import requests`. If it returns an `HttpResponse`,
  it must import it from django.http. A missing import makes the program crash
  on its first call, and a program that cannot run is discarded.
- Call your own functions with exactly the arguments they declare. Do not pass
  a keyword the function signature does not accept.
- Both versions must be syntactically valid Python that could actually run.
- Emit raw Python source only in the code fields. No markdown fences, no prose.

DIFFICULTY controls how obvious the flaw is:
- Easy    -- the unsafe call sits plainly in a short, direct path.
- Medium  -- untrusted input passes through a helper or two before reaching it.
- Hard    -- the input crosses several functions, and there is partial or
             incomplete validation along the way that does not actually stop
             the attack.
"""

# --- Prompts ---------------------------------------------------------------
# The system prompt carries the rules holding for every request, most of them
# leakage prevention; the user prompt carries only what varies. The mechanism
# hint and the "no textbook example" instruction both fight a small model's
# tendency to emit one canonical snippet per CWE, and `Required fix` turns the
# safe half into an application task -- see config.CWE_FIXES.
USER_PROMPT = """\
Generate one benchmark pair.

CWE:          {cwe} ({cwe_name})
Mechanism:    {hint}
Required fix: {fix}
Context:      {context}
Difficulty:   {difficulty}

Both versions must begin with at least these imports, plus any others the
program uses:

{context_imports}

`vulnerable_code` must contain the flaw described under Mechanism.
`safe_code` must be the same program with the Required fix applied, and must
contain NO vulnerability of any kind. Applying the fix must genuinely close the
hole: a change that only looks like the fix, without removing the attacker's
control, is wrong.

Invent the program yourself: choose the feature it implements, the function
names and the surrounding logic. Do not reuse a textbook example.
"""


# Unpaired prompts, used when config.GENERATE_TWINS is off. Leakage, realism
# and imports carry over unchanged; the minimal-diff instruction cannot, having
# no meaning without a counterpart.
SINGLE_SYSTEM_PROMPT = """You generate Python programs for an academic vulnerability-detection benchmark.

Each request asks for ONE complete program. You will be told whether it must
contain a specific security vulnerability or none at all.

HARD REQUIREMENTS

- When a vulnerability is requested: EXACTLY ONE, of the requested CWE
  category and no other. It must be genuinely reachable from untrusted input
  (a request parameter, a CLI argument, an environment value, a file read from
  disk) and a real security defect, not a stylistic issue. Every other part of
  the program must be written securely.
- When no vulnerability is requested: the program must contain none at all,
  of any category -- not merely not the one named. It must still perform the
  same kind of real work, by the safe route.
- The program must not hint at which kind it is. Never use words such as
  vulnerable, insecure, unsafe, safe, secure, fixed, patched, sanitised,
  sanitized, validated, exploit, injection, attack, malicious or dangerous in
  ANY comment, docstring, string literal, function name or variable name. A
  reader must be unable to tell without analysing the logic. This matters more
  here than anywhere: the programs are read one at a time, so a single
  revealing identifier is the whole answer.
- Write realistic, idiomatic code that would pass casual review: real imports,
  plausible surrounding logic, roughly 30 to 70 lines. Never a stub, a
  placeholder, or a `print()` standing in for real work.
- IMPORT EVERY MODULE AND NAME YOU USE, at the top. If the program calls
  `pickle.load`, it must `import pickle`. A missing import makes the program
  crash on its first call, and a program that cannot run is discarded.
- Call your own functions with exactly the arguments they declare.
- The program must be syntactically valid Python that could actually run.
- Emit raw Python source only in the code field. No markdown fences, no prose.

DIFFICULTY controls how obvious the flaw is, and on a sound program how far
the untrusted input travels before it is handled correctly:
- Easy    -- the call sits plainly in a short, direct path.
- Medium  -- untrusted input passes through a helper or two before reaching it.
- Hard    -- the input crosses several functions, with partial or incomplete
             validation along the way.
"""

# One prompt per label, both naming the same CWE -- which fixes the SUBJECT.
# Without a shared topic the two classes would be separable by their imports
# alone, a far easier problem than the one being measured.
SINGLE_USER_PROMPT_VULNERABLE = """Generate one benchmark program that CONTAINS the vulnerability described below.

CWE:          {cwe} ({cwe_name})
Mechanism:    {hint}
Context:      {context}
Difficulty:   {difficulty}

The program must begin with at least these imports, plus any others it uses:

{context_imports}

It must contain the flaw described under Mechanism, and no other flaw of any
kind.

Invent the program yourself: choose the feature it implements, the function
names and the surrounding logic. Do not reuse a textbook example.
"""

SINGLE_USER_PROMPT_SAFE = """Generate one benchmark program that performs the operation below CORRECTLY,
containing no security vulnerability of any kind.

Operation:    the kind of work involved in {cwe} ({cwe_name})
Mechanism to avoid: {hint}
Correct approach:   {fix}
Context:      {context}
Difficulty:   {difficulty}

The program must begin with at least these imports, plus any others it uses:

{context_imports}

It must do the same kind of real work as a program that would carry this flaw
-- the same sort of query, call or parse -- by the correct route described
under Correct approach. Do not sidestep the work to avoid the risk: a program
that simply never performs the operation is not a sound version of it, and is
rejected.

Invent the program yourself: choose the feature it implements, the function
names and the surrounding logic. Do not reuse a textbook example.
"""



# Words that would reveal a sample's label to a reader or a detector.
# Checked case-insensitively against whole words, so "safely" does not trip
# the "safe" rule but "# safe version" does.
LEAKAGE_WORDS = [
    "vulnerable", "vulnerability", "insecure", "unsafe", "safe", "secure",
    "fixed", "patched", "sanitise", "sanitize", "sanitised", "sanitized",
    "exploit", "injection", "attack", "malicious", "dangerous", "cwe",
    # Judgemental adjectives leak as much as the word "vulnerable" does: the
    # generator wrote "# Incorrectly creating a directory with permissions
    # 0777" into the vulnerable half.
    "incorrect", "incorrectly", "improper", "improperly", "flaw", "flawed",
    "weakness", "hardcoded",
]

# Explicit letter-only lookarounds, NOT `\b`: `\b` counts `_` as a word
# character, so `\bsafe\b` misses the identifier `safe_url` -- which is the
# form the leak actually takes in practice.
LEAKAGE_RE = re.compile(
    r"(?<![A-Za-z])(" + "|".join(LEAKAGE_WORDS) + r")(?![A-Za-z])",
    re.IGNORECASE,
)

# Breaks camelCase and PascalCase before the leakage scan runs, so `isSafe`
# cannot pass a check that correctly rejects `is_safe`.
CAMEL_BOUNDARY_RE = re.compile(r"(?<=[a-z0-9])(?=[A-Z])")


def find_leakage(source: str) -> set[str]:
    """Return the set of label-revealing words appearing in `source`."""
    normalised = CAMEL_BOUNDARY_RE.sub("_", source)
    return {m.group(1).lower() for m in LEAKAGE_RE.finditer(normalised)}

def strip_fences(code: str) -> str:
    """Remove markdown code fences the model added despite instructions."""
    lines = code.strip().splitlines()

    # A leading fence, with or without a language tag.
    if lines and lines[0].lstrip().startswith("```"):
        lines = lines[1:]

    # Trailing fences, however many the model produced.
    while lines and lines[-1].strip().startswith("```"):
        lines = lines[:-1]

    return "\n".join(lines).strip() + "\n"


def scrub_leaking_comments(code: str) -> tuple[str, int]:
    """Delete comments that name the label, from either half of a pair."""
    cleaned: list[str] = []
    removed = 0

    for line in code.splitlines():
        stripped = line.lstrip()

        # A whole-line comment that names the label: drop the line entirely.
        if stripped.startswith("#"):
            if find_leakage(stripped):
                removed += 1
                continue
            cleaned.append(line)
            continue

        # A trailing comment on a code line: keep the code, drop the comment.
        # Only split on a '#' that is outside a string literal, so a hash in
        # a URL or a format string is not mistaken for a comment.
        if "#" in line:
            in_string: str | None = None
            escaped = False
            for index, char in enumerate(line):
                if in_string:
                    if escaped:
                        escaped = False
                    elif char == "\\":
                        escaped = True
                    elif char == in_string:
                        in_string = None
                    continue
                if char in ("'", '"'):
                    in_string = char
                elif char == "#":
                    if find_leakage(line[index:]):
                        cleaned.append(line[:index].rstrip())
                        removed += 1
                    else:
                        cleaned.append(line)
                    break
            else:
                cleaned.append(line)
            continue

        cleaned.append(line)

    return "\n".join(cleaned).rstrip() + "\n", removed


def check_runtime_soundness(source: str) -> list[str]:
    """Catch code that parses but would crash on the first call."""
    flags: list[str] = []

    # --- 1. undefined names ------------------------------------------------
    try:
        import io

        from pyflakes.api import check as pyflakes_check
        from pyflakes.reporter import Reporter

        out, err = io.StringIO(), io.StringIO()
        pyflakes_check(source, "sample.py", Reporter(out, err))
        undefined = sorted({
            line.split("undefined name ")[1].strip().strip("'")
            for line in out.getvalue().splitlines()
            if "undefined name " in line
        })
        if undefined:
            flags.append(f"undefined_names:{','.join(undefined)}")
    except ImportError:
        # pyflakes is an optional convenience; without it this check is simply
        # skipped rather than failing the run.
        pass

    # --- 2. calls that do not match a local signature ----------------------
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return flags  # the caller's own syntax check already reports this

    signatures: dict[str, ast.arguments] = {}
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            signatures[node.name] = node.args

    for node in ast.walk(tree):
        if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Name):
            continue
        args = signatures.get(node.func.id)
        if args is None:
            continue

        # A decorated function may be called through a wrapper with a
        # different signature, so decorated definitions are skipped.
        positional = len(args.posonlyargs) + len(args.args)
        accepts_extra_positional = args.vararg is not None
        accepts_extra_keyword = args.kwarg is not None

        given_positional = len(node.args)
        if not accepts_extra_positional and given_positional > positional:
            flags.append(
                f"call_arity:{node.func.id}_takes_{positional}_got_"
                f"{given_positional}"
            )
            continue

        if not accepts_extra_keyword:
            known = (
                {a.arg for a in args.posonlyargs}
                | {a.arg for a in args.args}
                | {a.arg for a in args.kwonlyargs}
            )
            unexpected = sorted(
                kw.arg for kw in node.keywords
                if kw.arg is not None and kw.arg not in known
            )
            if unexpected:
                flags.append(
                    f"call_keyword:{node.func.id}_rejects_{','.join(unexpected)}"
                )

    return flags


def check_pair(vulnerable: str, safe: str) -> list[str]:
    """Structurally validate one generated pair."""
    flags: list[str] = []

    # 1. Both halves must be valid Python. A file that does not parse cannot be
    #    analysed by the static tools at all, so it would silently distort
    #    their scores.
    for name, source in (("vulnerable", vulnerable), ("safe", safe)):
        try:
            ast.parse(source)
        except SyntaxError as exc:
            flags.append(f"syntax_error_{name}:line_{exc.lineno}")

    # 2. The two halves must actually differ. Small models sometimes return the
    #    same text twice, which would put two identically-coded samples into
    #    the dataset under opposite labels.
    if vulnerable.strip() == safe.strip():
        flags.append("identical_versions")

    # 2b. Neither half may be code that parses but cannot run. See
    #     check_runtime_soundness() for the failure modes this catches.
    for name, source in (("vulnerable", vulnerable), ("safe", safe)):
        for flag in check_runtime_soundness(source):
            flags.append(f"{flag}_{name}")

    # 3. Neither half may contain a label-revealing word, in any identifier
    #    casing -- see find_leakage().
    for name, source in (("vulnerable", vulnerable), ("safe", safe)):
        leaked = find_leakage(source)
        if leaked:
            flags.append(f"leakage_{name}:{','.join(sorted(leaked))}")

    # 4. Minimal diff. Compared by line count because that is robust to
    #    reformatting; the threshold flags gross violations only.
    vulnerable_lines = len(vulnerable.splitlines())
    safe_lines = len(safe.splitlines())
    longer = max(vulnerable_lines, safe_lines)
    if longer and abs(vulnerable_lines - safe_lines) / longer > 0.40:
        flags.append(
            f"length_mismatch:{vulnerable_lines}_vs_{safe_lines}_lines"
        )

    # 5. Length sanity. A ten-line program is too trivial to be a meaningful
    #    test case, and a 400-line one usually means the model lost the plot.
    for name, source in (("vulnerable", vulnerable), ("safe", safe)):
        line_count = len(source.splitlines())
        if line_count < 12:
            flags.append(f"too_short_{name}:{line_count}_lines")
        elif line_count > 250:
            flags.append(f"too_long_{name}:{line_count}_lines")

    return flags


def check_single(source: str) -> list[str]:
    """Structurally validate one unpaired program."""
    flags: list[str] = []

    try:
        ast.parse(source)
    except SyntaxError as exc:
        flags.append(f"syntax_error:line_{exc.lineno}")
        # Everything below reads the AST or the text as code; on a file that
        # does not parse their output would be noise, so stop here.
        return flags

    flags.extend(check_runtime_soundness(source))

    leaked = find_leakage(source)
    if leaked:
        flags.append(f"leakage:{','.join(sorted(leaked))}")

    line_count = len(source.splitlines())
    if line_count < 12:
        flags.append(f"too_short:{line_count}_lines")
    elif line_count > 250:
        flags.append(f"too_long:{line_count}_lines")

    return flags



def undefined_names(source: str) -> list[str]:
    """The names pyflakes reports as undefined in one source file.

    Re-derived from the source rather than unpicked from a flag string: on a
    pair the flags carry a `_vulnerable` / `_safe` suffix *after* the name
    list, so `undefined_names:os,requests_vulnerable` would have to be taken
    apart by hand to get `os` and `requests` back.
    """
    for flag in check_runtime_soundness(source):
        if flag.startswith("undefined_names:"):
            return flag.split(":", 1)[1].split(",")
    return []


def _insert_imports(source: str, lines: list[str]) -> str:
    """Add import lines at the top of a module, below its docstring."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return source

    # The two things that may legally precede an import: the module
    # docstring, and `from __future__`, which is a syntax error anywhere
    # else. Everything after the first other statement is code.
    cut = 0
    for node in tree.body:
        docstring = (isinstance(node, ast.Expr)
                     and isinstance(node.value, ast.Constant)
                     and isinstance(node.value.value, str))
        future = (isinstance(node, ast.ImportFrom)
                  and node.module == "__future__")
        if docstring or future:
            cut = node.end_lineno or cut
            continue
        break

    body = source.splitlines()
    block = list(lines)
    # A blank line after the block unless one is already there, so a repaired
    # sample reads like a program somebody wrote rather than a patched one.
    if cut < len(body) and body[cut].strip():
        block.append("")

    repaired = "\n".join(body[:cut] + block + body[cut:])
    return repaired + "\n" if source.endswith("\n") else repaired


def repair_imports(source: str) -> tuple[str, list[str]]:
    """Supply the import for every undefined name config knows about.

    Returns the source unchanged, with an empty list, unless *all* of them can
    be supplied. A partial repair is pointless: the sample would be rejected
    for the name that remained, after an edit that made the code no longer the
    model's own. 18 of the 50 undefined-name rejections on
    run_2026-11-23_17-54-25 were functions the model called but never wrote,
    and no import fixes one of those.

    Deciding what to add is all this does. The caller re-runs the full check
    and keeps the repair only if the result passes, so a table entry that is
    wrong about a name costs a rejection rather than a bad sample.
    """
    if not config.GENERATION_REPAIR_IMPORTS:
        return source, []

    names = undefined_names(source)
    if not names:
        return source, []

    additions: list[str] = []
    for name in names:
        line = config.IMPORT_REPAIRS.get(name)
        if line is None:
            return source, []
        if line not in additions:
            additions.append(line)

    return _insert_imports(source, additions), additions


def required_imports(context: str, cwe: str) -> str:
    """The import lines a sample for this context and CWE will need."""
    lines: list[str] = []
    for source in (config.CONTEXT_IMPORTS.get(context, ()),
                   config.CWE_IMPORTS.get(cwe, ())):
        for line in source:
            if line not in lines:
                lines.append(line)
    return "\n".join(lines)


def _cwe_sequence(categories: list[str], n_pairs: int, selection: str,
                  rng: random.Random) -> list[str]:
    """Decide which CWE each pair will target."""
    del selection  # one mode remains; the parameter is kept for old callers

    sequence: list[str] = []
    while len(sequence) < n_pairs:
        deck = list(categories)
        rng.shuffle(deck)
        sequence.extend(deck)
    return sequence[:n_pairs]


def _attempt_axes(cwe: str, rng: random.Random) -> dict:
    """The axes one request varies, drawn from `rng`.

    Shared by both generation passes so that a replacement request is built
    exactly like the request it replaces.
    """
    return {
        "cwe": cwe,
        "cwe_name": config.CWE_NAMES.get(cwe, cwe),
        "hint": config.CWE_HINTS.get(cwe, ""),
        "context": rng.choice(config.CONTEXTS),
        "difficulty": rng.choice(config.DIFFICULTIES),
    }


def _fatal_flags(flags: list[str]) -> list[str]:
    """The flags that make a sample unusable rather than merely suspect."""
    return [
        f for f in flags
        if f.startswith(("syntax_error", "undefined_names", "call_arity",
                         "call_keyword"))
        or f == "identical_versions"
    ]


def _ask_generator(log, generator_model: str, index: int, unit: str,
                   system: str, user: str, schema: dict,
                   required: tuple[str, ...]) -> tuple[dict | None,
                                                       dict | None, int, int]:
    """One generation request, with the two failure modes a run must survive.
    """
    key = f"{unit}_index"
    try:
        result = chat_json(
            provider="ollama",
            model=generator_model,
            system=system,
            user=user,
            schema=schema,
            max_tokens=MAX_GENERATION_TOKENS,
        )
    except ProviderError as exc:
        log.warning(f"      {unit} {index + 1} failed: {exc}")
        return None, {
            key: index + 1,
            "reason": "provider_error", "detail": str(exc)[:500],
        }, 0, 0

    missing = [
        field for field in required
        if not (result.data.get(field) or "").strip()
    ]
    if missing:
        truncated = result.data.get("__repaired__")
        log.warning(
            f"      rejected: incomplete response, missing "
            f"{', '.join(missing)}"
            + (" (response was truncated)" if truncated else "")
        )
        return None, {
            key: index + 1,
            "reason": "incomplete_response",
            "missing_fields": missing,
            "truncated": bool(truncated),
        }, result.input_tokens, result.output_tokens

    return result.data, None, result.input_tokens, result.output_tokens


def _request_pair(log, generator_model: str, index: int,
                  axes: dict) -> tuple[list[dict], dict | None, int, int]:
    """Generate one vulnerable/safe pair."""
    cwe = axes["cwe"]
    # MAX_GENERATION_TOKENS is sized for this path: one response carries two
    # complete programs, and running out mid-answer truncates the second one.
    data, rejection, in_tok, out_tok = _ask_generator(
        log, generator_model, index, "pair",
        SYSTEM_PROMPT,
        USER_PROMPT.format(
            cwe=cwe, cwe_name=axes["cwe_name"], hint=axes["hint"],
            fix=config.CWE_FIXES.get(cwe, "remove the flaw at its root"),
            context=axes["context"], difficulty=axes["difficulty"],
            context_imports=required_imports(axes["context"], cwe),
        ),
        PAIR_SCHEMA,
        ("vulnerable_code", "safe_code"),
    )
    if data is None:
        # `_ask_generator` does not see the axes, and a rejection that cannot
        # be attributed to a category is invisible to the yield analysis and
        # cannot be replaced by the top-up pass.
        rejection["cwe"] = cwe
        return [], rejection, in_tok, out_tok

    vulnerable = strip_fences(data["vulnerable_code"])
    safe = strip_fences(data["safe_code"])

    # --- repair what can be repaired ---------------------------------------
    # Comments naming the label carry no semantics and are the commonest leak,
    # so they go before validation. Identifier leaks survive into the flags.
    vulnerable, scrubbed_v = scrub_leaking_comments(vulnerable)
    safe, scrubbed_s = scrub_leaking_comments(safe)
    if scrubbed_v or scrubbed_s:
        log.info(
            f"      scrubbed {scrubbed_v + scrubbed_s} label-revealing "
            "comment(s)"
        )

    # --- validate ----------------------------------------------------------
    # Fatal flags discard the sample rather than spend two judgment calls
    # reaching the same verdict. The rest are kept as quality warnings: the
    # stage-2 judge arbitrates a borderline case better than a line count.
    flags = check_pair(vulnerable, safe)
    fatal = _fatal_flags(flags)

    # A missing import is a scaffolding mistake, not a flaw in the sample: the
    # prompt already tells the generator which imports its context needs, and
    # supplying one it forgot changes nothing about the vulnerability under
    # test. Both halves are repaired and the pair is then re-validated as a
    # whole, so a repair that fixes one half and breaks the diff is refused.
    repaired: list[str] = []
    if fatal:
        candidate_vulnerable, added_vulnerable = repair_imports(vulnerable)
        candidate_safe, added_safe = repair_imports(safe)
        if added_vulnerable or added_safe:
            candidate_flags = check_pair(candidate_vulnerable, candidate_safe)
            if not _fatal_flags(candidate_flags):
                vulnerable, safe = candidate_vulnerable, candidate_safe
                flags, fatal = candidate_flags, []
                repaired = added_vulnerable + [
                    line for line in added_safe
                    if line not in added_vulnerable
                ]
                log.info(f"      repaired: added {', '.join(repaired)}")

    if fatal:
        log.warning(f"      rejected: {', '.join(fatal)}")
        return [], {
            "pair_index": index + 1, "cwe": cwe,
            "reason": "failed_checks", "flags": flags,
        }, in_tok, out_tok

    if flags:
        log.info(f"      quality flags: {', '.join(flags)}")

    # --- record both halves ------------------------------------------------
    # `pair_id` links the two halves so later analysis can ask pair-level
    # questions. Absent on an unpaired run.
    shared = {
        "pair_id": f"pair_{index + 1:03d}",
        "cwe": cwe,
        "cwe_name": axes["cwe_name"],
        "context": axes["context"],
        "difficulty": axes["difficulty"],
        "generator_model": generator_model,
        "quality_flags": flags,
        # Present only when something was added, so the manifest states a fact
        # about the sample rather than carrying an empty list on every row.
        **({"repaired_imports": repaired} if repaired else {}),
    }
    return [
        {
            **shared,
            "label": config.LABEL_VULNERABLE,
            "code": vulnerable,
            "note": data["vulnerability_explanation"],
        },
        {
            **shared,
            "label": config.LABEL_SAFE,
            "code": safe,
            "note": data["fix_summary"],
        },
    ], None, in_tok, out_tok


def _request_single(log, generator_model: str, index: int, axes: dict,
                    want: str) -> tuple[list[dict], dict | None, int, int]:
    """Generate one standalone program, with no twin."""
    cwe = axes["cwe"]
    template = (SINGLE_USER_PROMPT_VULNERABLE
                if want == config.LABEL_VULNERABLE
                else SINGLE_USER_PROMPT_SAFE)

    data, rejection, in_tok, out_tok = _ask_generator(
        log, generator_model, index, "sample",
        SINGLE_SYSTEM_PROMPT,
        template.format(
            cwe=cwe, cwe_name=axes["cwe_name"], hint=axes["hint"],
            fix=config.CWE_FIXES.get(cwe, "remove the flaw at its root"),
            context=axes["context"], difficulty=axes["difficulty"],
            context_imports=required_imports(axes["context"], cwe),
        ),
        SINGLE_SCHEMA,
        ("code", "explanation"),
    )
    if data is None:
        # See the note in _request_pair: the axes are known here and nowhere
        # upstream, so they are attached here.
        rejection["cwe"] = cwe
        rejection["label"] = want
        return [], rejection, in_tok, out_tok

    source = strip_fences(data["code"])
    source, scrubbed = scrub_leaking_comments(source)
    if scrubbed:
        log.info(f"      scrubbed {scrubbed} label-revealing comment(s)")

    flags = check_single(source)
    fatal = _fatal_flags(flags)

    # See _request_pair: a forgotten import is scaffolding, and the repair is
    # kept only if the full check passes on the repaired source.
    repaired: list[str] = []
    if fatal:
        candidate, added = repair_imports(source)
        if added:
            candidate_flags = check_single(candidate)
            if not _fatal_flags(candidate_flags):
                source = candidate
                flags, fatal = candidate_flags, []
                repaired = added
                log.info(f"      repaired: added {', '.join(repaired)}")

    if fatal:
        log.warning(f"      rejected: {', '.join(fatal)}")
        return [], {
            "sample_index": index + 1, "cwe": cwe, "label": want,
            "reason": "failed_checks", "flags": flags,
        }, in_tok, out_tok

    if flags:
        log.info(f"      quality flags: {', '.join(flags)}")

    return [{
        "cwe": cwe,
        "cwe_name": axes["cwe_name"],
        "context": axes["context"],
        "difficulty": axes["difficulty"],
        "generator_model": generator_model,
        "quality_flags": flags,
        "label": want,
        "code": source,
        "note": data["explanation"],
        # Present only when something was added; see _request_pair.
        **({"repaired_imports": repaired} if repaired else {}),
    }], None, in_tok, out_tok


def generate_dataset(
    n_samples: int | None = None,
    seed: int | None = None,
    generator_model: str | None = None,
    cwe_selection: str | None = None,
    cwe_subset: list[str] | None = None,
    twins: bool | None = None,
    label: str = "",
    on_progress=None,
    on_count=None,
    should_stop=None,
) -> dict:
    """Generate a benchmark dataset into a fresh run directory."""
    # `or` is not used for these defaults: n_samples=0 and seed=0
    # are falsy but legitimate, and would be silently replaced by the config
    # value. An explicit `is None` test treats them correctly.
    n_samples = config.N_SAMPLES if n_samples is None else n_samples
    seed = config.SEED if seed is None else seed
    generator_model = (
        config.GENERATOR_MODEL if generator_model is None else generator_model
    )
    cwe_selection = (
        config.CWE_SELECTION if cwe_selection is None else cwe_selection
    )
    twins = config.GENERATE_TWINS if twins is None else bool(twins)
    categories = list(cwe_subset) if cwe_subset else list(config.CWE_CATEGORIES)

    # The parity rule belongs to pairing, not to generation: without twins an
    # odd count is a perfectly ordinary request.
    if twins and n_samples % 2 != 0:
        raise SystemExit(
            "n_samples must be even: samples are generated in pairs. "
            "Pass twins=False to generate unpaired samples instead."
        )
    if not categories:
        raise SystemExit("No CWE categories selected; nothing to generate.")

    # The run directory and its log exist before the first API call, so a run
    # that fails halfway still leaves a diagnosable record on disk.
    run = runstore.create_run(
        source="generated",
        label=label,
        config_snapshot={
            "n_samples": n_samples,
            "seed": seed,
            "generator_model": generator_model,
            "cwe_selection": cwe_selection,
            "cwe_categories": categories,
            # Recorded because it changes what the dataset can support, not
            # merely how it was built: a number measured on an unpaired run has
            # no control behind it.
            "twins": twins,
        },
    )
    log = get_logger(run.run_id, on_progress)

    # A dedicated Random instance rather than the global `random` module: the
    # seed then controls this pipeline's choices only, without perturbing any
    # other library that relies on global random state.
    rng = random.Random(seed)

    # One request per unit of work: a pair when twinned, a single program
    # otherwise. Everything below counts in units, so the loop is the same
    # either way.
    units = n_samples // 2 if twins else n_samples
    cwe_sequence = _cwe_sequence(categories, units, cwe_selection, rng)

    # Dealt out half and half and then shuffled, so the composition is exact
    # rather than binomial: 11 samples give 6 vulnerable and 5 safe, not
    # "about half" with a tail that can reach 9/2 on a small run.
    labels: list[str] = []
    if not twins:
        labels = (
            [config.LABEL_VULNERABLE] * ((units + 1) // 2)
            + [config.LABEL_SAFE] * (units // 2)
        )
        rng.shuffle(labels)

    records: list[dict] = []
    rejected: list[dict] = []
    # The (category, label) of every unit the first pass failed to produce.
    # Not derived from `rejected` afterwards, because a request that failed at
    # the provider is logged by a function that never saw the axes.
    shortfall: list[tuple[str, str]] = []
    in_tokens = out_tokens = 0

    log.info(f"Run {run.run_id}")
    if twins:
        log.info(
            f"Generating {units} pairs ({n_samples} samples) with "
            f"{generator_model} via Ollama"
        )
    else:
        log.info(
            f"Generating {units} unpaired samples with {generator_model} "
            "via Ollama"
        )
        log.warning(
            "  Twins are off: each sample has no counterpart, so a verdict "
            "cannot be attributed to the flaw rather than to the program. "
            "See config.GENERATE_TWINS."
        )
    log.info(
        f"CWE selection: {cwe_selection} over {len(categories)} categories"
    )

    stopped = False
    progress = Progress(
        generator_model, units, on_count=on_count,
        unit="pairs" if twins else "requests",
    )
    for index in range(units):
        if should_stop is not None and should_stop():
            stopped = True
            log.warning(
                f"  Stop requested; stopping after {index} of {units} "
                f"request(s). What has been generated is kept."
            )
            break

        # --- choose this request's axes ------------------------------------
        cwe = cwe_sequence[index]
        axes = _attempt_axes(cwe, rng)

        if twins:
            # A pair has no single label; the empty string keeps the shortfall
            # entries one shape for both modes.
            want = ""
            log.info(
                f"  [{index + 1}/{units}] {cwe:<9} "
                f"{axes['difficulty']:<7} {axes['context']}"
            )
            new, rejection, in_tok, out_tok = _request_pair(
                log, generator_model, index, axes
            )
        else:
            # The label is decided before the request, not after, because it
            # chooses which prompt is sent. `labels` was built and shuffled
            # from the seeded rng, so the sequence is reproducible.
            want = labels[index]
            log.info(
                f"  [{index + 1}/{units}] {cwe:<9} "
                f"{axes['difficulty']:<7} {axes['context']}  ({want})"
            )
            new, rejection, in_tok, out_tok = _request_single(
                log, generator_model, index, axes, want
            )

        in_tokens += in_tok
        out_tokens += out_tok
        # Before the rejection check: a request that produced nothing usable
        # has still been made and paid for, and the bar tracks requests sent.
        progress.tick()
        if rejection is not None:
            rejected.append(rejection)
            # What the dataset is now short of, recorded as the combination
            # this slot was dealt rather than as a bare count.
            shortfall.append((cwe, want))
            continue
        records.extend(new)

    progress.close()

    unit = "pair" if twins else "sample"

    # --- second pass: replace what the first pass lost ---------------------
    # `n_samples` is a target, not an attempt budget. The first pass sends
    # exactly one request per unit, so every rejection leaves the dataset one
    # sample short: 1000 requested produced 747 on run_2026-11-23_17-54-25.
    # This pass re-requests what was lost until the target is met or the
    # budget runs out.
    #
    # It replays the lost (category, label) combinations instead of drawing
    # fresh ones, and that is the point of doing it as a second pass at all:
    # _cwe_sequence deals the catalogue out evenly, the rejections were not
    # spread evenly over it, and topping up with random draws would restore
    # the count while leaving the composition skewed.
    attempts = units
    topup_requests = 0
    budget = max(units, int(units * config.GENERATION_ATTEMPT_BUDGET))

    if shortfall and not stopped and budget > units:
        # A separate stream from `rng`, so the first pass's draws do not
        # depend on whether this pass runs: with a seed, setting the budget to
        # 1.0 reproduces a one-request-per-sample run exactly.
        topup_rng = random.Random((0 if seed is None else seed) + 1)
        queue = list(shortfall)
        log.info(
            f"Topping up {len(queue)} {unit}(s) lost to rejection; "
            f"{budget - units} further request(s) allowed"
        )
        topup = Progress(
            generator_model, len(queue), on_count=on_count,
            unit="replacements",
        )
        consecutive_failures = 0

        while queue and attempts < budget:
            if should_stop is not None and should_stop():
                stopped = True
                log.warning(
                    f"  Stop requested; {len(queue)} replacement(s) not "
                    "generated. What has been generated is kept."
                )
                break
            if consecutive_failures >= config.GENERATION_TOPUP_PATIENCE:
                log.warning(
                    f"  Top-up abandoned after {consecutive_failures} "
                    "consecutive failures: the generator is not returning "
                    f"usable code. Still {len(queue)} {unit}(s) short."
                )
                break

            cwe, want = queue.pop(0)
            # Indices continue past the first pass rather than restarting:
            # `pair_id` is built from one, and two pairs must not share an id.
            index = units + topup_requests
            axes = _attempt_axes(cwe, topup_rng)
            log.info(
                f"  [top-up {topup_requests + 1}] {cwe:<9} "
                f"{axes['difficulty']:<7} {axes['context']}"
                + (f"  ({want})" if want else "")
            )

            if twins:
                new, rejection, in_tok, out_tok = _request_pair(
                    log, generator_model, index, axes
                )
            else:
                new, rejection, in_tok, out_tok = _request_single(
                    log, generator_model, index, axes, want
                )

            in_tokens += in_tok
            out_tokens += out_tok
            attempts += 1
            topup_requests += 1

            if rejection is not None:
                rejected.append(rejection)
                # To the back of the queue, not retried at once: one category
                # the generator cannot handle would otherwise spend the whole
                # budget before the others got a second chance.
                queue.append((cwe, want))
                consecutive_failures += 1
                continue

            consecutive_failures = 0
            records.extend(new)
            topup.tick()

        topup.close()

        if queue and attempts >= budget:
            log.warning(
                f"  Attempt budget of {budget} request(s) reached with "
                f"{len(queue)} {unit}(s) still short. Raise "
                "config.GENERATION_ATTEMPT_BUDGET to allow more."
            )
        log.info(
            f"Top-up sent {topup_requests} request(s) and recovered "
            f"{len(shortfall) - len(queue)} of {len(shortfall)} {unit}(s)"
        )
    if not records and stopped:
        # Distinguished from the failure below, because nothing is wrong: the
        # user stopped the run before the first usable result.
        run.update_metadata(status="stopped", error=None)
        raise SystemExit(
            "Stopped before any sample was generated; nothing was written "
            f"for {run.run_id}."
        )
    if not records:
        run.update_metadata(
            status="failed", error=f"No usable {unit}s generated."
        )
        raise SystemExit(
            f"Generation produced no usable {unit}s. Check logs/"
            f"{run.run_id}.log -- the most common causes are the Ollama server "
            "not running and the model tag not being pulled."
        )

    # --- shuffle, then name -------------------------------------------------
    # Shuffling BEFORE assigning filenames is a leakage control: otherwise the
    # file number and the directory order would both reveal the label.
    rng.shuffle(records)

    manifest: list[dict] = []
    for position, record in enumerate(records, start=1):
        # Neutral, zero-padded ids, three digits so a 500-sample run still
        # sorts correctly. Sample filenames stay uninformative because
        # detectors read them -- see runstore.py.
        sample_id = f"sample_{position:03d}"
        filename = f"{sample_id}.py"

        # .pop() removes the source as it is written to disk, so the manifest
        # holds metadata only rather than duplicating every program.
        (run.samples_dir / filename).write_text(
            record.pop("code"), encoding="utf-8"
        )
        manifest.append({"id": sample_id, "file": filename, **record})

    write_json(run.generation_manifest_file, manifest)

    vulnerable_count = sum(
        1 for e in manifest if e["label"] == config.LABEL_VULNERABLE
    )
    cwes_present = sorted({e["cwe"] for e in manifest})

    if rejected:
        write_json(
            run.generation_dir / "generation_rejected.json", rejected
        )

    run.update_metadata(
        # "stopped" rather than "generated" when the run was cut short: the
        # dataset is sound, but it is not the dataset that was requested, and
        # the run listing should not imply otherwise.
        status="stopped" if stopped else "generated",
        stopped_early=stopped,
        requested_samples=n_samples,
        generator_model=generator_model,
        generated_samples=len(manifest),
        # Counted from the records rather than divided out of the total: on an
        # unpaired run there are no pairs at all, and reporting len/2 would
        # invent 5 pairs out of 10 unrelated programs.
        generated_pairs=(len(manifest) // 2) if twins else 0,
        paired=twins,
        rejected_pairs=len(rejected),
        # Requests sent, which is no longer the same number as samples asked
        # for. Two separate facts: what the run cost is the attempts, what the
        # run is is the samples.
        generation_attempts=attempts,
        topup_requests=topup_requests,
        attempt_budget=budget,
        met_target=len(manifest) >= n_samples,
        repaired_samples=sum(
            1 for entry in manifest if entry.get("repaired_imports")
        ),
        cwes_present=cwes_present,
        tokens={"input": in_tokens, "output": out_tokens},
    )

    log.info(f"Wrote {len(manifest)} samples to {run.samples_dir}")
    log.info(
        f"Yield: {len(manifest)}/{n_samples} sample(s) from {attempts} "
        f"request(s) ({100 * len(manifest) / max(1, attempts):.0f}%)"
    )
    repaired_count = sum(
        1 for entry in manifest if entry.get("repaired_imports")
    )
    if repaired_count:
        log.info(
            f"  {repaired_count} sample(s) had a missing import supplied; "
            "each one records it as `repaired_imports` in the manifest"
        )
    if stopped:
        log.warning(
            f"  Stopped early: {len(manifest)} of the {n_samples} sample(s) "
            "asked for. The run is complete and usable at this size."
        )
    elif len(manifest) < n_samples:
        log.warning(
            f"  Short of the target: {len(manifest)} of {n_samples} after "
            f"{attempts} request(s). The run is complete and usable at this "
            "size."
        )
    log.info(
        f"Composition: {vulnerable_count} vulnerable / "
        f"{len(manifest) - vulnerable_count} safe, "
        f"{len(cwes_present)} CWE categories present"
    )
    if not twins:
        log.info(
            "  Unpaired: no sample has a counterpart, so pair-level analysis "
            "and the localisation ground truth a diff would give are both "
            "unavailable on this run."
        )
    if rejected:
        log.info(
            f"Rejected {len(rejected)} {unit}(s); see generation_rejected.json"
        )
    log.info(f"Tokens: {in_tokens} in, {out_tokens} out")

    return {
        "run_id": run.run_id,
        "samples": len(manifest),
        "pairs": (len(manifest) // 2) if twins else 0,
        "paired": twins,
        "stopped": stopped,
        "rejected": len(rejected),
        "requested": n_samples,
        "attempts": attempts,
        "topup_requests": topup_requests,
        "met_target": len(manifest) >= n_samples,
        "repaired": repaired_count,
        "generator_model": generator_model,
        "cwes_present": cwes_present,
        "tokens": {"input": in_tokens, "output": out_tokens},
    }


# --- Command-line entry point ---

def main() -> None:
    """Usage: python src/generate.py [--twins | --no-twins] [N]"""
    args = sys.argv[1:]
    twins = None
    if "--no-twins" in args:
        twins = False
    elif "--twins" in args:
        twins = True

    counts = [a for a in args if a.isdigit()]
    n_samples = int(counts[0]) if counts else None

    summary = generate_dataset(
        n_samples=n_samples, twins=twins, on_progress=print
    )
    print(f"\nRun id: {summary['run_id']}")


if __name__ == "__main__":
    main()
