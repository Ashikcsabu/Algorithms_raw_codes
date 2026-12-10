"""Reads the newest prices.json and runs simple linear regression.

Two places are checked and the file with the later "updated" date wins:
  1. ~/gold_data/prices.json      (uploaded automatically by GitHub Actions)
  2. prices.json next to this file (comes from git)
"""
import json
from pathlib import Path

CANDIDATES = [
    Path.home() / "gold_data" / "prices.json",
    Path(__file__).with_name("prices.json"),
]


def load_prices():
    best = None
    for f in CANDIDATES:
        if f.exists():
            data = json.loads(f.read_text())
            if best is None or data.get("updated", "") > best.get("updated", ""):
                best = data
    if best is None:
        raise FileNotFoundError("prices.json not found. Run the GitHub Actions workflow first.")
    return best["dates"], best["prices"]


def run_linear_regression(x, y, x_new):
    """Simple linear regression: returns the predicted y for x_new."""
    n = len(x)
    x_bar = sum(x) / n
    y_bar = sum(y) / n

    num = 0
    den = 0
    for i in range(n):
        num += (x[i] - x_bar) * (y[i] - y_bar)
        den += (x[i] - x_bar) ** 2

    b1 = num / den
    b0 = y_bar - b1 * x_bar
    return round(b0 + b1 * x_new, 2)


def get_gold_prediction():
    """Same return format as before, so app.py and the UI need no changes."""
    dates, prices = load_prices()
    days = list(range(1, len(prices) + 1))
    prediction = run_linear_regression(days, prices, len(prices) + 1)  # next day
    return {
        "dates": dates,
        "prices": prices,
        "predicted_price_next_day": prediction,
    }