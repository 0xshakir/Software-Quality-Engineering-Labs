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


# Lab 06 - Task 1: screenshot of 3 different websites
SITES = {
    "wikipedia": "https://www.wikipedia.org",
    "python": "https://www.python.org",
    "demoqa": "https://demoqa.com",
}

driver = make_driver()
try:
    driver.maximize_window()
    for name, url in SITES.items():
        driver.get(url)
        time.sleep(2)
        path = SHOTS / f"lab06-task-01-{name}.png"
        driver.save_screenshot(str(path))
        print(f"Screenshot saved: {path.name}  ({url})")
finally:
    driver.quit()
