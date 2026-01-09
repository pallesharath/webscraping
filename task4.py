from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Open Chrome browser
driver = webdriver.Chrome()

# Open the website
driver.get("https://books.toscrape.com")

# Wait for page to load
time.sleep(3)

# Step 1: Find all book blocks (PARENT elements)
books = driver.find_elements(By.CLASS_NAME, "product_pod")

# Step 2: Loop through each book
for book in books:
    
    # Step 3: Find title INSIDE the parent
    title = book.find_element(By.TAG_NAME, "h3").text
    
    # Step 4: Find price INSIDE the parent
    price = book.find_element(By.CLASS_NAME, "price_color").text
    
    # Step 5: Print title and price
    print("Title:", title)
    print("Price:", price)
    print("-" * 30)

# Close browser
driver.quit()
