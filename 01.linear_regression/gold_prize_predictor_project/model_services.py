"""Reads prices.json (made by scrape_prices.py) and runs simple linear regression."""
import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("prices.json")


def load_prices():
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            "prices.json not found. Run scrape_prices.py once, or run the GitHub Actions workflow.")
    data = json.loads(DATA_FILE.read_text())
    return data["dates"], data["prices"]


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
    """Same return format as before, so app.py needs no changes."""
    dates, prices = load_prices()
    days = list(range(1, len(prices) + 1))
    prediction = run_linear_regression(days, prices, len(prices) + 1)  # next day
    return {
        "dates": dates,
        "prices": prices,
        "predicted_price_next_day": prediction,
    }