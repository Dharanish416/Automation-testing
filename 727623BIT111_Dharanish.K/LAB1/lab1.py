from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Automatically downloads and manages the correct ChromeDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    # Open Wikipedia
    driver.get("https://www.wikipedia.org/")
    print("Result: Opened Wikipedia homepage.")

    # Search for Selenium (software)
    search_box = driver.find_element(By.NAME, "search")
    search_box.send_keys("Selenium (software)")
    search_box.send_keys(Keys.RETURN)
    print("Result: Search submitted for 'Selenium (software)'.")

    # Wait for page to load
    time.sleep(3)

    # Extract first paragraph
    first_paragraph = driver.find_element(By.CSS_SELECTOR, "div.mw-parser-output > p").text
    print("Result: Successfully fetched the first paragraph.")
    print("First Paragraph:", first_paragraph)

finally:
    driver.quit()
    print("Result: Browser closed.")