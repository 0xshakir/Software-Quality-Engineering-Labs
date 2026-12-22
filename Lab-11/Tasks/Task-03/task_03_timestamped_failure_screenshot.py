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


# Lab 06 - Task 3: save a timestamped screenshot automatically on every failure
import functools
import unittest
from datetime import datetime


def screenshot_on_failure(test_method):
    # Wrap a test: on any failure/error, save a timestamped screenshot and re-raise.
    @functools.wraps(test_method)
    def wrapper(self, *args, **kwargs):
        try:
            return test_method(self, *args, **kwargs)
        except Exception:
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = SHOTS / f"lab06-task-03-failure_{test_method.__name__}_{stamp}.png"
            self.driver.save_screenshot(str(path))
            print(f"[FAILURE] Screenshot saved: {path.name}")
            raise
    return wrapper


class TimestampedScreenshotTest(unittest.TestCase):
    def setUp(self):
        self.driver = make_driver()

    @screenshot_on_failure
    def test_page_title_passes(self):
        self.driver.get("https://www.python.org")
        self.assertIn("Python", self.driver.title)

    @screenshot_on_failure
    def test_page_title_fails_on_purpose(self):
        # Deliberately wrong assertion to demonstrate the failure screenshot.
        self.driver.get("https://www.python.org")
        self.assertIn("This Title Does Not Exist", self.driver.title)

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()
