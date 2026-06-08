# Predictive Text Generator

An NLP-powered next-word prediction web app built with Python and Flask.  
Uses a **Markov Chain n-gram model** trained on a custom dataset to predict the most likely next word based on context.

---

## Features

- **Context-aware word prediction** — uses up to trigram (3-word) context for accurate suggestions
- **Top-5 suggestions** — returns multiple ranked predictions as clickable chips
- **Frequency-weighted sampling** — more common continuations appear more often (Markov weighting)
- **NLP-style tokenisation** — handles contractions, strips punctuation, lowercases text
- **Markov Chain / n-gram ML logic** — bigram and trigram back-off model
- **Custom dataset** — large built-in corpus covering tech, AI, daily language, and more
- **Customizable dictionary input** — add your own sentences and retrain the model live
- **Flask web interface** — clean, responsive UI with real-time debounced predictions
- **Compose mode** — click suggestions to build sentences word by word

---

## Project Structure

```
predictive_text_generator/
├── app.py              # Flask server — /predict and /add endpoints
├── train.py            # N-gram model training with frequency tables
├── predictor.py        # Context-aware prediction with weighted sampling
├── dataset.txt         # Training corpus (custom dataset)
├── model.pkl           # Trained model (auto-generated)
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
├── templates/
│   └── index.html      # Web UI with suggestion chips and compose mode
└── static/
    └── style.css       # Responsive styling
```

---

## Setup & Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Train the model (optional — auto-trains on first run)

```bash
python train.py
```

### 3. Run the application

```bash
python app.py
```

### 4. Open in browser

```
http://127.0.0.1:5000
```

---

## How It Works

### Training (`train.py`)
1. Reads `dataset.txt` line by line (sentence boundaries respected)
2. Tokenises text using NLP-style regex — keeps contractions, strips punctuation
3. Builds **n-gram frequency tables** for n = 1, 2, 3 (unigram, bigram, trigram)
4. Saves the frequency model to `model.pkl` using pickle

### Prediction (`predictor.py`)
1. Tokenises the user's input text
2. Tries **trigram context** first (last 3 words) — longest match wins
3. **Back-off** to bigram (last 2 words) if no trigram match found
4. **Back-off** to unigram (last 1 word) if no bigram match found
5. Returns top-5 words using **frequency-weighted random sampling**

### Web Interface (`app.py` + `index.html`)
- `POST /predict` — accepts JSON `{ "text": "..." }`, returns `{ "predictions": [...] }`
- `POST /add` — accepts JSON `{ "custom_text": "..." }`, appends to dataset and retrains
- Live debounced predictions as you type (400ms delay)
- Clickable suggestion chips to compose sentences word by word

---

## N-gram Model Explained

| Context size | Example context | Predicts |
|---|---|---|
| Trigram (n=3) | `("machine", "learning", "is")` | `"a"`, `"used"`, `"amazing"` |
| Bigram (n=2) | `("learning", "is")` | `"a"`, `"used"`, `"amazing"` |
| Unigram (n=1) | `("is",)` | `"a"`, `"the"`, `"used"` |

The model always tries the longest context first for maximum accuracy.

---

## Tech Stack

- **Backend:** Python 3.10+, Flask
- **ML Model:** Markov Chain n-gram (built-in `collections`, `re`, `pickle`)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript (Fetch API)
- **No external ML libraries required**

---

*Built for Algonive — Task 1: Predictive Text Generator*
