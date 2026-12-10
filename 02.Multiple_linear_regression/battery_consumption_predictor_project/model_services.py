"""Model layer: data, training and prediction (no Flask code here)."""
import numpy as np

FEATURE_NAMES = ["Brightness %", "CPU load %", "RAM used %",
                 "Network MB", "Apps open", "Temp °C"]

# Input features (one row per phone)
X = np.array([
    [30, 10, 20, 50, 2, 27],
    [50, 20, 35, 100, 4, 29],
    [70, 30, 50, 200, 6, 31],
    [90, 45, 70, 350, 8, 34],
    [40, 15, 30, 80, 3, 28],
    [60, 25, 45, 150, 5, 30],
    [80, 40, 65, 300, 7, 33],
    [20, 5, 15, 30, 1, 26],
    [55, 35, 55, 250, 9, 32],
    [75, 20, 40, 120, 2, 30],
    [35, 40, 60, 400, 10, 35],
    [95, 50, 85, 500, 12, 38],
])

# Target: battery consumption per hour
y = np.array([4.950, 6.575, 8.300, 10.480, 5.810, 7.475,
              9.655, 4.185, 8.740, 7.155, 9.175, 12.130])

# ---- Train once, when the server starts ----
X_new = np.c_[np.ones(len(X)), X]                       # Step 1: intercept column
beta = np.linalg.pinv(X_new.T @ X_new) @ X_new.T @ y    # Step 2: normal equation
y_fit = X_new @ beta
R2 = float(1 - ((y - y_fit) ** 2).sum() / ((y - y.mean()) ** 2).sum())


def get_features():
    """Slider settings built from the data: name, min, max, starting value."""
    return [{"name": name,
             "min": int(X[:, j].min()),
             "max": int(X[:, j].max()),
             "default": int(round(X[:, j].mean()))}
            for j, name in enumerate(FEATURE_NAMES)]


def get_presets():
    """Scenario buttons. MINIMUM CONSUMPTION is the row with the lowest drain."""
    lowest_row = X[int(np.argmin(y))].tolist()
    return [
        {"name": "IDLE",                "values": [25, 8, 18, 40, 1, 27]},
        {"name": "NETFLIX",             "values": [75, 30, 45, 400, 3, 33]},
        {"name": "GAMING",              "values": [95, 50, 85, 300, 6, 38]},
        {"name": "MAPS",                "values": [90, 35, 50, 350, 4, 35]},
        {"name": "MINIMUM CONSUMPTION", "values": lowest_row},
    ]


def predict(values):
    """values: list of 6 numbers in FEATURE_NAMES order -> % battery per hour."""
    return float(beta[0] + np.dot(beta[1:], values))