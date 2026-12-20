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


# Lab 05 - Task 1: explicit waits for every dynamic element on DemoQA
driver = make_driver()
try:
    driver.get("https://demoqa.com/dynamic-properties")
    clean_page(driver)
    wait = WebDriverWait(driver, 15)

    # 1) Button enabled after 5 seconds
    btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
    print("Button 'Will enable 5 seconds' is clickable. Text:", btn.text)
    btn.click()
    print("Button clicked after it became clickable.")

    # 2) Colour change after 5 seconds
    wait.until(lambda d: "text-danger" in d.find_element(By.ID, "colorChange").get_attribute("class"))
    elem = driver.find_element(By.ID, "colorChange")
    print("Colour-change element now has class:", elem.get_attribute("class"))

    # 3) Button visible after 5 seconds
    visible = wait.until(EC.visibility_of_element_located((By.ID, "visibleAfter")))
    print("Button 'Visible after 5 seconds' is visible. Text:", visible.text)

    driver.save_screenshot(str(SHOTS / "lab05-task-01-output.png"))
    print("PASS: all dynamic elements handled with explicit waits")
finally:
    driver.quit()
