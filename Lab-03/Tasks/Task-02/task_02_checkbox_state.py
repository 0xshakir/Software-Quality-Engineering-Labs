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


# Lab 03 - Exercise 4: Checkbox State Verification
driver = make_driver()
try:
    driver.get("https://demoqa.com/automation-practice-form")
    clean_page(driver)

    checkbox = driver.find_element(By.ID, "hobbies-checkbox-1")  # Sports
    label = driver.find_element(By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']")

    initial = checkbox.is_selected()
    print("Initial state:", initial)

    js_click(driver, label)
    after_first = checkbox.is_selected()
    print("After first click:", after_first)
    assert after_first != initial

    driver.save_screenshot(str(SHOTS / "lab03-task-02-after-first-click.png"))

    js_click(driver, label)
    after_second = checkbox.is_selected()
    print("After second click:", after_second)
    assert after_second == initial, "Checkbox did not return to original state"
    print("PASS: checkbox returned to its original state")

    driver.save_screenshot(str(SHOTS / "lab03-task-02-output.png"))
finally:
    driver.quit()
