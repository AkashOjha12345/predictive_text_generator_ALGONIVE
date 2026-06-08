from flask import Flask, render_template, request, jsonify
from predictor import predict_next_words
from train import train_model


app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    """
    JSON endpoint — returns up to 5 predicted next words.

    Request  : { "text": "the quick brown" }
    Response : { "predictions": ["fox", "dog", "cat", ...] }
    """
    data = request.get_json(silent=True) or {}
    text = data.get("text", "").strip()

    if not text:
        return jsonify({"predictions": [], "error": "Please enter some text."})

    predictions = predict_next_words(text, top_n=5)
    return jsonify({"predictions": predictions})


@app.route("/add", methods=["POST"])
def add_words():
    """
    Add custom text to the dataset and retrain the model.

    Request  : { "custom_text": "your custom sentence here" }
    Response : { "message": "..." }
    """
    data        = request.get_json(silent=True) or {}
    custom_text = data.get("custom_text", "").strip()

    if not custom_text:
        return jsonify({"message": "Please enter text to add.", "success": False})

    with open("dataset.txt", "a", encoding="utf-8") as fh:
        fh.write(f"\n{custom_text}")

    train_model()
    return jsonify({"message": "Custom text added and model retrained!", "success": True})


if __name__ == "__main__":
    # Pre-train on startup so the first prediction is instant
    train_model()
    app.run(debug=True)
