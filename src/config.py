"""Central configuration for An LLM-Based Benchmark Generation and Evaluation Framework.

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
# Use IPv4 to avoid slower IPv6 resolution on Windows.
OLLAMA_BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://127.0.0.1:11434")
GENERATOR_MODEL = os.environ.get("GENERATOR_MODEL", "qwen2.5-coder:3b")

# A pair completes in 41-76 s; the 3000-token cap bounds one call to ~3 min.
OLLAMA_TIMEOUT_SECONDS = 300

OLLAMA_MODELS = {
    "qwen2.5-coder:3b": "Qwen2.5-Coder 3B",
    "qwen2.5-coder:7b": "Qwen2.5-Coder 7B",
    "qwen2.5-coder:14b": "Qwen2.5-Coder 14B",
    "codellama:7b": "Code Llama 7B",
    "codellama:13b": "Code Llama 13B",
    "deepseek-coder:6.7b": "DeepSeek-Coder 6.7B",
    "starcoder2:7b": "StarCoder2 7B",
}


JUDGMENT_MODELS = {
    "qwen38-27b": "Qwen3.8 27B",
    "gemma4-31b-it": "Gemma 4 31B-it",
    "qwen-agentworld-35b-a3b": "Qwen-AgentWorld 35B-A3B",
    "soofi-s-isar-preview": "Soofi S Isar Preview",
}


DEFAULT_JUDGE_A = "gemma4-31b-it"
DEFAULT_JUDGE_B = "claude-haiku-4-5"

# Selectable but not a default
DEFAULT_JUDGE_C = ""

# Typed models: an encoder answers fixed questions and returns probabilities,
# generating no text. Jev needs typesafe.key.
SYSTEMONE_MODELS = {
    "jev-latest": "Jev",
}

TYPESAFE_BASE_URL = "https://api.typesafe.ai"

EMBEDDING_MODEL = "octen-embedding-8b"
RERANKER_MODEL = "qwen3-reranker-4b"


DEFAULT_LLM_DETECTOR = "jev-latest"


DEFAULT_LLM_DETECTOR_B = "gpt-6-luna"


ANTHROPIC_MODELS = {
    "claude-opus-5": "Claude Opus 5",
    "claude-sonnet-5": "Claude Sonnet 5",
    "claude-haiku-4-5": "Claude Haiku 4.5",
}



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
# from it rather than listed separately.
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

# Derived from OWASP_TOP_10 to keep the flat CWE list complete and synchronized.
CWE_CATEGORIES = [cwe for _code, _name, cwes in OWASP_TOP_10 for cwe in cwes]

OWASP_NAMES = {code: name for code, name, _cwes in OWASP_TOP_10}

OWASP_FOR_CWE = {
    cwe: code for code, _name, cwes in OWASP_TOP_10 for cwe in cwes
}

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
    # 10:2025, which has no category it belongs to.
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
    # Retired with the move to the OWASP Top 10:2025;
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
    # Retired with the move to the OWASP Top 10:2025;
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

DIFFICULTIES = ["Easy", "Medium", "Hard"]



# --- Dataset size and reproducibility --------------------------------------
N_SAMPLES = 10

# Seeds the category/context/difficulty draw, never the generated code: the
# model is not deterministic. A number repeats one run's draw exactly.
SEED = None


# --- Generation yield ------------------------------------------------------
# N_SAMPLES is a target. Generation failures are handled by retry/top-up logic;
# see docs/decisions.md for measured yield and budget behavior.

# Maximum generation attempts as a multiple of the target.
GENERATION_ATTEMPT_BUDGET = 2.5

# Stop top-ups after repeated unusable generated samples.
GENERATION_TOPUP_PATIENCE = 25

# Add known imports for missing undefined names; repairs are revalidated.
GENERATION_REPAIR_IMPORTS = True

# Map undefined names to their defining imports.
_STDLIB_REPAIRS = (  # noqa: SIM905
    "argparse base64 binascii bz2 cgi codecs collections copy csv ctypes "
    "email errno functools getpass glob gzip hashlib hmac html http imaplib "
    "io itertools json logging marshal math mimetypes ntpath os pathlib "
    "pickle platform posixpath queue random re secrets shlex shutil signal "
    "smtplib socket sqlite3 ssl stat string struct subprocess sys tarfile "
    "tempfile textwrap threading time traceback uuid zipfile zlib"
).split()

# Common third-party names used by benchmark contexts.
_THIRD_PARTY_REPAIRS = (  # noqa: SIM905
    "bs4 django flask jinja2 lxml numpy pandas requests yaml"
).split()

IMPORT_REPAIRS = {name: f"import {name}"
                  for name in _STDLIB_REPAIRS + _THIRD_PARTY_REPAIRS}
IMPORT_REPAIRS.update({
    # Imports for names that require submodules or aliases.
    "urllib": "import urllib.request",
    "xml": "import xml.etree.ElementTree",
    "ET": "import xml.etree.ElementTree as ET",
    "etree": "from lxml import etree",

    # Flask names used by web contexts.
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

    # Cryptography imports for CWE-327 and CWE-330.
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
# 0 uses hardware.py's detected recommendation. Run
# `python src/hardware.py`; benchmarks are in docs/decisions.md.

# TensorFlow thread pools for the pretrained BiLSTM detectors.
TF_INTRA_OP_THREADS = 0

# PyTorch intra-op thread pool for torch-backed detectors.
TORCH_NUM_THREADS = 0

# Job count for external tools; CodeQL already uses every core.
SUBPROCESS_JOBS = 0

# 0 lets Ollama choose its thread count.
OLLAMA_NUM_THREAD = 0

# -1 lets Ollama decide GPU offload.
OLLAMA_NUM_GPU = -1

# Run every stage on the CPU.
FORCE_CPU = False


# --- Label vocabulary ------------------------------------------------------
# Use constants instead of repeated bare strings.
LABEL_VULNERABLE = "vulnerable"
LABEL_SAFE = "not_vulnerable"

# Ingested code has no ground truth, so evaluation measures agreement only.
LABEL_UNKNOWN = "unknown"



# --- Judgment stage --------------------------------------------------------
# "majority" requires more than half of responding judges; "any" requires one.
JUDGE_CONSENSUS = "majority"

JUDGE_CONSENSUS_RULES = ("majority", "any")

# Validate the consensus rule during import.
if JUDGE_CONSENSUS not in JUDGE_CONSENSUS_RULES:
    raise SystemExit(
        f"config.JUDGE_CONSENSUS is {JUDGE_CONSENSUS!r}, which is not a "
        f"rule. Choose one of: {', '.join(JUDGE_CONSENSUS_RULES)}. "
        "('all' was removed: at two judges 'majority' already requires "
        "both to agree, which is what 'all' meant.)"
    )

# A finding must identify only one flaw for per-CWE scoring.
REQUIRE_SINGLE_VULNERABILITY = True

# Below this confidence, judge verdicts are abstentions.
JUDGE_MIN_CONFIDENCE = 0.60

# What to do when a MAJORITY of the judges that called a sample vulnerable name
# a category other than the generator's. Admission never tests the CWE, since
# categories can legitimately overlap. But a panel that mostly names a
# different one is not quibbling over names -- it is saying the stored category
# is wrong, which makes the per-CWE table measure the wrong thing.
#
#   "relabel" -- rewrite the CWE to the majority's, if it is a benchmark
#                category; the original is kept as `cwe_relabelled_from`.
#   "drop"    -- discard the sample. Costs yield, keeps composition.
#   "off"     -- record it in `cwe_agreement` and change nothing.
#
# "Majority" is JUDGE_CONSENSUS's rule: strictly more than half, so a tie moves
# nothing. No majority means a real naming disagreement -- label left alone.
# Relabelling shifts samples between categories, so read the per-CWE table with
# its counts in view; totals are unaffected.
JUDGE_ENFORCE_CWE = "relabel"

JUDGE_CWE_POLICIES = ("relabel", "drop", "off")

# Minimum judge votes needed for a CWE majority.
JUDGE_CWE_MIN_JUDGES = 2

# Require the stored category to have majority support before a sample counts
# as verified. Runs AFTER JUDGE_ENFORCE_CWE, so a relabelled sample passes on
# its new category; what this removes is the leftover split -- at two judges,
# one naming the stored category and one naming something else. Such samples
# are admissible as vulnerable (both judges said so) and only the category is
# unsettled, but a sample no majority can place carries no per-CWE score, so a
# benchmark reporting per-CWE results should not count it. False admits them
# with the category unresolved.
JUDGE_REQUIRE_CWE_MAJORITY = True

# Validate the CWE enforcement policy during import.
if JUDGE_ENFORCE_CWE not in JUDGE_CWE_POLICIES:
    raise SystemExit(
        f"config.JUDGE_ENFORCE_CWE is {JUDGE_ENFORCE_CWE!r}, which is not a "
        f"policy. Choose one of: {', '.join(JUDGE_CWE_POLICIES)}."
    )



# --- Detector behaviour ----------------------------------------------------
# Count static findings only for benchmark CWEs.
STATIC_SCOPE_TO_BENCHMARK_CWES = True

# --- CodeQL ---
# Empty finds CodeQL under tools/codeql or PATH; a value overrides both.
CODEQL_PATH = os.environ.get("CODEQL_PATH", "")

# Pinned CodeQL release used for reproducible reports.
CODEQL_VERSION = os.environ.get("CODEQL_VERSION", "v2.27.6")

# Use the security-extended suite for broader CWE coverage.
CODEQL_SUITE = os.environ.get(
    "CODEQL_SUITE",
    "codeql/python-queries:codeql-suites/python-security-extended.qls",
)


def codeql_pack() -> str:
    """Return the pack portion of CODEQL_SUITE."""
    return CODEQL_SUITE.split(":", 1)[0]

# Allow nearby lines for commit-derived vulnerability datasets.
LOCALISATION_TOLERANCE_LINES = 2

# Cross-validation folds for trained ML detectors only.
ML_CV_FOLDS = 5

# Enable optional trained detectors with one environment variable:
#
#     set ENABLE_TRAINED_ML=1          (Windows)
#     export ENABLE_TRAINED_ML=1       (Linux, macOS)
ENABLE_TRAINED_ML = os.environ.get("ENABLE_TRAINED_ML", "").strip().lower() \
    not in ("", "0", "false", "no", "off")

# Detector keys controlled by ENABLE_TRAINED_ML.
TRAINED_ML_DETECTORS = ("ml_tfidf", "ml_embedding")


# Run only the SQL-injection head of the pretrained BiLSTM.
BILSTM_VULNERABILITIES = ["sql"]

# Published model categories and weight filenames.
LSTM_VULNERABILITIES = [
    "sql",
    "xss",
    "command_injection",
    "remote_code_execution",
    "path_disclosure",
    "open_redirect",
    "xsrf",
]

# Map model labels to benchmark CWEs for scoring.
LSTM_CWE_MAP = {
    "sql": "CWE-89",
    "xss": "CWE-79",
    "command_injection": "CWE-78",
    "remote_code_execution": "CWE-94",
    "path_disclosure": "CWE-22",
    "open_redirect": "CWE-601",
    "xsrf": "CWE-352",
}

# Benchmark CWEs covered by pretrained models.
LSTM_COVERED_CWES = sorted(
    {cwe for cwe in LSTM_CWE_MAP.values()}
)

# Published model threshold.
LSTM_THRESHOLD = 0.5


# Model input shape.
LSTM_STEP = 5             # tokens between successive window centres
LSTM_CONTEXT_LENGTH = 200  # characters per context window
LSTM_MAX_LENGTH = 200      # padded sequence length fed to the network

# Throughput-only batch size.
LSTM_BATCH_SIZE = 64

# Separate weight directories for different embeddings.
BILSTM_DIR = "farasat-bilstm"


