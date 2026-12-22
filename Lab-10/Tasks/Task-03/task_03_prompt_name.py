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


# Lab 04 - Task 3: enter your name in a prompt and verify the response
NAME = "Shakir Ahmed"

driver = make_driver()
wait = WebDriverWait(driver, 10)
try:
    driver.get("https://demoqa.com/alerts")
    clean_page(driver)

    js_click(driver, driver.find_element(By.ID, "promtButton"))
    wait.until(EC.alert_is_present())
    prompt = driver.switch_to.alert
    print("Prompt message:", prompt.text)
    prompt.send_keys(NAME)
    prompt.accept()

    result = driver.find_element(By.ID, "promptResult").text
    print("Prompt response:", result)
    assert NAME in result, "Name not found in response text"
    print("PASS: name appears in the response text")

    driver.save_screenshot(str(SHOTS / "lab04-task-03-output.png"))
finally:
    driver.quit()
