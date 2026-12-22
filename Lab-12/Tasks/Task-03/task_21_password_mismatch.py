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


# Lab 07 - Task 21: mismatched password / confirm-password validation
# DemoQA's practice form has no password fields, so a local registration page
# (registration.html, same folder) is used.
page = Path(__file__).resolve().parent / "registration.html"

driver = make_driver()
try:
    driver.get(page.as_uri())

    def fill(password, confirm):
        for fid, val in (("username", "shakir"), ("password", password), ("confirmPassword", confirm)):
            el = driver.find_element(By.ID, fid)
            el.clear()
            el.send_keys(val)
        driver.find_element(By.ID, "submitBtn").click()

    # Mismatched passwords
    fill("Secret@123", "Different@456")
    error = driver.find_element(By.ID, "confirmError").text
    native = driver.find_element(By.ID, "confirmPassword").get_attribute("validationMessage")
    print("Mismatch -> page error:", repr(error))
    print("Mismatch -> native validationMessage:", repr(native))
    print("Mismatch -> border-color:", driver.find_element(By.ID, "confirmPassword").value_of_css_property("border-color"))
    assert "do not match" in error.lower()
    assert driver.find_element(By.ID, "successMsg").text == ""
    driver.save_screenshot(str(SHOTS / "lab07-task-21-mismatch.png"))
    print("PASS: mismatched passwords are rejected with an error")

    # Matching passwords (control)
    fill("Secret@123", "Secret@123")
    success = driver.find_element(By.ID, "successMsg").text
    print("Match -> success message:", repr(success))
    assert "successful" in success.lower()
    driver.save_screenshot(str(SHOTS / "lab07-task-21-match.png"))
    print("PASS (control): matching passwords accepted")
finally:
    driver.quit()
