from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Automatically manage ChromeDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    # Open the login page
    driver.get("https://the-internet.herokuapp.com/login")
    print("Result: Opened HerokuApp login page.")

    # Enter username and password
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    print("Result: Entered credentials.")

    # Click login button
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    print("Result: Clicked login button.")

    # Capture screenshot
    driver.save_screenshot("login_result.png")
    print("Result: Screenshot saved as login_result.png")

    # Get the flash message
    message = driver.find_element(By.ID, "flash").text
    print("Message:", message.strip())

    # Pause so you can see the page
    time.sleep(5)

finally:
    driver.quit()
    print("Result: Browser closed.")