from selenium import webdriver
from selenium.webdriver.common.by import By
import csv
import time

driver = webdriver.Chrome()
driver.get("https://quotes.toscrape.com")

all_data = []

while True:
    # Step 1: find all quote blocks on current page
    quotes = driver.find_elements(By.CLASS_NAME, "quote")

    for q in quotes:
        text = q.find_element(By.CLASS_NAME, "text").text
        author = q.find_element(By.CLASS_NAME, "author").text

        all_data.append([text, author])

    # Step 2: check if Next button exists
    next_buttons = driver.find_elements(By.CSS_SELECTOR, "li.next a")

    if len(next_buttons) == 0:
        break   # ❌ no next page → stop loop

    next_buttons[0].click()
    time.sleep(1)  # small wait for page load

driver.quit()
with open("quotes_all_pages.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Quote", "Author"])
    writer.writerows(all_data)

print("✅ Quotes saved to quotes_all_pages.csv")
