import os
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

opts = webdriver.ChromeOptions()
if os.environ.get("HEADLESS"):
    opts.add_argument("--headless=new")
opts.add_argument("--window-size=1366,1000")

# Lab 08 - Exercise 3: count links on Wikipedia
driver = webdriver.Chrome(options=opts)
try:
    driver.get("https://www.wikipedia.org")
    links = driver.find_elements(By.TAG_NAME, "a")
    print("Total links found:", len(links))
    driver.save_screenshot(str(SHOTS / "lab08-task-01-output.png"))
finally:
    driver.quit()
