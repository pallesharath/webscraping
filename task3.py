from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time

driver = webdriver.Chrome()
driver.get("https://books.toscrape.com")
time.sleep(3)

drivers=driver.title
print("page tittle",driver)
driver.quit()