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


# Lab 07 - Task 20: the phone number field must not accept alphabetical characters

def fill_form(driver, phone):
    driver.get(URL)
    WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.ID, "firstName")))
    clean_page(driver)
    driver.find_element(By.ID, "firstName").send_keys("Shakir")
    driver.find_element(By.ID, "lastName").send_keys("Ahmed")
    driver.find_element(By.ID, "userEmail").send_keys("shakir@example.com")
    js_click(driver, driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']"))
    phone_el = driver.find_element(By.ID, "userNumber")
    phone_el.send_keys(phone)
    return phone_el


# ---------- Negative test: letters (this is the lab task) ----------
driver = make_driver()
try:
    phone = fill_form(driver, "abcdefghij")
    print("Value in phone field after typing letters:", repr(phone.get_attribute("value")))
    submit_form(driver)
    pattern_mismatch = driver.execute_script("return arguments[0].validity.patternMismatch;", phone)
    valid = driver.execute_script("return arguments[0].checkValidity();", phone)
    print("border-color:", phone.value_of_css_property("border-color"))
    print("patternMismatch:", pattern_mismatch, "| checkValidity:", valid)
    print("validationMessage:", repr(phone.get_attribute("validationMessage")))
    driver.save_screenshot(str(SHOTS / "lab07-task-20-letters.png"))
    assert not valid and pattern_mismatch, "DEFECT: browser accepts alphabetical phone number"
    assert not modal_shown(driver), "DEFECT: form submitted with alphabetical phone number"
    print("PASS: alphabetical phone number is rejected")
finally:
    driver.quit()

# ---------- Positive control: digits (fresh browser, waits for the confirmation popup) ----------
driver = make_driver()
try:
    phone = fill_form(driver, "0300123456")
    clean_page(driver)
    js_click(driver, driver.find_element(By.ID, "submit"))
    try:
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, MODAL_SELECTOR)))
        print("PASS (control): numeric phone number accepted, confirmation popup shown")
    except Exception:
        invalid = driver.execute_script(
            "return Array.from(document.querySelectorAll('#userForm :invalid')).map(e => e.id || e.name);"
        )
        print("NOTE (control): confirmation popup not detected. Invalid fields:", invalid)
    driver.save_screenshot(str(SHOTS / "lab07-task-20-digits.png"))
finally:
    driver.quit()
