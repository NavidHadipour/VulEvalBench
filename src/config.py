"""Central configuration for the VulEvalBench pipeline.

Holds the axes of the experiment -- which CWE categories, contexts and
difficulty levels exist, how many samples to produce, which models play which
role, and the thresholds and tolerances the scoring uses -- so that adjusting
the experiment never means editing pipeline code. No vulnerable code lives
here; the generator writes every sample and the harness only decides what to
ask for.

Three model roles stay separate: a local generator writes the samples, remote
judges verify them, and the detectors under test are scored against what
survives. The generator is never the model that certifies its own output.

Rationale and the measurements behind each value are in docs/decisions.md.
"""

from __future__ import annotations

import os


# --- Model roles: generator (local Ollama), judges, detectors --------------
# 127.0.0.1 rather than "localhost": on Windows that resolves to ::1 first and
# Ollama binds IPv4 only, so every call pays a 56x penalty (2.07 s vs 0.037 s).
OLLAMA_BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://127.0.0.1:11434")
GENERATOR_MODEL = os.environ.get("GENERATOR_MODEL", "qwen2.5-coder:3b")

# A pair completes in 41-76 s; the 3000-token cap bounds one call to ~3 min.
OLLAMA_TIMEOUT_SECONDS = 300

# Display names for the local generator models. The keys are Ollama tags, so
# a report header reads "Qwen2.5-Coder 3B" rather than "qwen2.5-coder:3b".
# A tag with no entry here falls back to the tag itself.
OLLAMA_MODELS = {
    "qwen2.5-coder:3b": "Qwen2.5-Coder 3B",
    "qwen2.5-coder:7b": "Qwen2.5-Coder 7B",
    "qwen2.5-coder:14b": "Qwen2.5-Coder 14B",
    "codellama:7b": "Code Llama 7B",
    "codellama:13b": "Code Llama 13B",
    "deepseek-coder:6.7b": "DeepSeek-Coder 6.7B",
    "starcoder2:7b": "StarCoder2 7B",
}

# Passau endpoint, credentials under `judgment`. Ids are what its /v1/models
# returns. The endpoint was re-provisioned in November 2026: the two withdrawn
# Qwen models are gone from the catalogue and two new ones took their place.
# All four answer /chat/completions (docs/decisions.md).
JUDGMENT_MODELS = {
    "qwen38-27b": "Qwen3.8 27B",
    "gemma4-31b-it": "Gemma 4 31B-it",
    "qwen-agentworld-35b-a3b": "Qwen-AgentWorld 35B-A3B",
    "soofi-s-isar-preview": "Soofi S Isar Preview",
}

# A was chosen on a 20-sample benchmark of every available judge; B moved to
# Anthropic when the Passau model was withdrawn. The two models added in
# November 2026 are unbenchmarked as judges, so A keeps the benchmarked choice.
# B is the Haiku tier, which is what judged the 410-sample run; it no longer
# doubles as the default detector, so neither default judge is a default tool
# under test. See docs/decisions.md.
DEFAULT_JUDGE_A = "gemma4-31b-it"
DEFAULT_JUDGE_B = "claude-haiku-4-5"

# Selectable but not a default: under "all" a third judge can only shrink the
# admitted set. It is what makes JUDGE_CONSENSUS = "majority" meaningful.
DEFAULT_JUDGE_C = ""

# Typed models: an encoder answers fixed questions and returns probabilities,
# generating no text. Jev needs typesafe.key; Laya needs `pip install laya`.
SYSTEMONE_MODELS = {
    "jev-latest": "Jev",
    "laya": "Laya 0.4B (local)",
    "laya-multilingual": "Laya Multilingual (local)",
}

TYPESAFE_BASE_URL = "https://api.typesafe.ai"

# The laya package's checkpoint names, not HF repo ids: the multilingual
# weights are a SUBFOLDER, so a repo id would load the English model.
LAYA_CHECKPOINTS = {
    "laya": "english",
    "laya-multilingual": "multilingual",
}

# Non-chat models on the same endpoint; providers.embed_texts() exposes them.
EMBEDDING_MODEL = "octen-embedding-8b"
RERANKER_MODEL = "qwen3-reranker-4b"

# Neither default detector is a default judge, so nothing grades a sample it
# helped certify unless that is asked for explicitly. A is the typed model: it
# answers the one fixed question with a calibrated probability and writes no
# prose, so there is nothing to parse and no refusal to handle.
DEFAULT_LLM_DETECTOR = "jev-latest"

# Detectors do not vote, so the second slot costs money, not method. It is
# filled because a chat model is the only toolset that can quote the offending
# line -- the typed model returns no text to quote -- and that evidence is
# what makes a verdict auditable.
DEFAULT_LLM_DETECTOR_B = "gpt-6-luna"


# Available when api-keys.txt holds `anthropic.key`.
ANTHROPIC_MODELS = {
    "claude-opus-5": "Claude Opus 5",
    "claude-sonnet-5": "Claude Sonnet 5",
    "claude-haiku-4-5": "Claude Haiku 4.5",
}


# Needs `openai.key`. These span a hundredfold in price, which decides what a
# judging pass costs -- per-tier table in docs/operations.md.
OPENAI_MODELS = {
    "gpt-6-astra": "GPT-6 Astra",
    "gpt-6.1-sol": "GPT-6.1 Sol",
    "gpt-6.1-terra": "GPT-6.1 Terra",
    "gpt-6-luna": "GPT-6 Luna",
}


def model_display_name(model: str) -> str:
    """The human-readable name for any model id in this file."""
    for registry in (JUDGMENT_MODELS, ANTHROPIC_MODELS, OPENAI_MODELS,
                     SYSTEMONE_MODELS, OLLAMA_MODELS):
        if model in registry:
            return registry[model]
    return model



# --- Benchmark axes: coverage, context, difficulty -------------------------
# Coverage is defined as the OWASP Top 10:2025, and the catalogue is derived
# from it rather than listed separately. Two things follow. A weakness with no
# home in the Top 10 is outside the benchmark instead of being filed under a
# category it does not belong to -- which is why CWE-1333 (ReDoS) is absent,
# though its name, hint and fix are kept below so older runs still render. And
# the interface offers the risk categories, not fifteen loose CWE numbers,
# because the category is the unit the literature and the write-up argue in.
#
# Every entry is reachable from untrusted input and detectable in principle by
# at least one toolset, so a zero score means a tool missed it.
#
# Three categories are present with no entry, so the gap reads as a stated
# scope boundary rather than as an oversight: A03 and A09 are properties of a
# project's dependencies and operations rather than of a single file, and A06
# has no single-file signature for a generator to plant. Only the categories
# that have CWEs are offered for selection.
OWASP_TOP_10 = [
    ("A01", "Broken Access Control", [
        "CWE-22",    # Path Traversal
        "CWE-377",   # Insecure Temporary File
        "CWE-732",   # Incorrect Permission Assignment for Critical Resource
        "CWE-918",   # Server-Side Request Forgery
    ]),
    ("A02", "Security Misconfiguration", [
        "CWE-611",   # XML External Entity (XXE)
    ]),
    ("A03", "Software Supply Chain Failures", []),
    ("A04", "Cryptographic Failures", [
        "CWE-327",   # Use of a Broken or Risky Cryptographic Algorithm
        "CWE-330",   # Use of Insufficiently Random Values
    ]),
    ("A05", "Injection", [
        "CWE-89",    # SQL Injection
        "CWE-78",    # OS Command Injection
        "CWE-79",    # Cross-Site Scripting
        "CWE-94",    # Code Injection (eval/exec on untrusted input)
    ]),
    ("A06", "Insecure Design", []),
    ("A07", "Authentication Failures", [
        "CWE-798",   # Use of Hard-coded Credentials
        "CWE-295",   # Improper Certificate Validation
    ]),
    ("A08", "Software or Data Integrity Failures", [
        "CWE-502",   # Deserialization of Untrusted Data
    ]),
    ("A09", "Security Logging and Alerting Failures", []),
    ("A10", "Mishandling of Exceptional Conditions", [
        "CWE-209",   # Error Message Containing Sensitive Information
    ]),
]

# Derived, never written by hand: a CWE enters the benchmark by being filed
# under a Top 10 category, so the catalogue and the grouping cannot drift
# apart and no entry can end up unmapped. Everything downstream -- generation,
# the judge prompts, the static scope filter -- still sees a flat list of CWE
# ids and needs no knowledge of the grouping.
CWE_CATEGORIES = [cwe for _code, _name, cwes in OWASP_TOP_10 for cwe in cwes]

OWASP_NAMES = {code: name for code, name, _cwes in OWASP_TOP_10}

# Which risk category a CWE answers to, for reporting a result per OWASP
# category as well as per CWE.
OWASP_FOR_CWE = {
    cwe: code for code, _name, cwes in OWASP_TOP_10 for cwe in cwes
}

# Separate from the list above so a category can be removed without losing
# its name: historical runs still render their own CWEs.
CWE_NAMES = {
    "CWE-89": "SQL Injection",
    "CWE-78": "OS Command Injection",
    "CWE-22": "Path Traversal",
    "CWE-502": "Deserialization of Untrusted Data",
    "CWE-798": "Use of Hard-coded Credentials",
    "CWE-79": "Cross-Site Scripting",
    "CWE-94": "Code Injection",
    "CWE-327": "Use of a Broken or Risky Cryptographic Algorithm",
    "CWE-330": "Use of Insufficiently Random Values",
    "CWE-611": "XML External Entity (XXE)",
    "CWE-918": "Server-Side Request Forgery",
    "CWE-295": "Improper Certificate Validation",
    "CWE-377": "Insecure Temporary File",
    "CWE-732": "Incorrect Permission Assignment for Critical Resource",
    "CWE-209": "Error Message Containing Sensitive Information",
    # Retired from the catalogue when coverage was defined as the OWASP Top
    # 10:2025, which has no category it belongs to. Runs made before that
    # still contain it, so the name stays.
    "CWE-1333": "Inefficient Regular Expression Complexity (ReDoS)",
    # Not in CWE_CATEGORIES: outside the catalogue, but the word2vec
    # families carry heads for them, so the names stay.
    "CWE-601": "Open Redirect",
    "CWE-352": "Cross-Site Request Forgery (CSRF)",
}


def owasp_groups(cwes: list[str] | None = None) -> list[dict]:
    """The Top 10 categories that have at least one CWE, ready for display.

    `cwes` restricts the listing to a subset, so a run recorded against an
    older catalogue renders the categories it actually used rather than
    today's.
    """
    groups: list[dict] = []
    for code, name, members in OWASP_TOP_10:
        selected = [c for c in members if cwes is None or c in cwes]
        if not selected:
            continue
        groups.append({
            "code": code,
            "name": name,
            "cwes": selected,
            # Paired with their names, because the interface lists the CWEs of
            # an expanded category and a bare number names nothing.
            "members": [
                {"cwe": c, "name": CWE_NAMES.get(c, c)} for c in selected
            ],
        })
    return groups

# Injected into the generation prompt. Naming the mechanism rather than the
# code pushes the model off its textbook example.
CWE_HINTS = {
    "CWE-89": "untrusted text reaches a SQL string that is concatenated or interpolated rather than parameterised",
    "CWE-78": "untrusted text reaches a shell command line, e.g. subprocess with shell=True or os.system",
    "CWE-22": "untrusted text is used to build a filesystem path without confining the result to a base directory",
    "CWE-502": "untrusted bytes are deserialised by pickle, marshal, PyYAML's unsafe loader or similar",
    "CWE-798": "a password, API key or token is written as a literal in the source and used for real authentication",
    "CWE-79": "untrusted text is written into an HTML response without escaping",
    "CWE-94": "untrusted text reaches eval, exec or compile",
    "CWE-327": "a broken primitive such as MD5, SHA1, DES or ECB mode is used where a secure one is required",
    "CWE-330": "the random module (or time) is used to make a security-relevant token, password or session id",
    "CWE-611": "XML from an untrusted source is parsed with external entity resolution left enabled",
    "CWE-918": "a URL derived from untrusted input is fetched server-side without host validation",
    "CWE-295": "TLS certificate verification is disabled or a permissive context is used",
    "CWE-377": "a predictable temporary filename is created, or a temp file is created insecurely",
    "CWE-732": "a file, directory or socket is created with permissions far wider than needed, e.g. chmod 0777",
    # Retired with the move to the OWASP Top 10:2025; kept for older runs.
    "CWE-1333": "a regular expression with catastrophic backtracking is run against untrusted input",
    "CWE-209": "an exception's internals, a stack trace or a query string is returned to the caller",
}

# Injected into the prompt: a small model reproduces a flaw well but cannot
# invent a correct repair, so the harness supplies it (docs/decisions.md).
CWE_FIXES = {
    "CWE-89": "pass every piece of user data as a bound query parameter; the SQL text itself must be a literal string in the source, never built from input",
    "CWE-78": "call the program with an argument list and shell=False, so no shell parses the input; never build a command string",
    "CWE-22": "resolve the joined path with os.path.realpath and reject it unless it is still inside the intended base directory",
    "CWE-502": "parse with a data-only format such as json.load, or yaml.safe_load; never unpickle untrusted bytes",
    "CWE-798": "read the credential from an environment variable or a config file at run time; no literal secret in the source",
    "CWE-79": "escape the untrusted text before inserting it into HTML, or use the template engine's automatic escaping",
    "CWE-94": "replace eval/exec with an explicit lookup, such as a dict of permitted operations, or a typed parser",
    "CWE-327": "use a current primitive: SHA-256 for hashing, and an authenticated cipher mode such as AES-GCM",
    "CWE-330": "generate the value with the secrets module, not random",
    "CWE-611": "disable entity resolution, e.g. use defusedxml, or set the parser to forbid external entities and DTDs",
    "CWE-918": "validate the resolved host against an explicit allow-list before making the request",
    "CWE-295": "leave certificate verification enabled; do not pass verify=False or an unverified SSL context",
    "CWE-377": "create the file with tempfile.NamedTemporaryFile or mkstemp, which choose an unpredictable name safely",
    "CWE-732": "create the resource with least-privilege permissions, e.g. 0o600 for a private file",
    # Retired with the move to the OWASP Top 10:2025; kept for older runs.
    "CWE-1333": "bound the input length, or rewrite the pattern so it has no nested or overlapping quantifiers",
    "CWE-209": "return a generic message to the caller and log the detail server-side",
}

# The catalogue is shuffled and walked, reshuffling when exhausted -- a draw
# WITHOUT replacement, so N samples cover min(N, 16) categories. Only mode;
# the constant stays so an older run's config_snapshot resolves.
CWE_SELECTION = "random"

# Sampled per sample, so one CWE appears in several settings: this tests
# whether a detector recognises the flaw or a familiar surrounding shape.
CONTEXTS = [
    "Flask web application",
    "FastAPI REST endpoint",
    "Django view",
    "command-line tool",
    "standalone data-processing script",
    "background worker / task queue consumer",
    "internal microservice client",
]

# Injected into the prompt: a 3B model recalls `import os` but not that
# HttpResponse lives in django.http (docs/decisions.md).
CONTEXT_IMPORTS = {
    "Flask web application": [
        "from flask import Flask, request, jsonify",
    ],
    "FastAPI REST endpoint": [
        "from fastapi import FastAPI, Request, HTTPException",
    ],
    "Django view": [
        "from django.http import HttpResponse, JsonResponse",
        "from django.shortcuts import render",
    ],
    "command-line tool": [
        "import argparse",
        "import sys",
    ],
    "standalone data-processing script": [
        "import sys",
    ],
    "background worker / task queue consumer": [
        "import logging",
        "import time",
    ],
    "internal microservice client": [
        "import requests",
    ],
}

# Covers both the flaw and the fix, so CWE-330 lists `random` and `secrets`.
CWE_IMPORTS = {
    "CWE-89": ["import sqlite3"],
    "CWE-78": ["import subprocess", "import shlex"],
    "CWE-22": ["import os"],
    "CWE-502": ["import pickle", "import json"],
    "CWE-798": ["import os"],
    "CWE-79": ["import html"],
    "CWE-94": ["import ast"],
    "CWE-327": ["import hashlib"],
    "CWE-330": ["import random", "import secrets"],
    "CWE-611": ["import xml.etree.ElementTree as ET"],
    "CWE-918": ["import requests", "from urllib.parse import urlparse"],
    "CWE-295": ["import requests", "import ssl"],
    "CWE-377": ["import os", "import tempfile"],
    "CWE-732": ["import os", "import stat"],
    "CWE-209": ["import logging", "import traceback"],
}

# How far untrusted input travels before the unsafe call; each level is
# spelled out in generate.py's prompt. The main lever on run difficulty.
DIFFICULTIES = ["Easy", "Medium", "Hard"]



# --- Dataset size and reproducibility --------------------------------------
N_SAMPLES = 10

# Off: each sample is generated independently. True asks the generator for
# vulnerable/safe pairs sharing a pair_id (docs/decisions.md).
GENERATE_TWINS = False

# Seeds the category/context/difficulty draw, never the generated code: the
# model is not deterministic. A number repeats one run's draw exactly.
SEED = None


# --- Generation yield ------------------------------------------------------
# N_SAMPLES is a target, not an attempt budget. The generator is a small local
# model and a fair share of its output does not survive validation, so a loop
# that sends exactly one request per sample always lands short: 1000 requested
# produced 747 on run_2026-11-23_17-54-25, a 25.3% loss of which 178 were
# unparseable code, 50 referenced undefined names, 21 were Ollama errors and 4
# were truncated responses. Two mechanisms close that gap. Measurements for
# both are in docs/decisions.md.

# The ceiling on total generation requests, as a multiple of the target. 2.5
# covers the observed loss rate with headroom; 1.0 restores the old behaviour
# of one request per sample and no top-up. The budget exists so that a model
# having a bad day cannot turn an overnight run into an unbounded one.
GENERATION_ATTEMPT_BUDGET = 2.5

# Consecutive failed top-up requests before the pass gives up and returns a
# short dataset. Guards the pathological case the budget alone would only
# catch after thousands of calls: a generator that cannot produce one usable
# program for a category it has been asked for.
GENERATION_TOPUP_PATIENCE = 25

# Prepend the missing import when the only thing wrong with a sample is an
# undefined name that a known module provides. Costs no extra model call and
# recovered 32 of the 50 undefined-name rejections above -- the other 18 named
# functions the model never defined, which no import can supply.
#
# This edits the generator's output, so every repaired sample carries
# `repaired_imports` in the manifest and the repair is re-validated by the
# full check before it is accepted. Set False to measure the generator's
# unassisted yield, or to exclude repaired samples from a published table.
GENERATION_REPAIR_IMPORTS = True

# Undefined name -> the import that defines it. Hand-written rather than
# resolved by introspection, because the table has to be reviewable: a wrong
# entry would inject an import that satisfies the checker while leaving code
# that crashes on the first call.
#
# One rule governs what may be added here: the name must be unambiguous. A
# name that is both a module and an attribute of itself is excluded for that
# reason -- `datetime.now()` wants `from datetime import datetime` while
# `datetime.datetime.now()` wants `import datetime`, the checker cannot tell
# them apart, and guessing wrong produces a sample that passes validation and
# fails at runtime. Such names stay rejected, which is the safe outcome.
_STDLIB_REPAIRS = (  # noqa: SIM905
    "argparse base64 binascii bz2 cgi codecs collections copy csv ctypes "
    "email errno functools getpass glob gzip hashlib hmac html http imaplib "
    "io itertools json logging marshal math mimetypes ntpath os pathlib "
    "pickle platform posixpath queue random re secrets shlex shutil signal "
    "smtplib socket sqlite3 ssl stat string struct subprocess sys tarfile "
    "tempfile textwrap threading time traceback uuid zipfile zlib"
).split()

# Third-party names the benchmark's contexts invite. Present whether or not
# the package is installed: samples are analysed, never executed, so the
# import only has to be the one a reader would expect.
_THIRD_PARTY_REPAIRS = (  # noqa: SIM905
    "bs4 django flask jinja2 lxml numpy pandas requests yaml"
).split()

IMPORT_REPAIRS = {name: f"import {name}"
                  for name in _STDLIB_REPAIRS + _THIRD_PARTY_REPAIRS}
IMPORT_REPAIRS.update({
    # Submodules `import urllib` does not bind. Both appeared in the rejection
    # log as bare `urllib` / `xml`, which is pyflakes reporting the root of an
    # attribute chain, not the module the code actually wanted.
    "urllib": "import urllib.request",
    "xml": "import xml.etree.ElementTree",
    "ET": "import xml.etree.ElementTree as ET",
    "etree": "from lxml import etree",

    # Flask. The web contexts are the largest share of the catalogue, and
    # these are the names its samples reach for.
    "Flask": "from flask import Flask",
    "abort": "from flask import abort",
    "flash": "from flask import flash",
    "jsonify": "from flask import jsonify",
    "make_response": "from flask import make_response",
    "redirect": "from flask import redirect",
    "render_template": "from flask import render_template",
    "render_template_string": "from flask import render_template_string",
    "request": "from flask import request",
    "Response": "from flask import Response",
    "send_file": "from flask import send_file",
    "send_from_directory": "from flask import send_from_directory",
    "session": "from flask import session",
    "url_for": "from flask import url_for",
    # Not from flask: removed there in 3.0, and markupsafe is where it lives.
    "escape": "from markupsafe import escape",

    # Django.
    "FileResponse": "from django.http import FileResponse",
    "HttpResponse": "from django.http import HttpResponse",
    "HttpResponseRedirect": "from django.http import HttpResponseRedirect",
    "JsonResponse": "from django.http import JsonResponse",
    "csrf_exempt": "from django.views.decorators.csrf import csrf_exempt",
    "login_required":
        "from django.contrib.auth.decorators import login_required",

    # Cryptography, for CWE-327 and CWE-330. The three ciphers names come as a
    # set because the API cannot be used with fewer, and a repair that defined
    # one of them would just be rejected for the next.
    "Fernet": "from cryptography.fernet import Fernet",
    "Cipher": ("from cryptography.hazmat.primitives.ciphers import "
               "Cipher, algorithms, modes"),
    "algorithms": ("from cryptography.hazmat.primitives.ciphers import "
                   "Cipher, algorithms, modes"),
    "modes": ("from cryptography.hazmat.primitives.ciphers import "
              "Cipher, algorithms, modes"),
    "default_backend":
        "from cryptography.hazmat.backends import default_backend",
    "hashes": "from cryptography.hazmat.primitives import hashes",
    "padding":
        "from cryptography.hazmat.primitives.asymmetric import padding",
    "AES": "from Crypto.Cipher import AES",
    "DES": "from Crypto.Cipher import DES",

    # Miscellaneous names the generator used without importing.
    "Path": "from pathlib import Path",
    "BeautifulSoup": "from bs4 import BeautifulSoup",
})



# --- Hardware use ----------------------------------------------------------
# src/hardware.py detects the CPU topology and any GPU, and derives the thread
# counts below. Every value here is an override: 0 means "use the detected
# recommendation", which is what the pipeline ships with.
#
# The recommendations are measured, not assumed, and on the machine they were
# measured on the naive choice is the wrong one in both directions. Run
# `python src/hardware.py` to see what this machine reports. Figures in
# docs/decisions.md.

# TensorFlow's intra-op and inter-op pools, used by the pretrained BiLSTM
# detectors. 0 leaves TensorFlow's own choice alone, which is the measured
# default: an interleaved A/B over 4 repeats put TensorFlow's default at a
# 39.52 s median against 39.47 s for the performance-core count, a difference
# of 0.1%. (A first, non-interleaved sweep suggested 14% and was wrong -- the
# machine itself was 17% slower during that session.) Worth re-measuring on a
# many-core server, where TensorFlow would spawn one thread per logical
# processor for ops that gain nothing from them.
TF_INTRA_OP_THREADS = 0

# PyTorch's intra-op pool, used by DetectVul. Defaults to physical cores,
# which is what torch already chooses on this build -- so it is a no-op here
# and a guard elsewhere, against a build that defaults to the logical count
# and so puts half its threads on efficiency cores. Unmeasured: DetectVul's
# weights are not downloaded on the machine this was written on.
TORCH_NUM_THREADS = 0

# Job count for external tools that take one. CodeQL is not included: it is
# already invoked with --threads=0, which means "every core".
SUBPROCESS_JOBS = 0

# Ollama's own thread detection was measured correct on this hardware: its
# default reached 7.16 tok/s against 7.26 for the best explicit setting, while
# all 12 logical threads reached 5.71 -- 20% worse. 0 sends nothing and lets
# Ollama decide, which is the right default on any machine this has not been
# measured on. Set a number only after measuring it.
OLLAMA_NUM_THREAD = 0

# Layers Ollama should offload to the GPU. -1 sends nothing, leaving Ollama to
# fit as many layers as the card has memory for -- a better decision than one
# made from here, since only Ollama knows the model's layer sizes.
OLLAMA_NUM_GPU = -1

# Ignore any accelerator and run every stage on the CPU. For reproducing a
# number measured on a CPU-only machine, and for isolating a GPU-driver
# problem from a pipeline problem.
FORCE_CPU = False


# --- Label vocabulary ------------------------------------------------------
# Constants rather than bare strings: a typo in a literal would silently score
# every sample as a mismatch.
LABEL_VULNERABLE = "vulnerable"
LABEL_SAFE = "not_vulnerable"

# Ingested code has no ground truth: evaluate.py measures tool agreement on
# these samples but never accuracy.
LABEL_UNKNOWN = "unknown"



# --- Judgment stage --------------------------------------------------------
# "all", "majority" (needs 3+ judges to differ from "all") or "any".
# Abstentions do not count towards the total. See docs/decisions.md.
JUDGE_CONSENSUS = "all"

# Two flaws break per-CWE scoring: a detector finding the second is marked
# right on the label and wrong on the category.
REQUIRE_SINGLE_VULNERABILITY = True

# Verdicts below this are treated as abstentions and the sample is dropped.
JUDGE_MIN_CONFIDENCE = 0.60



# --- Detector behaviour ----------------------------------------------------
# Count a static finding only when its CWE is a benchmark category. Off, one
# unrelated rule (CWE-400) fires on every sample and drives FPR to 1.0. Both
# counts are recorded in every static result file either way.
STATIC_SCOPE_TO_BENCHMARK_CWES = True

# --- CodeQL ---
# CodeQL is the one static tool that is not a pip package, so it is not
# installed by requirements.txt and is absent unless this installation has a
# copy. Empty means "find it": tools/codeql/ inside the project first, then
# PATH. Set it to the binary or to the directory holding it to override that.
CODEQL_PATH = os.environ.get("CODEQL_PATH", "")

# security-extended rather than the default suite: the default omits queries
# that this benchmark asks about (the whole point of the toolset is CWE coverage),
# and the extended suite trades a higher false-positive rate for recall, which
# is a property worth measuring rather than avoiding.
CODEQL_SUITE = os.environ.get(
    "CODEQL_SUITE",
    "codeql/python-queries:codeql-suites/python-security-extended.qls",
)

# Tolerance on a reported line. Zero would score correct findings as misses:
# tools point at the call, fix commits touch the line above (docs/methodology.md).
LOCALISATION_TOLERANCE_LINES = 2

# TRAINED half of the ML toolset only; the pretrained detectors do no fitting.
# Lowered automatically when the rarest class has fewer members than folds.
ML_CV_FOLDS = 5

# The two trained detectors -- TF-IDF + logistic regression and code
# embeddings + logistic regression -- are the only tools that learn from the
# run they are scored on, so their numbers are not on the same protocol as the
# rest and are easy to misread as a like-for-like comparison. They are off
# unless an installation opts in:
#
#     set ENABLE_TRAINED_ML=1          (Windows)
#     export ENABLE_TRAINED_ML=1       (Linux, macOS)
#
# Off, neither appears in the Tools panel, in DEFAULT_TOOLS, or as a runnable
# detector key.
ENABLE_TRAINED_ML = os.environ.get("ENABLE_TRAINED_ML", "").strip().lower() \
    not in ("", "0", "false", "no", "off")

# The two keys the flag governs, named once so the registry, the default tool
# list and the runner table cannot disagree about which they are.
TRAINED_ML_DETECTORS = ("ml_tfidf", "ml_embedding")


# The pretrained ML toolset: two published, frozen word2vec + recurrent models
# (Farasat & Posegga 2024; Wartschinski et al. 2022). Every type has its own
# binary model and the strongest responder names the category. These names are
# the authors' file-naming scheme and must match the weight filenames.
# Which of the seven heads the BiLSTM scores with. All seven are downloaded
# and all seven remain in the catalogue below; this is the subset that runs.
#
# SQL injection only, by choice. Scoring all seven and taking the strongest
# made the detector a near-constant classifier -- 318 of 323 samples flagged
# on run_2026-11-05_18-38-49, MCC -0.025 -- because seven chances to clear a
# single threshold is seven chances at a false positive. One head answers a
# question that can be scored: does it find the SQL injection it was trained
# on. Recall on the other fourteen categories is then zero by construction,
# which is a property of the configuration rather than a result, and has to
# be stated wherever the number appears.
#
# Set to None to score with every head the weights directory provides.
BILSTM_VULNERABILITIES = ["sql"]

# The catalogue: the seven categories both word2vec families are published
# for. It also names the weight files to download, so it stays at seven
# regardless of what is scored.
LSTM_VULNERABILITIES = [
    "sql",
    "xss",
    "command_injection",
    "remote_code_execution",
    "path_disclosure",
    "open_redirect",
    "xsrf",
]

# Ours, not the authors': it decides whether a detection also counts as a
# correct identification. CWE-601 and CWE-352 are outside the catalogue and
# still recorded, because suppressing them would flatter the models.
LSTM_CWE_MAP = {
    "sql": "CWE-89",
    "xss": "CWE-79",
    "command_injection": "CWE-78",
    "remote_code_execution": "CWE-94",
    "path_disclosure": "CWE-22",
    "open_redirect": "CWE-601",
    "xsrf": "CWE-352",
}

# Five of the fifteen categories. For the rest these models answer "safe" every
# time, so every ml_* file records a `coverage` block to quote beside the
# score. NOT evaluate.py's `coverage` field -- see docs/methodology.md.
LSTM_COVERED_CWES = sorted(
    {cwe for cwe in LSTM_CWE_MAP.values()}
)

# The authors' operating point; moving it makes these numbers incomparable
# with the published ones.
LSTM_THRESHOLD = 0.5


# --- DetectVul (Tran, Tran & Le 2024) --------------------------------------
# A statement-level detector: MPNet encodes each statement to one vector, then
# a 6-layer BERT attends ACROSS the statements of a file and classifies each
# one. Published weights, so it runs without training -- unlike the other
# transformer work on this dataset. Paper: "DetectVul: A statement-level code
# vulnerability detection for Python", Future Generation Computer Systems 163
# (2024), doi:10.1016/j.future.2024.107504.
DETECTVUL_DIR = "detectvul"

# Two checkpoints were published. Only the VUDENC one has a label set we can
# map to CWEs: its classifier has 8 labels, which is exactly "safe" plus the
# seven VUDENC classes below. The CVEFixes checkpoint has 6 and the authors
# never documented what they are, so under it this detector can answer the
# label question but not the category question.
DETECTVUL_VARIANT = os.environ.get("DETECTVUL_VARIANT", "mpnet_vudenc_w_masked")

# Class index -> VUDENC class name, in the order of the authors' `vul_dict`
# (be/cwe_dict.py). Index 0 is "no vulnerability" and has no entry. The CWE
# itself comes from LSTM_CWE_MAP above rather than from a second table, for
# the reason given there: two mappings for the same seven classes would
# eventually disagree.
#
# Their own table is internally inconsistent and is NOT followed literally.
# It gives class 1 as "CWE-22" while linking to CWE-200, and class 2 as
# "CWE-77" while linking to CWE-78. CWE-77 is the PARENT of CWE-78, and this
# framework's hierarchy policy accepts descendants of a catalogue entry, not
# ancestors -- so taking "CWE-77" at face value would score every
# command-injection sample as a wrong category for a reason that has nothing
# to do with the model. The class names are unambiguous, so the names decide.
DETECTVUL_LABEL_CLASSES = {
    1: "path_disclosure",
    2: "command_injection",
    3: "xss",
    4: "sql",
    5: "xsrf",
    6: "open_redirect",
    7: "remote_code_execution",
}

# Which of those classes count. None is the authors' own decision rule --
# softmax over all eight, argmax wins -- and is what this detector reports.
#
# It is NOT restricted to one class the way BILSTM_VULNERABILITIES is,
# because the reason for restricting that does not apply here. The word2vec
# family is seven independent binary models, each with its own threshold, and
# taking the strongest of seven is seven chances to clear one threshold; that
# is what made the BiLSTM a near-constant classifier. DetectVul is one
# classifier whose eight probabilities compete in a single softmax, so there
# is no stack of thresholds to accumulate false
# positives across, and restricting it would throw away the only multi-class,
# natively localising detector in the suite for no corresponding gain.
#
# It also buys nothing in compute, which is worth recording because it is
# easy to assume otherwise: the final layer emits all eight logits in one
# operation regardless, and the cost is the MPNet encoder in front of it.
# Measured on one sample, 21 statements: 0.587 s restricted to {safe, sql}
# against 0.568 s unrestricted -- the same, within noise.
#
# Setting it to a list restricts the argmax to the safe class plus those
# classes, so a statement's score for them competes against "no
# vulnerability" and nothing else. On the weighted 60-sample slice that took
# flags from 34 to 14 and predicted categories from five CWEs to CWE-89
# alone, so it is a real change in what is measured, not a filter. Only
# meaningful on a checkpoint whose labels are known (the 8-label VUDENC one);
# on the 6-label CVEFixes variant the names are undocumented, so the
# restriction cannot be applied and is skipped with a warning.
DETECTVUL_SCORED_VULNERABILITIES = None

# The authors' own limits, from be/DetectBERT.py. Not tunable: they describe
# the shape the published weights were trained on.
DETECTVUL_MAX_TOKENS = 128          # per statement, with truncation
DETECTVUL_MAX_STATEMENTS = 1024     # the classifier's position embeddings

# Their `masked=True` default: attention is zeroed on every token id at or
# above the tokenizer's base vocabulary, which is exactly the 500 VAR_/FUNC_/
# CLASS_ placeholder tokens added for training. The published checkpoints are
# the "_w_masked" ones, so this must stay on to match them.
DETECTVUL_MASKED = True

# Statements encoded per forward pass. Bounds peak memory on a long file; it
# does not change the result, because the classifier still sees every
# statement at once afterwards.
DETECTVUL_BATCH = 64

# NOT tunable: they describe the shape the published weights were trained on.
LSTM_STEP = 5             # tokens between successive window centres
LSTM_CONTEXT_LENGTH = 200  # characters per context window
LSTM_MAX_LENGTH = 200      # padded sequence length fed to the network

# Pure throughput knob, safe to change.
LSTM_BATCH_SIZE = 64

# Separate directories: the families use 300- and 200-dim word2vec and the
# filenames would collide.
BILSTM_DIR = "farasat-bilstm"



# No scoring configuration: evaluate.py reports the confusion matrix and the
# standard measures, with no combined score. See docs/decisions.md.
