import time
from selenium import webdriver

# Exercise 6: Complete Navigation Test
driver = webdriver.Chrome()
driver.maximize_window()

# First website
driver.get("https://www.google.com")
print("Site 1 Title:", driver.title)
print("Site 1 URL  :", driver.current_url)
time.sleep(1)

# Second website
driver.get("https://www.wikipedia.org")
print("Site 2 Title:", driver.title)
print("Site 2 URL  :", driver.current_url)
time.sleep(1)

# Back
driver.back()
print("After back()   :", driver.title)
time.sleep(1)

# Forward
driver.forward()
print("After forward():", driver.title)
time.sleep(1)

# Refresh
driver.refresh()
print("After refresh():", driver.title)
time.sleep(1)

driver.quit()
