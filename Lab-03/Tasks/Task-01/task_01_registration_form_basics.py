import os
import time
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Layout: Lab-XX/Tasks/Task-YY/<this file>  ->  Lab-XX/Output
OUTPUT = Path(__file__).resolve().parents[2] / "Output"
SHOTS = OUTPUT / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)


def make_driver():
    opts = webdriver.ChromeOptions()
    if os.environ.get("HEADLESS"):
        opts.add_argument("--headless=new")
    opts.add_argument("--window-size=1366,1000")
    return webdriver.Chrome(options=opts)


def clean_page(driver):
    # DemoQA shows ads/footers that can intercept clicks; hide them.
    driver.execute_script(
        "document.querySelectorAll('#fixedban, footer, iframe')"
        ".forEach(e => e.style.display = 'none');"
    )


def js_click(driver, el):
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
    driver.execute_script("arguments[0].click();", el)


# Lab 03 - Exercise 3: Registration Form Basics
driver = make_driver()
try:
    driver.get("https://demoqa.com/automation-practice-form")
    clean_page(driver)

    data = {
        "firstName": "Shakir",
        "lastName": "Ahmed",
        "userEmail": "shakir@example.com",
        "userNumber": "0300123456",
    }
    for field_id, value in data.items():
        field = driver.find_element(By.ID, field_id)
        field.clear()
        field.send_keys(value)

    # The radio input is visually hidden, so click its label.
    js_click(driver, driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']"))

    # Verify the entered values
    for field_id, expected in data.items():
        actual = driver.find_element(By.ID, field_id).get_attribute("value")
        assert actual == expected, f"{field_id}: expected {expected!r}, got {actual!r}"
        print(f"PASS {field_id} = {actual}")

    male = driver.find_element(By.ID, "gender-radio-1")
    assert male.is_selected(), "Gender radio not selected"
    print("PASS gender 'Male' selected")

    driver.save_screenshot(str(SHOTS / "lab03-task-01-output.png"))
finally:
    driver.quit()
