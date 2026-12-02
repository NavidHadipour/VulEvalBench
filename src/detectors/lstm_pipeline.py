"""Shared inference pipeline for the word2vec + recurrent detector family.

The Passau BiLSTM and any model registered in models.local.json read code the
same way -- tokenise, embed with a word2vec table, score overlapping windows --
so that pipeline lives here once and no detector in the family can drift from
the others. Weights are downloaded by fetch_models.py rather than committed.
"""

from __future__ import annotations

import os
import pickle
from pathlib import Path

import numpy as np

import config
import hardware
from common import MODELS_DIR

# Keras is noisy on import and the chatter would bury the run log.
os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")
os.environ.setdefault("TF_ENABLE_ONEDNN_OPTS", "0")


class ModelUnavailable(RuntimeError):
    """A pretrained artefact this detector needs is missing or unreadable."""


# --- Tokenisation -- ported verbatim in behaviour from the published
# myutils.py these weights were trained with ---
# The exact split character set the word2vec vocabulary was built with.
# Changing a single entry would produce tokens the embedding has never seen,
# so this list is frozen by the pretrained weights, not a design choice.
SPLIT_CHARS = [
    " ", "\t", "\n", ".", ":", "(", ")", "[", "]", "<", ">", "+", "-", "=",
    '"', "'", "*", "/", "\\", "~", "{", "}", "!", "?", "*", ";", ",", "%", "&",
]
_SPLIT_SET = frozenset(SPLIT_CHARS)


def get_tokens(change: str) -> list[str]:
    """Split source text into the token stream the word2vec model was built on.
    """
    for old, new in ((" .", "."), (" ,", ","), (" )", ")"), (" (", "("),
                     (" ]", "]"), (" [", "["), (" {", "{"), (" }", "}"),
                     (" :", ":"), ("- ", "-"), ("+ ", "+"), (" =", "="),
                     ("= ", "=")):
        change = change.replace(old, new)

    tokens: list[str] = []
    start = 0
    for i, char in enumerate(change):
        if char in _SPLIT_SET:
            if i > start:
                start += 1
                token = change[:i] if start == 1 else change[start:i]
                if token:
                    tokens.append(token)
                tokens.append(char)
                start = i
    return tokens


def _next_split(source: str, focus: int) -> int:
    """Index of the next split character after `focus`, or -1."""
    for pos in range(focus + 1, len(source)):
        if source[pos] in _SPLIT_SET:
            return pos
    return -1


def _previous_split(source: str, focus: int) -> int:
    """Index of the previous split character before `focus`, or -1."""
    for pos in range(focus - 1, -1, -1):
        if source[pos] in _SPLIT_SET:
            return pos
    return -1


def get_context_pos(source: str, focus: int, full_length: int) -> tuple[int, int] | None:
    """Grow a window outwards from `focus` until it exceeds `full_length` chars.
    """
    if focus > len(source) - 1:
        return None

    start_context = end_context = focus
    grow_left = True
    while not len(source[start_context:end_context]) > full_length:
        if (_previous_split(source, start_context) == -1
                and _next_split(source, end_context) == -1):
            return None
        if grow_left:
            prev = _previous_split(source, start_context)
            if prev > -1:
                start_context = prev
        else:
            nxt = _next_split(source, end_context)
            if nxt > -1:
                end_context = nxt
        grow_left = not grow_left
    return start_context, end_context


def context_windows(source: str, step: int, full_length: int) -> list[str]:
    """Slide over `source` and return every distinct context window."""
    windows: list[str] = []
    seen: set[str] = set()
    focus = last_focus = 0

    while focus <= len(source):
        if source[last_focus:focus] != "\n":
            middle = last_focus + round(0.5 * (focus - last_focus))
            context = get_context_pos(source, middle, full_length)
            if context is not None:
                text = source[context[0]:context[1]]
                if text not in seen:
                    seen.add(text)
                    windows.append(text)

        # Advance. A nearby newline wins so windows align to lines where
        # possible; otherwise step forward to the next split character.
        lookahead = source[focus + 1:focus + 7]
        if "\n" in lookahead:
            last_focus, focus = focus, focus + lookahead.find("\n") + 1
        else:
            nxt = _next_split(source, focus + step)
            if nxt > -1:
                last_focus, focus = focus, nxt
            elif focus < len(source):
                last_focus, focus = focus, len(source)
            else:
                break
    return windows


# --- Loading the published artefacts ---

def _load_word_vectors(path: Path) -> dict[str, np.ndarray]:
    """Read a gensim 3.x word2vec model into a plain {token: vector} dict."""
    if not path.exists():
        raise ModelUnavailable(
            f"word2vec model not found at {path}. Run: python src/fetch_models.py"
        )

    with path.open("rb") as handle:
        model = pickle.load(handle)

    fields = vars(model.wv)
    vectors = fields.get("vectors", fields.get("syn0"))
    vocab = fields.get("vocab", {})

    if vectors is None:
        raise ModelUnavailable(
            f"{path.name} contains its vocabulary ({len(vocab)} tokens) but not "
            "its vector array: gensim saved that to a '.model.wv.vectors.npy' "
            "sidecar which the authors did not publish. The embedding cannot be "
            "reconstructed by retraining -- a fresh word2vec run produces a "
            "different vector space, which the pretrained LSTM would read as "
            "noise. See docs/ARCHITECTURE.md, 'The embedding gap'."
        )

    # gensim 3 stored a Vocab object per token whose `.index` addresses the
    # matrix row; gensim 4 stores the row number directly. Accept both.
    lookup: dict[str, np.ndarray] = {}
    for token, entry in vocab.items():
        index = getattr(entry, "index", entry)
        if isinstance(index, (int, np.integer)) and 0 <= index < len(vectors):
            lookup[token] = vectors[index]
    return lookup


# TensorFlow fixes its thread pools when the first op is built and refuses
# to change them afterwards, so the one place that must configure them is the
# only place that touches TensorFlow at all -- here, before the first load.
_THREADS_SET: dict | None = None


def tensorflow_report() -> dict:
    """Configure TensorFlow's threading once, and report what was done.

    The thread count is not TensorFlow's own default: it scores small context
    windows, which is bound by op-launch overhead rather than arithmetic, and
    one thread per logical processor measured 14.3% slower than the
    performance-core count on a hybrid CPU. See src/hardware.py.
    """
    global _THREADS_SET
    if _THREADS_SET is None:
        _THREADS_SET = hardware.configure_tensorflow()
    return _THREADS_SET


def _keras_load(path: Path):
    """Load a Keras 2-era `.h5` model for inference only."""
    if not path.exists():
        raise ModelUnavailable(
            f"model weights not found at {path}. Run: python src/fetch_models.py"
        )
    tensorflow_report()
    try:
        import tf_keras
    except ImportError as exc:  # pragma: no cover - environment problem
        raise ModelUnavailable(
            "tf-keras is not installed; the pretrained ML detectors need it. "
            "Run: pip install tensorflow-cpu tf-keras"
        ) from exc
    return tf_keras.models.load_model(str(path), compile=False)


# --- Inference ---

def _vectorise(windows: list[str], lookup: dict[str, np.ndarray],
               dimensions: int, max_length: int) -> tuple[np.ndarray, list[int]]:
    """Turn context windows into one padded batch ready for the model."""
    sequences: list[np.ndarray] = []
    kept: list[int] = []

    for index, window in enumerate(windows):
        tokens = get_tokens(window.replace("\n", " "))
        if len(tokens) <= 1:
            continue
        vectors = [lookup[t] for t in tokens if t != " " and t in lookup]
        if not vectors:
            continue
        sequences.append(np.asarray(vectors, dtype="float32"))
        kept.append(index)

    if not sequences:
        return np.empty((0, max_length, dimensions), dtype="float32"), []

    # Left-pad / left-truncate, matching keras.preprocessing.sequence.
    # pad_sequences defaults, which is how the training data was shaped.
    batch = np.zeros((len(sequences), max_length, dimensions), dtype="float32")
    for row, sequence in enumerate(sequences):
        clipped = sequence[-max_length:]
        batch[row, max_length - len(clipped):] = clipped
    return batch, kept


class PretrainedDetector:
    """One published model family: seven per-vulnerability binary classifiers.
    """

    def __init__(self, family: str, model_dir: Path, word2vec_file: str,
                 weight_pattern: str, dimensions: int,
                 vulnerabilities: list[str] | None = None):
        self.family = family
        self.model_dir = model_dir
        self.word2vec_file = word2vec_file
        self.weight_pattern = weight_pattern
        self.dimensions = dimensions
        # Which heads this family scores with. None means every head in the
        # catalogue; a subset means the others are on disk and unused, which
        # `available()` below respects so a family is not called unavailable
        # for a weight file it will never open.
        self.vulnerabilities = list(
            vulnerabilities if vulnerabilities is not None
            else config.LSTM_VULNERABILITIES
        )
        self._lookup: dict[str, np.ndarray] | None = None
        self._models: dict[str, object] = {}

    # -- lazy loading -------------------------------------------------------
    # Loading TensorFlow and seven models takes several seconds and tens of
    # megabytes. Doing it on construction would pay that cost to render the
    # Tools page; doing it on first use pays it only in a run that uses them.

    @property
    def lookup(self) -> dict[str, np.ndarray]:
        """The token -> vector table, loaded once per process."""
        if self._lookup is None:
            self._lookup = _load_word_vectors(self.model_dir / self.word2vec_file)
        return self._lookup

    def model_for(self, vulnerability: str):
        """The binary model for one vulnerability type, loaded once per process."""
        if vulnerability not in self._models:
            filename = self.weight_pattern.format(vulnerability=vulnerability)
            self._models[vulnerability] = _keras_load(self.model_dir / filename)
        return self._models[vulnerability]

    def available(self) -> bool:
        """True if every artefact this family needs is present and readable."""
        try:
            self.lookup
        except ModelUnavailable:
            return False
        return all(
            (self.model_dir / self.weight_pattern.format(vulnerability=v)).exists()
            for v in self.vulnerabilities
        )

    # -- prediction ---------------------------------------------------------

    def scan(self, source: str) -> dict[str, float]:
        """Score one program against all seven models."""
        windows = context_windows(
            source, config.LSTM_STEP, config.LSTM_CONTEXT_LENGTH
        )
        if not windows:
            return {}

        batch, kept = _vectorise(
            windows, self.lookup, self.dimensions, config.LSTM_MAX_LENGTH
        )
        if not kept:
            return {}

        scores: dict[str, float] = {}
        for vulnerability in self.vulnerabilities:
            probabilities = self.model_for(vulnerability).predict(
                batch, verbose=0, batch_size=config.LSTM_BATCH_SIZE
            )
            scores[vulnerability] = float(np.max(probabilities))
        return scores
