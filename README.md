# VulEvalBench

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

**You need:** Python 3.10+, ~6 GB disk, [Ollama](https://ollama.com/download)
for generation, and one OpenAI-compatible LLM API (url + key) for judging.
The judging API is the only external service the framework cannot run
without.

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

**3. Fetch the pretrained weights** (they belong to their authors and are not
redistributed here)

```bash
.venv\Scripts\python src\fetch_models.py               # BiLSTM, ~30 MB
.venv\Scripts\python src\fetch_models.py --detectvul   # DetectVul, ~586 MB
```

Both detectors are in the default set, so run both commands. Skipping the
second leaves DetectVul unavailable: a run then logs one warning and records it
as unavailable rather than scoring it, so the comparison is a detector short.
DetectVul also needs `torch` — install the CPU wheel from PyTorch's own index
before `requirements.txt`, or pip resolves it to the CUDA build and downloads
several GB that inference here never uses:

```bash
.venv\Scripts\pip install torch --index-url https://download.pytorch.org/whl/cpu
.venv\Scripts\pip install -r requirements.txt
```

**4. Add credentials**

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

**5. Verify**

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
land in `runs/<run_id>/`.

Two things that surprise people:

- **A sample count is a target, not a request count.** `generate.py 200`
  finishes with 200 samples, sending more requests to replace the ones the
  generator got wrong. The judges then drop more, so ask for more than you
  need if a specific size after verification matters.
- **CodeQL is in the default detector set but is not installed by pip.**
  Unpack the [CLI](https://github.com/github/codeql-cli-binaries/releases)
  into `tools/codeql/`, put it on `PATH`, or set `CODEQL_PATH`. Without it
  that one detector is recorded as unavailable and nothing else changes.
  **Read its licence first:** it is not open source, and GitHub's terms grant
  analysis only of an OSI-licensed open-source codebase unless you hold a
  GitHub Advanced Security licence.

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
