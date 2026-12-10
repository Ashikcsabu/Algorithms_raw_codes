"""Flask app: serves the page and answers prediction requests."""
from flask import Flask, jsonify, render_template, request
import model_services as model

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html",
                           features=model.get_features(),
                           presets=model.get_presets())


@app.route("/api/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True) or {}
    values = data.get("values")

    if not isinstance(values, list) or len(values) != len(model.FEATURE_NAMES):
        return jsonify(error=f"Send {len(model.FEATURE_NAMES)} numbers in 'values'."), 400
    try:
        values = [float(v) for v in values]
    except (TypeError, ValueError):
        return jsonify(error="All values must be numbers."), 400

    drain = model.predict(values)
    return jsonify(drain=round(drain, 2),
                   hours_left=round(100 / drain, 1) if drain > 0 else None,
                   r2=round(model.R2, 4))


if __name__ == "__main__":
    app.run(debug=True)