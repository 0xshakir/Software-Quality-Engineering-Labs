import time
from selenium import webdriver

# Exercise 5: Refresh Verification
driver = webdriver.Chrome()
driver.get("https://www.python.org")

title_before = driver.title
time.sleep(1)

driver.refresh()
time.sleep(1)

title_after = driver.title

print("Before Refresh:", title_before)
print("After Refresh :", title_after)

if title_before == title_after:
    print("Result: Page title remained the SAME before and after refresh.")
else:
    print("Result: Page title CHANGED after refresh.")

driver.quit()