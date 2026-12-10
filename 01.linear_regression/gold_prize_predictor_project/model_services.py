from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from datetime import date
import time

DAILY_DATA = {
    "dates": None,
    "prices": None
}
LAST_SCRAPE_DATE = None

def scrape_gold_prices():
    """Scrapes gold prices from goldpricez.com"""
    url = "https://goldpricez.com/gold/history/inr/days-7"
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=chrome_options)
    wait = WebDriverWait(driver, 15)

    try:
        driver.get(url)

        # Wait for and select the unit dropdown
        unit_dropdown = wait.until(
            EC.presence_of_element_located((By.ID, "main_dd_unit"))
        )

        select = Select(unit_dropdown)
        select.select_by_value("gram")  # selecting Gram

        # Wait for table to load
        wait.until(
            EC.presence_of_element_located(
                (By.XPATH, '//*[@id="tableContainer"]/table/tbody/tr[1]')
            )
        )

        time.sleep(2)  # Allow data to fully load
        
        dat = []
        rate = []
        act_date = []

        # Scrape 7 days of data
        for i in range(1, 8):
            row_xpath = f'//*[@id="tableContainer"]/table/tbody/tr[{i}]'
            row = driver.find_element(By.XPATH, row_xpath)
            date_text = row.find_element(By.XPATH, './td[1]').text.strip()
            price = row.find_element(By.XPATH, './td[2]').text.strip()
            
            dat.append(i)
            act_date.append(date_text)
            rate.append(float(price.replace(",", "")))
        
        # Reverse to get chronological order (oldest to newest)
        rate.reverse()
        act_date.reverse()
        
        return dat, act_date, rate
        
    finally:
        driver.quit()


def run_linear_regression(dat, rate):
    """Performs simple linear regression and predicts next value"""
    x = dat
    y = rate

    n = len(x)
    x_bar = sum(x) / n
    y_bar = sum(y) / n

    num = 0
    den = 0

    for i in range(n):
        num += (x[i] - x_bar) * (y[i] - y_bar)
        den += (x[i] - x_bar) ** 2

    # Calculate slope (b1) and intercept (b0)
    b1 = num / den
    b0 = y_bar - b1 * x_bar
    
    # Predict for day 8
    return round(b0 + b1 * 8, 2)


def get_gold_prediction():
    """Main function that returns prediction and historical data"""
    global DAILY_DATA, LAST_SCRAPE_DATE

    today = date.today()

    # ✅ Scrape ONLY once per day
    if LAST_SCRAPE_DATE != today or DAILY_DATA["prices"] is None:
        print(f"Scraping new data for {today}...")
        dat, act_date, rate = scrape_gold_prices()

        DAILY_DATA["dates"] = act_date
        DAILY_DATA["prices"] = rate
        LAST_SCRAPE_DATE = today
    else:
        print(f"Using cached data from {LAST_SCRAPE_DATE}")

    # ✅ Use already scraped data
    dat = list(range(1, len(DAILY_DATA["prices"]) + 1))
    rate = DAILY_DATA["prices"]

    prediction = run_linear_regression(dat, rate)

    return {
        "dates": DAILY_DATA["dates"],
        "prices": DAILY_DATA["prices"],
        "predicted_price_next_day": prediction
    }