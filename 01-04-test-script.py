#!/usr/bin/python3

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

# Chrome and ChromeDriver paths
DRIVER_LOCATION = "/usr/bin/chromedriver/chromedriver"
BINARY_LOCATION = "/usr/bin/google-chrome"

# Configure Chrome
options = Options()
options.binary_location = BINARY_LOCATION

options.add_argument("--no-sandbox")
options.add_argument("--headless")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")

# Start ChromeDriver
service = Service(executable_path=DRIVER_LOCATION)
driver = webdriver.Chrome(service=service, options=options)

try:
    # Open Selenium web form
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")

    # Verify page title
    title = driver.title
    assert title == "Web form"

    driver.implicitly_wait(5)

    # Enter text and submit form
    text_box = driver.find_element(by=By.NAME, value="my-text")
    submit_button = driver.find_element(by=By.CSS_SELECTOR, value="button")

    text_box.send_keys("Selenium")
    submit_button.click()

    # Verify response
    message = driver.find_element(by=By.ID, value="message")
    value = message.text

    print(value)

    assert value == "Received!"

finally:
    driver.quit()
