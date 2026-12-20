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


URL = "https://demoqa.com/automation-practice-form"
MODAL_SELECTOR = "#example-modal-sizes-title-lg, .modal-content"


def submit_form(driver):
    clean_page(driver)
    js_click(driver, driver.find_element(By.ID, "submit"))
    time.sleep(1)


def modal_shown(driver):
    return len(driver.find_elements(By.CSS_SELECTOR, MODAL_SELECTOR)) > 0


# Lab 07 - Task 19: submit with all required fields empty and verify the errors
driver = make_driver()
try:
    driver.get(URL)
    submit_form(driver)

    for field_id in ("firstName", "lastName", "userNumber"):
        el = driver.find_element(By.ID, field_id)
        border = el.value_of_css_property("border-color")
        missing = driver.execute_script("return arguments[0].validity.valueMissing;", el)
        message = el.get_attribute("validationMessage")
        print(f"{field_id}: border-color={border} | valueMissing={missing} | message={message!r}")
        assert missing, f"{field_id} should be flagged as missing"

    gender = driver.find_element(By.ID, "gender-radio-1")
    gender_missing = driver.execute_script("return arguments[0].validity.valueMissing;", gender)
    print("gender: valueMissing =", gender_missing)
    assert gender_missing

    form_class = driver.find_element(By.ID, "userForm").get_attribute("class")
    print("Form class after submit:", form_class)
    assert "was-validated" in form_class, "Validation state not shown"
    assert not modal_shown(driver), "Form must NOT submit with empty required fields"

    driver.save_screenshot(str(SHOTS / "lab07-task-19-output.png"))
    print("PASS: empty required fields are rejected and highlighted")
finally:
    driver.quit()
