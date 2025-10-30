from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import Select
from webdriver_manager.chrome import ChromeDriverManager
import time

# Automatically manage ChromeDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    # Open the dropdown page
    driver.get("https://the-internet.herokuapp.com/dropdown")
    print("Result: Opened the dropdown page.")

    # Locate the dropdown element
    dropdown = Select(driver.find_element(By.ID, "dropdown"))

    # Select "Option 2"
    dropdown.select_by_visible_text("Option 2")
    print("Result: Selected Option 2.")

    # Print the selected option
    print("Selected:", dropdown.first_selected_option.text)

    # ✅ Keep browser open for 10 seconds so you can take a screenshot manually
    time.sleep(10)

finally:
    driver.quit()
    print("Result: Browser closed.")