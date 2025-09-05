import requests
from bs4 import BeautifulSoup
import pandas as pd

# Target website (demo site for scraping practice)
BASE_URL = "http://books.toscrape.com/catalogue/page-{}.html"

product_names = []
product_prices = []
product_ratings = []

# Loop through first 5 pages for example
for page in range(1, 6):
    url = BASE_URL.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all product entries
    articles = soup.find_all("article", class_="product_pod")

    for article in articles:
        # Name
        name = article.h3.a["title"]
        # Price
        price = article.find("p", class_="price_color").text
        # Rating
        rating = article.p["class"][1]  # e.g., "One", "Two", etc.

        product_names.append(name)
        product_prices.append(price)
        product_ratings.append(rating)

# Store into a DataFrame
df = pd.DataFrame({
    "Product Name": product_names,
    "Price": product_prices,
    "Rating": product_ratings
})

# Save to CSV
df.to_csv("products.csv", index=False)

print("Scraping complete! Data saved to products.csv")