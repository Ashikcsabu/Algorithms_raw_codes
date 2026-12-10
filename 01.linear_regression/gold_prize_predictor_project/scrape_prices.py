"""Scrapes 7 days of gold prices (INR per gram) and saves them to prices.json.
Run by GitHub Actions once a day. Flask never runs this file."""
import json
import time
from datetime import date
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

URL = "https://goldpricez.com/gold/history/inr/days-7"
OUT_FILE = Path(__file__).with_name("prices.json")
ROWS_XPATH = '//*[@id="tableContainer"]/table/tbody/tr'


def scrape_gold_prices():
    options = Options()
    for arg in ("--headless=new", "--disable-gpu", "--no-sandbox", "--disable-dev-shm-usage"):
        options.add_argument(arg)

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 20)
    try:
        driver.get(URL)
        dropdown = wait.until(EC.presence_of_element_located((By.ID, "main_dd_unit")))
        Select(dropdown).select_by_value("gram")
        wait.until(EC.presence_of_element_located((By.XPATH, ROWS_XPATH + "[1]")))
        time.sleep(2)  # let the table finish reloading

        dates, prices = [], []
        for row in driver.find_elements(By.XPATH, ROWS_XPATH)[:7]:
            cells = row.find_elements(By.TAG_NAME, "td")
            dates.append(cells[0].text.strip())
            prices.append(float(cells[1].text.strip().replace(",", "")))
    finally:
        driver.quit()

    if len(prices) < 7:
        raise RuntimeError(f"Expected 7 rows, got {len(prices)}. Page layout may have changed.")

    dates.reverse()   # oldest -> newest
    prices.reverse()
    return dates, prices


def main():
    dates, prices = scrape_gold_prices()
    payload = {"updated": date.today().isoformat(), "dates": dates, "prices": prices}
    tmp = OUT_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(payload, indent=2))
    tmp.replace(OUT_FILE)          # only replaces the file if scraping succeeded
    print("Saved", OUT_FILE, payload)


if __name__ == "__main__":
    main()