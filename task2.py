from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time

# -----------------------------
# STEP 1: Start Chrome Browser
# -----------------------------
driver = webdriver.Chrome()   # Make sure chromedriver is installed
driver.get("https://books.toscrape.com")
time.sleep(3)  # wait for page to load

# -----------------------------
# STEP 2: Create empty lists
# -----------------------------
titles = []
prices = [] 
ratings = []
images = []

# -----------------------------
# STEP 3: Find all book blocks
# -----------------------------
books = driver.find_elements(By.CLASS_NAME, "product_pod")

# -----------------------------
# STEP 4: Loop through each book
# -----------------------------
for book in books:
    # Book Title
    title = book.find_element(By.TAG_NAME, "h3").text
    titles.append(title)

    # Book Price
    price = book.find_element(By.CLASS_NAME, "price_color").text
    prices.append(price)

    # Book Rating (stored inside class name)
    rating = book.find_element(By.CLASS_NAME, "star-rating").get_attribute("class")
    rating = rating.replace("star-rating", "").strip()
    ratings.append(rating)

    # Book Image URL
    image = book.find_element(By.TAG_NAME, "img").get_attribute("src")
    images.append(image)

# -----------------------------
# STEP 5: Close Browser
# -----------------------------
driver.quit()

# -----------------------------
# STEP 6: Save Data to Excel
# -----------------------------
data = {
    "Title": titles,
    "Price": prices,
    "Rating": ratings,
    "Image_URL": images
}

df = pd.DataFrame(data)
df.to_excel("books_selenium.xlsx", index=False)

print("✅ Data scraped and saved to books_selenium.xlsx")
