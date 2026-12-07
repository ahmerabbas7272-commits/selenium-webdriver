#!/usr/bin/python3

######################################
# Selenium Python - Google Chrome
# ChromeDriver and Selenium Test
######################################

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

# Chrome and ChromeDriver locations
DRIVER_LOCATION = "/usr/bin/chromedriver/chromedriver"
BINARY_LOCATION = "/usr/bin/google-chrome"

# Configure Chrome options
options = webdriver.ChromeOptions()
options.binary_location = BINARY_LOCATION

options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")

# Start Selenium WebDriver
service = Service(executable_path=DRIVER_LOCATION)

driver = webdriver.Chrome(
    service=service,
    options=options
)

try:
    # Open testing website
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")

    # Print webpage title
    print(driver.title)

finally:
    # Close browser and quit driver
    driver.quit()
