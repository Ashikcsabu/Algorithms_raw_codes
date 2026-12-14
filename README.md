<div align="center">

# Algorithms_raw_codes

**Machine learning algorithms written from scratch, then turned into small web apps you can actually play with.**

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-backend-000000?logo=flask)
![NumPy](https://img.shields.io/badge/NumPy-only-013243?logo=numpy)
![Daily update](https://github.com/Ashikcsabu/Algorithms_raw_codes/actions/workflows/update-prices.yml/badge.svg)
![License](https://img.shields.io/badge/license-MIT-green)

[Try the gold rate predictor](https://goldprice.pythonanywhere.com) · [Try the battery drain predictor](YOUR_BATTERY_DEMO_LINK) · [Read my notes](./notes)

</div>

---

<!-- Add two screenshots or a short GIF to an "assets" folder, then keep this table. Delete it if you have none. -->
<table>
  <tr>
    <td align="center"><img src="assets/gold.png" alt="Gold rate predictor" width="420"><br><sub>Gold rate predictor</sub></td>
    <td align="center"><img src="assets/battery.png" alt="Battery drain predictor" width="420"><br><sub>Battery drain predictor</sub></td>
  </tr>
</table>

## Why this repo exists

I wanted to understand how machine learning works before reaching for scikit-learn. For every algorithm I do three things:

1. **Derive it by hand** in my notebook (the notes are in this repo).
2. **Code it from scratch** in plain Python or NumPy.
3. **Wrap it in a small Flask app** so anyone can try it without installing anything.

## Projects

| # | Algorithm | Project | Demo | Code |
|---|-----------|---------|------|------|
| 01 | Simple linear regression | Gold rate predictor (fits a line through the last 7 days) | [Live](https://goldprice.pythonanywhere.com) | [Folder](./01.linear_regression) |
| 02 | Multiple linear regression | Battery drain predictor (6 phone-usage features) | [Live](YOUR_BATTERY_DEMO_LINK) | [Folder](./02.Multiple_linear_regression) |

## The maths in 30 seconds

**Simple linear regression**

$$b_1 = \frac{S_{xy}}{S_{xx}}, \qquad b_0 = \bar{y} - b_1\bar{x}$$

**Multiple linear regression (the normal equation)**

$$\beta = (X^{T}X)^{-1}X^{T}y$$

Both are implemented without scikit-learn, so you can read every step.

## How the gold demo stays fresh

```
GitHub Actions (daily)  ->  scrape gold prices  ->  save prices.json
        ->  upload to the hosting server  ->  Flask reads it and runs the regression
```

The workflow is in [`.github/workflows`](./.github/workflows). The scraper runs on GitHub, so the live site never has to open a browser.

## Run it on your computer

```bash
git clone https://github.com/Ashikcsabu/Algorithms_raw_codes.git
cd Algorithms_raw_codes
python -m venv ml_core
ml_core\Scripts\activate          # Windows. On Mac/Linux: source ml_core/bin/activate
pip install -r requirements.txt

cd 02.Multiple_linear_regression/battery_consumption_predictor_project
python app.py                     # open http://127.0.0.1:5000
```

The gold project works the same way. Its `prices.json` is already in the repo, so you don't need to scrape anything to try it.

## Fork it and break it

The fastest way to learn what a model does is to change its data.

- Edit the numbers in `model_services.py` and watch the predictions move.
- Add a new feature column to the battery data.
- Swap the gold scraper for another price source.

## Roadmap

- [x] Simple linear regression
- [x] Multiple linear regression
- [ ] Polynomial regression
- [ ] Ridge and Lasso
- [ ] Logistic regression
- [ ] K-nearest neighbours
- [ ] Decision tree
- [ ] K-means

Have an algorithm you want to see next? Open an issue.

## Note on the gold predictor

A straight line through 7 days of prices is a learning exercise. It is not financial advice and it will not predict the market.

## License

MIT. See [LICENSE](./LICENSE).
