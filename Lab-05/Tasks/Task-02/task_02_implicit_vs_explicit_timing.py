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


# Lab 05 - Task 2: compare implicit vs explicit wait by timing the lookup.
# Separate browsers are used because mixing both waits gives unpredictable timing.
URL = "https://demoqa.com/dynamic-properties"
LOCATOR = (By.ID, "visibleAfter")  # appears about 5 seconds after load

# --- Implicit wait ---
d1 = make_driver()
try:
    d1.implicitly_wait(10)
    d1.get(URL)
    start = time.time()
    d1.find_element(*LOCATOR)
    implicit_time = time.time() - start
    print(f"Implicit wait: element located after {implicit_time:.2f} s")
finally:
    d1.quit()

# --- Explicit wait ---
d2 = make_driver()
try:
    d2.get(URL)
    start = time.time()
    WebDriverWait(d2, 10).until(EC.visibility_of_element_located(LOCATOR))
    explicit_time = time.time() - start
    print(f"Explicit wait: element visible after {explicit_time:.2f} s")
    d2.save_screenshot(str(SHOTS / "lab05-task-02-output.png"))
finally:
    d2.quit()

print("\n--- Comparison ---")
print(f"Implicit: {implicit_time:.2f} s | Explicit: {explicit_time:.2f} s")
print("Both stop waiting as soon as the element is found, so times are close.")
print("Implicit wait applies globally to find_element and only checks presence in the DOM.")
print("Explicit wait targets one condition (e.g. visible/clickable), which is more precise.")
