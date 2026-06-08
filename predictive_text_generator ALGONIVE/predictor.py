import pickle
import random
import re
from pathlib import Path

from train import train_model


MODEL_FILE = "model.pkl"
TOP_N      = 5   # maximum number of suggestions to return


# ---------------------------------------------------------------------------
# Tokenisation  (mirrors train.py exactly)
# ---------------------------------------------------------------------------

def tokenize(text: str) -> list[str]:
    """NLP-style tokeniser — lowercase, keep contractions, strip punctuation."""
    return re.findall(r"[a-zA-Z]+(?:'[a-zA-Z]+)*", text.lower())


# ---------------------------------------------------------------------------
# Model loading
# ---------------------------------------------------------------------------

def load_model() -> dict:
    if not Path(MODEL_FILE).exists():
        train_model()
    with open(MODEL_FILE, "rb") as fh:
        return pickle.load(fh)


# ---------------------------------------------------------------------------
# Weighted sampling
# ---------------------------------------------------------------------------

def _weighted_sample(freq_dict: dict[str, int], k: int) -> list[str]:
    """
    Return up to *k* unique words sampled proportionally to their frequency.
    Higher-frequency words appear more often in predictions (Markov weighting).
    """
    words   = list(freq_dict.keys())
    weights = list(freq_dict.values())

    # Clamp k to available choices
    k = min(k, len(words))
    if k == 0:
        return []

    chosen: list[str] = []
    seen:   set[str]  = set()

    # Weighted sampling without replacement
    total = sum(weights)
    remaining_words   = words[:]
    remaining_weights = weights[:]

    while len(chosen) < k and remaining_words:
        r = random.uniform(0, sum(remaining_weights))
        cumulative = 0.0
        for idx, w in enumerate(remaining_weights):
            cumulative += w
            if r <= cumulative:
                word = remaining_words[idx]
                if word not in seen:
                    chosen.append(word)
                    seen.add(word)
                remaining_words.pop(idx)
                remaining_weights.pop(idx)
                break

    return chosen


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def predict_next_words(text: str, top_n: int = TOP_N) -> list[str]:
    """
    Context-aware n-gram prediction.

    Strategy (longest-match first — Markov chain back-off):
      1. Try trigram context  (last 3 words)
      2. Fall back to bigram  (last 2 words)
      3. Fall back to unigram (last 1 word)
      4. Return empty list if nothing found

    Returns a list of up to *top_n* predicted words, weighted by frequency.
    """
    model = load_model()
    words = tokenize(text)

    if not words:
        return []

    ngrams      = model.get("ngrams", {})
    max_context = model.get("max_context", 1)

    for size in range(min(max_context, len(words)), 0, -1):
        context   = tuple(words[-size:])
        freq_dict = ngrams.get(size, {}).get(context)
        if freq_dict:
            return _weighted_sample(freq_dict, top_n)

    return []


# Backwards-compatible single-word wrapper used by older app.py
def predict_next_word(text: str) -> str:
    results = predict_next_words(text, top_n=1)
    if results:
        return results[0]
    return "No prediction found"
