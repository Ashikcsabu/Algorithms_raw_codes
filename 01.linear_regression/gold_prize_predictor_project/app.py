from flask import Flask, jsonify, render_template
from model_services import get_gold_prediction   # your file, unchanged

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/predict", methods=["POST"])
def predict():
    try:
        return jsonify(get_gold_prediction())     # dates, prices, predicted_price_next_day
    except Exception:
        app.logger.exception("Prediction failed")
        return jsonify(error="Could not fetch gold prices right now. Please try again in a minute."), 502


if __name__ == "__main__":
    app.run(debug=True)