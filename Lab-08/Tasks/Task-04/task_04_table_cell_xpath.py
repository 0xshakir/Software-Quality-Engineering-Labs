import os
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

opts = webdriver.ChromeOptions()
if os.environ.get("HEADLESS"):
    opts.add_argument("--headless=new")
opts.add_argument("--window-size=1366,1000")

# Lab 08 - Exercise 6: 2nd <td> of 3rd <tr>
driver = webdriver.Chrome(options=opts)
try:
    driver.get("https://www.w3schools.com/html/html_tables.asp")
    cell = WebDriverWait(driver, 15).until(EC.presence_of_element_located(
        (By.XPATH, "//table[@id='customers']//tr[3]/td[2]")))
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", cell)
    print("Cell text:", cell.text)
    driver.save_screenshot(str(SHOTS / "lab08-task-04-output.png"))
finally:
    driver.quit()
