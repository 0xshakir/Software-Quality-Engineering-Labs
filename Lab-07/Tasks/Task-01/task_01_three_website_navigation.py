from selenium import webdriver
import time

driver = webdriver.Chrome()

urls = [
    "https://www.google.com",
    "https://www.wikipedia.org",
    "https://www.python.org",
]

for url in urls:
    driver.get(url)
    print("Title:", driver.title)
    print("Current URL:", driver.current_url)
    print("-" * 40)
    time.sleep(1)

driver.back()
driver.back()
print("Title after 2x back():", driver.title)
time.sleep(1)

driver.forward()
print("Title after 1x forward():", driver.title)
time.sleep(1)

driver.quit()