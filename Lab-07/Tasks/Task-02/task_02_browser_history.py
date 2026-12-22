import time
from selenium import webdriver

# Exercise 4: Browser History
driver = webdriver.Chrome()

driver.get("https://www.example.com")
time.sleep(1)
driver.get("https://www.wikipedia.org")
time.sleep(1)
driver.get("https://www.python.org")
time.sleep(1)

driver.back()
driver.back()
print("Title after back() twice:", driver.title)
time.sleep(1)

driver.forward()
print("Title after forward() once:", driver.title)
time.sleep(1)

driver.quit()