from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://books.toscrape.com")

drivers=driver.find_elements(By.CLASS_NAME,"image_container")

for sp in drivers:
    imgs= sp.find_element(By.TAG_NAME,"img")
    img1=imgs.get_attribute("src")
    img2=imgs.get_attribute("alt")
    print(img1)
    print(img2)
    print("---"*50)
driver.quit()

