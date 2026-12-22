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

# Lab 08 - Exercise 5: text inputs with a CSS selector
driver = webdriver.Chrome(options=opts)
try:
    driver.get("https://demoqa.com/automation-practice-form")
    WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.ID, "firstName")))
    inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")
    print("Text inputs found:", len(inputs))
    for number, field in enumerate(inputs, start=1):
        print(number, field.get_attribute("id") or field.get_attribute("name") or "(no id/name)")
    driver.save_screenshot(str(SHOTS / "lab08-task-03-output.png"))
finally:
    driver.quit()
