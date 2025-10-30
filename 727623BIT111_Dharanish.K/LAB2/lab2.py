from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Automatically manage ChromeDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    # Open Amazon India
    driver.get("https://www.amazon.in/")
    print("Result: Opened Amazon India.")

    # Search for 'laptop'
    search_box = driver.find_element(By.ID, "twotabsearchtextbox")
    search_box.send_keys("laptop")
    search_box.send_keys(Keys.RETURN)
    print("Result: Search submitted for 'laptop'.")

    # Wait until product titles are visible
    products = WebDriverWait(driver, 15).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "h2 a span"))
    )

    # Print first 5 product titles
    print("Result: First 5 product titles:")
    for idx, product in enumerate(products[:5], start=1):
        print(f"{idx}. {product.text}")

finally:
    driver.quit()
    print("Result: Browser closed.")