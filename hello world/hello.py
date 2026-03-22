from selenium import webdriver
from selenium.webdriver.edge.service import Service
from webdriver_manager.microsoft import EdgeChromiumDriverManager

# Launch Edge browser
driver = webdriver.Edge(service=Service(EdgeChromiumDriverManager().install()))

# Open a website
driver.get("https://quotes.toscrape.com/js/")

print(driver.title)  # Print page title

driver.quit()  # Always close the browser at the end