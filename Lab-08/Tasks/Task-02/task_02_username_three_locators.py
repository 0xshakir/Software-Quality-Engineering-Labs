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

# Lab 08 - Exercise 4: username field, several locators
driver = webdriver.Chrome(options=opts)
try:
    driver.get("https://the-internet.herokuapp.com/login")
    for name, by, value in [("ID", By.ID, "username"), ("NAME", By.NAME, "username"),
                            ("CSS", By.CSS_SELECTOR, "input#username"),
                            ("XPATH", By.XPATH, "//input[@id='username']")]:
        driver.find_element(by, value)
        print(f"Username field found by {name}: {value}")
    driver.save_screenshot(str(SHOTS / "lab08-task-02-output.png"))
finally:
    driver.quit()
