from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time

url = "https://goldpricez.com/gold/history/inr/days-7"
chrome_options = Options()
chrome_options.add_argument("--headless=new")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=chrome_options)
wait = WebDriverWait(driver, 15)

driver.get(url)

unit_dropdown = wait.until(
    EC.presence_of_element_located((By.ID, "main_dd_unit"))
)

select = Select(unit_dropdown)
select.select_by_value("gram")  #selecting Gram

wait.until(
    EC.presence_of_element_located(
        (By.XPATH, '//*[@id="tableContainer"]/table/tbody/tr[1]')
    )
)

time.sleep(2) 
dat = []
rate = []

for i in range(1, 8):
    row_xpath = f'//*[@id="tableContainer"]/table/tbody/tr[{i}]'
    row = driver.find_element(By.XPATH, row_xpath)
    date = row.find_element(By.XPATH, './td[1]').text.strip()
    price = row.find_element(By.XPATH, './td[2]').text.strip()
    dat.append(i)
    rate.append(float(price.replace(",", "")))
rate.reverse()
time.sleep(2)
driver.quit()

x=dat
y=rate

n=len(x)
x_bar=sum(x)/n
y_bar=sum(y)/n

num=0
den=0

for i in range(n):
    num+=(x[i]-x_bar)*(y[i]-y_bar)
    den+=(x[i]-x_bar)**2

b1=num/den
b0=y_bar-b1*x_bar
print("Slope : ",b1)
print("Intercept : ",b0)

def predict(x_new):
    return(b0+b1*x_new)

xnew=8
print("Gold rate tomorrow : ",predict(xnew))
