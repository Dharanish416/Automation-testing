from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Automatically manage ChromeDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    # Open the checkbox page
    driver.get("https://the-internet.herokuapp.com/checkboxes")
    print("Result: Opened the checkbox page.")

    # Locate all checkboxes
    checkboxes = driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")

    # Check both checkboxes and print their state
    for idx, cb in enumerate(checkboxes, start=1):
        if not cb.is_selected():
            cb.click()
        print(f"Checkbox {idx} state: {cb.is_selected()}")

    # Pause so you can see the result before closing
    time.sleep(10)

finally:
    driver.quit()
    print("Result: Browser closed.")