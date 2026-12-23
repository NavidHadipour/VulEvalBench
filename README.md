# An LLM-Based Benchmark Generation and Evaluation Framework

A benchmarking framework that compares three families of Python
vulnerability detector — static analysers, machine-learning classifiers and
LLM reviewers — over one dataset under one evaluation protocol. A local model
generates CWE-labelled samples, independent judges verify the labels and
discard what they cannot confirm, and the detectors are scored against what
survives.

Tested on Windows 11 with Python 3.12. On Linux and macOS replace
`.venv\Scripts\` with `.venv/bin/` throughout.

---

## Setup

**You need:** Python 3.10+, ~8 GB disk, [Ollama](https://ollama.com/download)
for generation, and one OpenAI-compatible LLM API (url + key) for judging.
The judging API is the only external service the framework cannot run
without.

### One command

```bash
git clone https://github.com/NavidHadipour/VulEvalBench.git && cd VulEvalBench && python src/bootstrap.py
```

That is the whole install. It creates `.venv`, installs the dependencies,
downloads the pretrained ML weights, installs the CodeQL CLI and its query
pack, copies `api-keys.txt.example` to `api-keys.txt` for you to fill in, and
runs the setup check. Run it with any Python 3.10+ on `PATH` — it builds the
virtual environment itself and calls every later step with that interpreter,
so nothing lands in your system Python.

It is safe to re-run. Every step detects what is already in place and skips
it, so an interrupted install is resumed by pasting the same line again.

On Windows, if `python` opens the Microsoft Store instead of running, use the
launcher: `py src\bootstrap.py`.

Two things it cannot do for you, both reported in its summary:

```bash
ollama pull qwen2.5-coder:3b     # the generator; Ollama is an installer, not a pip package
notepad api-keys.txt             # judgment.url and judgment.key are required
```

**CodeQL licence.** The bootstrap installs the CodeQL CLI, which is not open
source: GitHub's terms grant analysis only of an OSI-licensed open-source
codebase unless you hold a GitHub Advanced Security licence. It prints this
before downloading. To leave it out, use `python src/bootstrap.py
--skip-codeql`; the static toolset then runs two detectors instead of three
and nothing else changes.

### Step by step

The same thing done by hand, if the bootstrap fails or you want to control
each stage. Skip this section if the command above worked.

**1. Install**

```bash
git clone https://github.com/NavidHadipour/VulEvalBench.git
cd VulEvalBench
python -m venv .venv
.venv\Scripts\pip install --upgrade pip
.venv\Scripts\pip install -r requirements.txt
```

If `semgrep --version` fails, upgrade it: releases before 1.173 install
nothing runnable on Windows even though pip reports success.

**2. Pull a generator**

```bash
ollama pull qwen2.5-coder:3b
```

**3. Fetch the pretrained weights** (~30 MB; they belong to their authors and
are not redistributed here)

```bash
.venv\Scripts\python src\fetch_models.py
```

**4. Install CodeQL** (~420 MB download, ~700 MB unpacked)

```bash
.venv\Scripts\python src\fetch_codeql.py
```

CodeQL is the one detector pip cannot install: it is a standalone CLI, not a
Python package, and its licence does not permit redistribution — so this
fetches GitHub's own release, checks it against the published SHA-256, unpacks
it to `tools/codeql/` and pre-downloads the query pack. No configuration
follows; the pipeline looks in `tools/codeql/` first. Windows, Linux (x64 and
arm64) and macOS are all handled.

**Read the licence before running it.** The CodeQL CLI is not open source.
GitHub's terms grant analysis only of an OSI-licensed open-source codebase
unless you hold a GitHub Advanced Security licence. The script prints this and
points at `tools/codeql/LICENSE.md`. If you cannot accept those terms, skip
this step and pass an explicit tool list that omits `static_codeql`; the other
four detectors run unchanged.

**5. Add credentials**

```bash
copy api-keys.txt.example api-keys.txt
```

One entry per line. `judgment.url` and `judgment.key` are required; add
`anthropic.key`, `openai.key` or `typesafe.key` to enable those models.
Any name carrying both a `url` and a `key` becomes a usable provider.

```
judgment.url = "https://your-endpoint.example.edu"
judgment.key = "sk-..."
```

**`api-keys.txt` is gitignored. Never commit it.**

**6. Verify**

```bash
.venv\Scripts\python src\check_setup.py
```

Prints a checklist; every `[FAIL]` names the command that fixes it. Exit code
is 0 only when everything required passes. `[warn]` lines are optional
features.

---

## Run

```bash
.venv\Scripts\python web\app.py        # then open http://localhost:8000
```

Or from the terminal — the web layer holds no benchmark logic, so both
produce the same numbers:

```bash
.venv\Scripts\python src\generate.py 200    # prints a run id
.venv\Scripts\python src\judge.py    <run_id>
.venv\Scripts\python src\detect.py   <run_id>
.venv\Scripts\python src\evaluate.py <run_id>
```

Every script defaults to the most recent run, so the id is optional. Results
land in `Dataset/<run_id>/`.

Two things that surprise people:

- **A sample count is a target, not a request count.** `generate.py 200`
  finishes with 200 samples, sending more requests to replace the ones the
  generator got wrong. The judges then drop more, so ask for more than you
  need if a specific size after verification matters.
- **CodeQL is in the default detector set but is not installed by pip** —
  setup step 4 is what installs it. If you skipped that step, that one
  detector is recorded as unavailable and nothing else changes: the run does
  not fail and the other four detectors are scored normally.

---

## Optional

```bash
.venv\Scripts\python src\hardware.py         # CPU, GPU and thread counts
.venv\Scripts\python src\ingest.py <repo>    # benchmark real code instead
```

Ingested code has no ground truth: it is stored with `label: "unknown"` and
only inter-tool agreement is reported.

---

## Licence

MIT — see [LICENSE](LICENSE). It covers this framework and the samples it
generates, not the third-party model weights or corpora it downloads, which
remain under their own authors' terms.
