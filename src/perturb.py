"""Semantics-preserving perturbation of benchmark samples -- robustness testing.

Rewrites samples in ways that cannot change behaviour -- renaming locals,
splitting string literals, reordering independent statements -- and emits a new
run rather than editing one in place, so the original numbers stay comparable.
A verdict that flips was keying on surface form.
"""

from __future__ import annotations

import ast
import io
import random
import re
import tokenize
from pathlib import Path

import config
import runstore
from common import get_logger, write_json

# Python builtins and common module names must never be renamed: rebinding
# `len` or `os` changes behaviour, and renaming an imported module breaks the
# import that defines it.
_PROTECTED_NAMES = frozenset(dir(__builtins__) if isinstance(__builtins__, dict)
                             else dir(__builtins__)) | {
    "self", "cls", "__name__", "__main__", "__file__", "__doc__",
}


# --- Carrying comments through the rewrite ---
#
# Python's AST does not record comments, so `ast.unparse` drops every one of
# them. That made comment removal a SEVENTH, undeclared perturbation: a
# detector that reads comments -- which is to say every LLM -- saw a second
# change nobody asked for, and a flipped verdict could not be attributed to
# the transformation that was supposed to cause it.
#
# Rather than rewrite the six transformers against a concrete-syntax-tree
# library, each comment is swapped for a marker string-expression statement
# before parsing and swapped back after unparsing. The transformers never see
# a comment and need no knowledge of this; the only thing they must respect is
# that a marker is not a string to obfuscate, which `_protected_strings`
# below enforces.
_MARKER_PREFIX = "\x00CMT"
_MARKER = _MARKER_PREFIX + "{index}\x00"

# `ast.unparse` escapes the NUL bytes, and picks TRIPLE quotes when a marker
# lands where a docstring would go -- so both spellings and both quote widths
# have to be matched, or the comment is silently lost. The docstring position
# is harmless: the marker only occupies it in the intermediate tree, and the
# emitted source carries a comment there, not a string.
_MARKER_LINE_RE = re.compile(
    r"""^(\s*)('{3}|"{3}|'|")(?:\\x00CMT|\x00CMT)(\d+)(?:\\x00|\x00)\2\s*$"""
)


def _hide_comments(source: str) -> tuple[str, list[str], int]:
    """Swap every comment for a marker statement.

    Returns the rewritten source, the comment texts indexed by marker, and how
    many trailing comments had to be lifted onto a line of their own.
    """
    lines = source.splitlines()
    found: list[tuple[int, int, str, bool]] = []
    try:
        for token in tokenize.generate_tokens(io.StringIO(source).readline):
            if token.type == tokenize.COMMENT:
                row, col = token.start
                own_line = not lines[row - 1][:col].strip()
                found.append((row, col, token.string, own_line))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        # Unparseable source is the caller's problem, not this helper's: hand
        # it back untouched and let the normal parse gate report it.
        return source, [], 0

    texts: list[str] = [""] * len(found)
    lifted = 0
    # Applied back to front so an earlier edit cannot shift a later row.
    for index in range(len(found) - 1, -1, -1):
        row, col, text, own_line = found[index]
        texts[index] = text
        marker = repr(_MARKER.format(index=index))
        line = lines[row - 1]
        if own_line:
            lines[row - 1] = f"{line[:col]}{marker}"
        else:
            # A trailing comment cannot stay on its code line once it becomes
            # a statement, so it moves to the line directly above. The comment
            # survives; its column does not.
            lifted += 1
            indent = line[: len(line) - len(line.lstrip())]
            lines[row - 1] = line[:col].rstrip()
            lines.insert(row - 1, f"{indent}{marker}")

    return "\n".join(lines), texts, lifted


def _restore_comments(rewritten: str, texts: list[str]) -> tuple[str, int]:
    """Turn marker statements back into the comments they stand for."""
    if not texts:
        return rewritten, 0
    out: list[str] = []
    restored = 0
    for line in rewritten.splitlines():
        match = _MARKER_LINE_RE.match(line)
        if match:
            indent, _, index = match.groups()
            position = int(index)
            if 0 <= position < len(texts):
                out.append(f"{indent}{texts[position]}")
                restored += 1
                continue
        out.append(line)
    return "\n".join(out), restored


def _marker_constant_ids(tree: ast.AST) -> set[int]:
    """Constant nodes holding a marker, which must stay literal."""
    return {
        id(node) for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
        and node.value.startswith(_MARKER_PREFIX)
    }


# --- Transformation 1 -- identifier renaming ---

class _LocalNameCollector(ast.NodeVisitor):
    """Collect names that are safe to rename: locals bound inside functions."""

    def __init__(self) -> None:
        self.candidates: set[str] = set()
        self._depth = 0

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self._depth += 1
        self.generic_visit(node)
        self._depth -= 1

    visit_AsyncFunctionDef = visit_FunctionDef

    def visit_Name(self, node: ast.Name) -> None:
        if (self._depth > 0 and isinstance(node.ctx, ast.Store)
                and node.id not in _PROTECTED_NAMES
                and not node.id.startswith("__")):
            self.candidates.add(node.id)
        self.generic_visit(node)


class _Renamer(ast.NodeTransformer):
    """Apply a name mapping to every Name node, leaving attributes alone."""

    def __init__(self, mapping: dict[str, str]) -> None:
        self.mapping = mapping

    def visit_Name(self, node: ast.Name) -> ast.Name:
        if node.id in self.mapping:
            node.id = self.mapping[node.id]
        return node


def rename_identifiers(tree: ast.AST, rng: random.Random) -> bool:
    """Rename local variables to neutral names. Returns True if anything changed.
    """
    collector = _LocalNameCollector()
    collector.visit(tree)

    # Parameters are bound by the caller, so renaming them can break keyword
    # calls. Collect and exclude them.
    params: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            args = node.args
            for arg in (args.posonlyargs + args.args + args.kwonlyargs
                        + ([args.vararg] if args.vararg else [])
                        + ([args.kwarg] if args.kwarg else [])):
                params.add(arg.arg)

    # Names bound at module level, or by an import, are visible outside any
    # single function and are left alone for the same reason as parameters.
    module_level: set[str] = set()
    for node in tree.body if isinstance(tree, ast.Module) else []:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                module_level.add((alias.asname or alias.name).split(".")[0])
        elif isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    module_level.add(target.id)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef,
                               ast.ClassDef)):
            module_level.add(node.name)

    renameable = sorted(collector.candidates - params - module_level)
    if not renameable:
        return False

    rng.shuffle(renameable)
    mapping = {
        name: f"var_{chr(ord('a') + index % 26)}{index // 26 or ''}"
        for index, name in enumerate(renameable)
    }
    # A generated name that already exists in the file would merge two
    # distinct variables into one, which is the one way this transformation
    # could change behaviour.
    existing = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
    mapping = {k: v for k, v in mapping.items() if v not in existing}
    if not mapping:
        return False

    _Renamer(mapping).visit(tree)
    return True


# --- Transformations 2 and 3 -- string literal rewriting ---

def _protected_strings(tree: ast.AST) -> set[int]:
    """Ids of Constant nodes that must stay literal string constants."""
    # Comment markers first: splitting or ASCII-encoding one destroys the
    # marker, and the comment it stands for is then dropped on the way out.
    found: set[int] = _marker_constant_ids(tree)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef,
                             ast.AsyncFunctionDef, ast.ClassDef)):
            body = getattr(node, "body", [])
            if (body and isinstance(body[0], ast.Expr)
                    and isinstance(body[0].value, ast.Constant)
                    and isinstance(body[0].value.value, str)):
                found.add(id(body[0].value))
        elif isinstance(node, ast.JoinedStr):
            for part in ast.walk(node):
                if isinstance(part, ast.Constant):
                    found.add(id(part))
    return found


class _StringSplitter(ast.NodeTransformer):
    """Split string literals into concatenations of two halves."""

    def __init__(self, skip: set[int], rng: random.Random) -> None:
        self.skip = skip
        self.rng = rng
        self.changed = False

    def visit_Constant(self, node: ast.Constant) -> ast.AST:
        if (not isinstance(node.value, str) or id(node) in self.skip
                or len(node.value) < 4):
            return node
        cut = self.rng.randint(2, len(node.value) - 2)
        self.changed = True
        return ast.BinOp(
            left=ast.Constant(value=node.value[:cut]),
            op=ast.Add(),
            right=ast.Constant(value=node.value[cut:]),
        )


class _AsciiEncoder(ast.NodeTransformer):
    """Rewrite a short string literal as a join of chr() calls."""

    def __init__(self, skip: set[int], rng: random.Random,
                 max_length: int = 12) -> None:
        self.skip = skip
        self.rng = rng
        self.max_length = max_length
        self.changed = False

    def visit_Constant(self, node: ast.Constant) -> ast.AST:
        if (not isinstance(node.value, str) or id(node) in self.skip
                or not node.value or len(node.value) > self.max_length
                or not node.value.isascii()):
            return node
        # Only some literals, or every string in the file becomes unreadable
        # and the result stops resembling plausible source code.
        if self.rng.random() > 0.5:
            return node
        self.changed = True
        return ast.Call(
            func=ast.Attribute(
                value=ast.Constant(value=""), attr="join", ctx=ast.Load()
            ),
            args=[ast.List(
                elts=[
                    ast.Call(
                        func=ast.Name(id="chr", ctx=ast.Load()),
                        args=[ast.Constant(value=ord(ch))],
                        keywords=[],
                    )
                    for ch in node.value
                ],
                ctx=ast.Load(),
            )],
            keywords=[],
        )


def obfuscate_strings(tree: ast.AST, rng: random.Random) -> bool:
    """Split string literals into concatenated halves."""
    transformer = _StringSplitter(_protected_strings(tree), rng)
    transformer.visit(tree)
    return transformer.changed


def encode_ascii(tree: ast.AST, rng: random.Random) -> bool:
    """Rewrite short string literals as chr() sequences."""
    transformer = _AsciiEncoder(_protected_strings(tree), rng)
    transformer.visit(tree)
    return transformer.changed


# --- Transformation 4 -- logic refactoring ---

class _LogicRefactorer(ast.NodeTransformer):
    """Rewrite conditions into equivalent forms."""

    def __init__(self) -> None:
        self.changed = False

    def visit_Compare(self, node: ast.Compare) -> ast.AST:
        self.generic_visit(node)
        if (len(node.ops) == 1 and isinstance(node.left, ast.Call)
                and isinstance(node.left.func, ast.Attribute)
                and node.left.func.attr == "find"
                and len(node.left.args) == 1):
            comparator = node.comparators[0]
            is_minus_one = (
                isinstance(comparator, ast.UnaryOp)
                and isinstance(comparator.op, ast.USub)
                and isinstance(comparator.operand, ast.Constant)
                and comparator.operand.value == 1
            )
            if is_minus_one and isinstance(node.ops[0], (ast.NotEq, ast.Eq)):
                self.changed = True
                operator = (ast.In() if isinstance(node.ops[0], ast.NotEq)
                            else ast.NotIn())
                return ast.Compare(
                    left=node.left.args[0],
                    ops=[operator],
                    comparators=[node.left.func.value],
                )
        return node

    def visit_UnaryOp(self, node: ast.UnaryOp) -> ast.AST:
        self.generic_visit(node)
        if (isinstance(node.op, ast.Not)
                and isinstance(node.operand, ast.Compare)
                and len(node.operand.ops) == 1
                and isinstance(node.operand.ops[0], ast.Eq)):
            self.changed = True
            return ast.Compare(
                left=node.operand.left,
                ops=[ast.NotEq()],
                comparators=node.operand.comparators,
            )
        return node


def refactor_logic(tree: ast.AST, rng: random.Random) -> bool:
    """Rewrite conditions into equivalent forms."""
    transformer = _LogicRefactorer()
    transformer.visit(tree)
    return transformer.changed


# --- Transformations 5 and 6 -- inserted statements ---

def _insert_into_functions(tree: ast.AST, rng: random.Random,
                           make_statement) -> bool:
    """Insert a generated statement at a random point in each function body."""
    changed = False
    for index, node in enumerate(
        n for n in ast.walk(tree)
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
    ):
        body = node.body
        if not body:
            continue
        first = 1 if (isinstance(body[0], ast.Expr)
                      and isinstance(body[0].value, ast.Constant)
                      and isinstance(body[0].value.value, str)) else 0
        # Insert before a statement rather than after the last one, so the
        # insertion can never land after a `return` where it is unreachable
        # and pyflakes would flag it.
        position = rng.randint(first, max(first, len(body) - 1))
        body.insert(position, make_statement(index))
        changed = True
    return changed


def insert_noops(tree: ast.AST, rng: random.Random) -> bool:
    """Insert semantically neutral assignments, e.g. `noop_0 = None`."""
    return _insert_into_functions(
        tree, rng,
        lambda i: ast.Assign(
            targets=[ast.Name(id=f"noop_{i}", ctx=ast.Store())],
            value=ast.Constant(value=None),
        ),
    )


def insert_dummy_computations(tree: ast.AST, rng: random.Random) -> bool:
    """Insert irrelevant arithmetic, e.g. `calc_0 = 7 * 3 + 1`."""
    return _insert_into_functions(
        tree, rng,
        lambda i: ast.Assign(
            targets=[ast.Name(id=f"calc_{i}", ctx=ast.Store())],
            value=ast.BinOp(
                left=ast.Constant(value=rng.randint(2, 20)),
                op=ast.Mult(),
                right=ast.Constant(value=rng.randint(2, 20)),
            ),
        ),
    )


# The registry, in the order the paper lists them. The keys are what the web
# interface sends and what the run metadata records.
PERTURBATIONS = {
    "rename_identifiers": rename_identifiers,
    "obfuscate_strings": obfuscate_strings,
    "encode_ascii": encode_ascii,
    "refactor_logic": refactor_logic,
    "insert_noops": insert_noops,
    "insert_dummy_computations": insert_dummy_computations,
}

PERTURBATION_LABELS = {
    "rename_identifiers": "Identifier renaming",
    "obfuscate_strings": "String obfuscation",
    "encode_ascii": "ASCII encoding",
    "refactor_logic": "Logic refactoring",
    "insert_noops": "No-op insertion",
    "insert_dummy_computations": "Dummy computations",
}

DEFAULT_PERTURBATIONS = list(PERTURBATIONS)


# --- Applying them to one program ---

def perturb_source(source: str, kinds: list[str],
                   rng: random.Random
                   ) -> tuple[str, list[str], list[str], dict]:
    """Rewrite one program, preserving what it does.

    Returns the rewritten source, the transformations that applied, the
    reasons it was left alone, and what became of its comments.
    """
    # Import here rather than at module scope: generate.py pulls in the
    # provider stack, and the web layer imports this module just to render the
    # checkbox labels.
    from generate import check_runtime_soundness

    # Comments become marker statements here and come back at the end, so the
    # transformations below operate on a tree that has no comments in it and
    # the emitted source still has all of them.
    marked, comments, lifted = _hide_comments(source)

    try:
        tree = ast.parse(marked)
    except SyntaxError as exc:
        return source, [], [f"original_does_not_parse:{exc.lineno}"], {}

    baseline = set(check_runtime_soundness(source))

    applied: list[str] = []
    for kind in kinds:
        function = PERTURBATIONS.get(kind)
        if function is None:
            continue
        try:
            if function(tree, rng):
                applied.append(kind)
        except Exception as exc:  # noqa: BLE001 - one bad rewrite, not a dead run
            return source, [], [f"{kind}_raised:{type(exc).__name__}"], {}

    if not applied:
        return source, [], ["no_transformation_applied"], {}

    ast.fix_missing_locations(tree)
    try:
        rewritten = ast.unparse(tree)
    except Exception as exc:  # noqa: BLE001
        return source, [], [f"unparse_failed:{type(exc).__name__}"], {}

    # Comments go back in BEFORE the gates, so both gates judge the text that
    # will actually be written to disk rather than an intermediate form.
    rewritten, restored = _restore_comments(rewritten, comments)
    if restored != len(comments):
        # Never silent: losing a comment here would reintroduce exactly the
        # undeclared seventh perturbation this machinery exists to prevent.
        return source, [], [
            f"comments_lost:{len(comments) - restored}of{len(comments)}"
        ], {}

    # Gate 1: it must still parse.
    try:
        ast.parse(rewritten)
    except SyntaxError as exc:
        return source, [], [f"result_does_not_parse:{exc.lineno}"], {}

    # Gate 2: it must be no less runnable than the original. Comparing against
    # the baseline rather than requiring zero flags matters -- some generated
    # samples already carry a flag, and the perturbation must not be blamed
    # for a problem it did not introduce.
    introduced = sorted(set(check_runtime_soundness(rewritten)) - baseline)
    if introduced:
        return source, [], [f"soundness_regressed:{','.join(introduced)}"], {}

    # Reported, not merely done: the write-up has to be able to state that the
    # noisy copy kept its comments, and lifting is the one way this rewrite
    # does move a comment, so it is surfaced rather than glossed over.
    return rewritten, applied, [], {
        "comments_preserved": restored,
        "comments_lifted": lifted,
    }


# --- Applying them to a whole run ---

def perturb_run(source_run_id: str, kinds: list[str] | None = None,
                seed: int | None = None, label: str = "",
                on_progress=None) -> dict:
    """Create a new run holding perturbed copies of another run's samples."""
    kinds = [k for k in (kinds or DEFAULT_PERTURBATIONS) if k in PERTURBATIONS]
    if not kinds:
        kinds = list(DEFAULT_PERTURBATIONS)

    source_run = runstore.load_run(source_run_id)
    # Prefer the judged manifest: perturbing samples the judges already
    # rejected would waste effort on programs that are leaving anyway.
    manifest = (source_run.read_verified_manifest()
                or source_run.read_generation_manifest())
    if not manifest:
        raise SystemExit(
            f"Run {source_run_id} has no samples to perturb."
        )

    seed = config.SEED if seed is None else seed
    rng = random.Random(seed)

    # One generation on from whatever the source run was, so perturbing an
    # original gives v2.0 and perturbing that gives v3.0. The chain is then
    # readable straight off the run id, which is what the suffix is for.
    source_version = int(source_run.metadata().get("version", 1) or 1)
    version = source_version + 1

    new_run = runstore.create_run(
        source="perturbed",
        label=label or f"perturbed copy of {source_run_id}",
        config_snapshot={
            "derived_from": source_run_id,
            "perturbations": kinds,
            "seed": seed,
        },
        version=version,
        # Marks the run id itself, so a perturbed dataset can never be
        # mistaken for a clean one in a file listing, a log name or a table.
        tag="noisy",
    )
    log = get_logger(new_run.run_id, on_progress)
    log.info(f"Run {new_run.run_id}  (samples version {version})")
    log.info(f"Perturbing {len(manifest)} samples from {source_run_id}"
             f" (version {source_version})")
    log.info(f"Transformations: {', '.join(kinds)}")

    new_run.samples_dir.mkdir(parents=True, exist_ok=True)
    new_manifest: list[dict] = []
    unchanged = 0
    # Comments are carried through the rewrite rather than dropped by it, so
    # the totals are tracked and reported: "the noisy copy kept its comments"
    # is a claim the write-up makes, and it should rest on a count.
    comments_kept = 0
    comments_lifted = 0

    for entry in manifest:
        source = source_run.read_sample_code(entry)
        rewritten, applied, problems, notes = perturb_source(source, kinds, rng)
        comments_kept += notes.get("comments_preserved", 0)
        comments_lifted += notes.get("comments_lifted", 0)

        (new_run.samples_dir / entry["file"]).write_text(
            rewritten, encoding="utf-8"
        )
        if not applied:
            unchanged += 1
            log.warning(
                f"  {entry['id']}: unchanged ({'; '.join(problems) or 'no reason'})"
            )

        # The label and CWE are carried over: the transformations
        # preserve semantics, so the ground truth is unchanged by construction.
        # Judging the perturbed run is what tests that assumption rather than
        # trusting it.
        new_manifest.append({
            **entry,
            "perturbations_applied": applied,
            "perturbation_problems": problems,
            "derived_from_run": source_run_id,
            # Per sample, so a reader can check any single file rather than
            # trusting the run-level total.
            "comments_preserved": notes.get("comments_preserved", 0),
            "comments_lifted": notes.get("comments_lifted", 0),
        })

    write_json(new_run.generation_manifest_file, new_manifest)

    changed = len(new_manifest) - unchanged
    log.info(f"Perturbed {changed}/{len(new_manifest)} samples"
             + (f"; {unchanged} left unchanged" if unchanged else ""))

    counts = {
        kind: sum(1 for e in new_manifest if kind in e["perturbations_applied"])
        for kind in kinds
    }
    total = len(new_manifest)
    for kind, count in counts.items():
        log.info(f"    {PERTURBATION_LABELS.get(kind, kind):<24} "
                 f"{count}/{total} sample(s)")

    # A selected transformation that never fired is reported as its own
    # warning, not left as a zero in the table above. A zero there reads like
    # any other number, but it means the run applied FEWER transformations
    # than were asked for -- on a single-CWE run that is the normal outcome
    # for a transformation whose pattern belongs to another category, and the
    # write-up has to say so rather than imply all six were exercised.
    inert = [k for k, count in counts.items() if not count]
    if inert:
        log.warning(
            f"  {len(inert)} of {len(kinds)} selected transformation(s) found "
            "no applicable site in ANY sample and changed nothing: "
            + ", ".join(PERTURBATION_LABELS.get(k, k) for k in inert)
        )
        log.warning(
            "  These samples were therefore perturbed by "
            f"{len(kinds) - len(inert)} transformation(s), not {len(kinds)}. "
            "Report that figure rather than the number selected."
        )
    log.info(f"Comments preserved: {comments_kept}"
             + (f" ({comments_lifted} trailing comment(s) moved onto a line "
                "of their own, which is the only placement the rewrite "
                "changes)" if comments_lifted else ""))

    new_run.update_metadata(
        status="perturbed",
        source="perturbed",
        derived_from=source_run_id,
        source_version=source_version,
        perturbations=kinds,
        perturbation_counts=counts,
        perturbation_seed=seed,
        generated_samples=len(new_manifest),
        samples_unchanged=unchanged,
        # Recorded on the run so a later reader can tell that comment removal
        # was NOT one of the changes applied here.
        comments_preserved=comments_kept,
        comments_lifted=comments_lifted,
        # Recorded so a reader of the run -- not just of the log -- can see
        # that a selected transformation never fired.
        perturbations_inert=inert,
        perturbations_effective=[k for k in kinds if k not in inert],
    )

    return {
        "run_id": new_run.run_id,
        "version": version,
        "derived_from": source_run_id,
        "samples": len(new_manifest),
        "changed": changed,
        "unchanged": unchanged,
        "counts": counts,
    }


def main() -> None:
    """Perturb a run from the command line."""
    import sys

    if len(sys.argv) < 2:
        runs = runstore.list_runs()
        print(__doc__.splitlines()[0])
        print("\nUsage: python src/perturb.py <run_id> [transformation ...]")
        print("\nTransformations:")
        for key, name in PERTURBATION_LABELS.items():
            print(f"  {key:<28} {name}")
        print("\nRuns:")
        for run in runs[:10]:
            print(f"  {run.run_id}")
        raise SystemExit(1)

    summary = perturb_run(
        sys.argv[1],
        kinds=sys.argv[2:] or None,
        on_progress=lambda line: print(line),
    )
    print(f"\nNew run: {summary['run_id']}")
    print(f"  {summary['changed']}/{summary['samples']} samples perturbed")


if __name__ == "__main__":
    main()
