import pickle
import re
from collections import defaultdict


MODEL_FILE  = "model.pkl"
DATASET_FILE = "dataset.txt"
MAX_CONTEXT  = 3          # trigram context (1-gram, 2-gram, 3-gram)


# ---------------------------------------------------------------------------
# Tokenisation
# ---------------------------------------------------------------------------

def tokenize(text: str) -> list[str]:
    """
    NLP-style tokeniser:
    - Lowercase everything
    - Keep alphabetic words and contractions (e.g. "it's", "don't")
    - Strip punctuation and numbers
    """
    return re.findall(r"[a-zA-Z]+(?:'[a-zA-Z]+)*", text.lower())


# ---------------------------------------------------------------------------
# Training
# ---------------------------------------------------------------------------

def train_model(dataset_file: str = DATASET_FILE,
                model_file: str   = MODEL_FILE) -> dict:
    """
    Build n-gram frequency tables (n = 1 … MAX_CONTEXT) from the dataset.

    Stored structure
    ----------------
    {
        "max_context": int,
        "ngrams": {
            n: { (w1, …, wn): {next_word: count, …}, … }
        }
    }

    Frequency counts are kept so that predict_next_word can do
    weighted (probability-proportional) sampling.
    """
    with open(dataset_file, "r", encoding="utf-8") as fh:
        raw = fh.read()

    # Tokenise line-by-line so sentence boundaries don't bleed across lines
    all_tokens: list[str] = []
    for line in raw.splitlines():
        tokens = tokenize(line)
        if tokens:
            all_tokens.extend(tokens)

    # Build frequency dicts for each n-gram order
    freq: dict[int, dict[tuple, dict[str, int]]] = {
        size: defaultdict(lambda: defaultdict(int))
        for size in range(1, MAX_CONTEXT + 1)
    }

    for size in range(1, MAX_CONTEXT + 1):
        for i in range(len(all_tokens) - size):
            context   = tuple(all_tokens[i : i + size])
            next_word = all_tokens[i + size]
            freq[size][context][next_word] += 1

    # Serialise: convert inner defaultdicts to plain dicts
    trained_model = {
        "max_context": MAX_CONTEXT,
        "ngrams": {
            size: {ctx: dict(nxt) for ctx, nxt in contexts.items()}
            for size, contexts in freq.items()
        },
        "vocab_size": len(set(all_tokens)),
        "token_count": len(all_tokens),
    }

    with open(model_file, "wb") as fh:
        pickle.dump(trained_model, fh)

    return trained_model


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    m = train_model()
    print(f"Model trained successfully.")
    print(f"  Vocabulary size : {m['vocab_size']} unique words")
    print(f"  Total tokens    : {m['token_count']}")
    print(f"  Max context     : {m['max_context']}-gram")
