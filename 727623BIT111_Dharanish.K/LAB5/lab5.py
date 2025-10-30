from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Automatically manage ChromeDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    # Open Google homepage
    driver.get("https://www.google.com")
    print("Result: Opened Google homepage.")

    # Capture screenshot and save as google.png
    driver.save_screenshot("google.png")
    print("Result: Screenshot saved as google.png")

    # Pause so you can confirm before closing
    time.sleep(5)

finally:
    driver.quit()
    print("Result: Browser closed.")