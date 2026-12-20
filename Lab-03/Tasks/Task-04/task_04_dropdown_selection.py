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


# Lab 03 - Exercise 6: Dropdown Selection (standard HTML <select>)
from selenium.webdriver.support.ui import Select

driver = make_driver()
try:
    # DemoQA's dropdowns are custom widgets, so use a page with a real <select>.
    driver.get("https://the-internet.herokuapp.com/dropdown")
    select = Select(driver.find_element(By.ID, "dropdown"))

    select.select_by_visible_text("Option 1")
    print("By visible text ->", select.first_selected_option.text)
    assert select.first_selected_option.text == "Option 1"

    select.select_by_index(2)
    print("By index (2)    ->", select.first_selected_option.text)
    assert select.first_selected_option.text == "Option 2"

    select.select_by_value("1")
    print("By value ('1')  ->", select.first_selected_option.text)
    assert select.first_selected_option.text == "Option 1"

    driver.save_screenshot(str(SHOTS / "lab03-task-04-output.png"))
    print("PASS: all three selection methods verified")
finally:
    driver.quit()
