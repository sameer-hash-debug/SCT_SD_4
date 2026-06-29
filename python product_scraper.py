import requests
from bs4 import BeautifulSoup
import pandas as pd

# Sample Website
URL = "https://books.toscrape.com/"

response = requests.get(URL)

if response.status_code == 200:

    soup = BeautifulSoup(response.text, "html.parser")

    products = []

    books = soup.find_all("article", class_="product_pod")

    for book in books:

        name = book.h3.a["title"]

        price = book.find("p", class_="price_color").text

        rating = book.p["class"][1]

        products.append({
            "Product Name": name,
            "Price": price,
            "Rating": rating
        })

    df = pd.DataFrame(products)

    df.to_csv("products.csv", index=False)

    print("✅ Data saved successfully to products.csv")

    print("\nSample Data:")
    print(df.head())

else:
    print("Failed to fetch webpage")