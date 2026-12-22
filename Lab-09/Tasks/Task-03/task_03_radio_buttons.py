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


# Lab 03 - Exercise 5: Radio Button Selection
driver = make_driver()
try:
    driver.get("https://demoqa.com/automation-practice-form")
    clean_page(driver)

    radios = [driver.find_element(By.ID, f"gender-radio-{i}") for i in (1, 2, 3)]
    names = ["Male", "Female", "Other"]

    for index, name in enumerate(names):
        js_click(driver, driver.find_element(By.CSS_SELECTOR, f"label[for='gender-radio-{index + 1}']"))
        states = [r.is_selected() for r in radios]
        print(f"Clicked {name}: states = {dict(zip(names, states))}")
        assert states[index] is True, f"{name} should be selected"
        assert sum(states) == 1, "Only one radio in a group may be selected"
        driver.save_screenshot(str(SHOTS / f"lab03-task-03-{name.lower()}.png"))

    print("PASS: only one radio button remains selected at a time")
finally:
    driver.quit()
