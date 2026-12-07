```python
#!/usr/bin/python3

######################################
# Selenium Python Test Script
# Google Chrome + ChromeDriver on Ubuntu
######################################

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

# ChromeDriver and Chrome locations
DRIVER_LOCATION = "/usr/bin/chromedriver/chromedriver"
BINARY_LOCATION = "/usr/bin/google-chrome"

# Start Selenium
options = webdriver.ChromeOptions()
options.binary_location = BINARY_LOCATION

# Chrome headless configuration
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")

# Initialize ChromeDriver
service = Service(executable_path=DRIVER_LOCATION)

driver = webdriver.Chrome(
    service=service,
    options=options
)

# Open testing website
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

# Print page title
print(driver.title)

# Close browser
driver.quit()
```
