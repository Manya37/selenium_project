import time
from selenium import webdriver

# create a new Chrome browser instance
driver = webdriver.Chrome()

# open a website
driver.get("https://www.google.com")

# print the page title
print("Page title is:", driver.title)

# close the browser
# driver.quit()from selenium import webdriver

# create a new Chrome browser instance
driver = webdriver.Chrome()

# open a website
driver.get("https://askgalore.com/")

# print the page title
print("Page title is:", driver.title)

# waiting time of browser
time.sleep(2)

# close the browser
driver.quit()
