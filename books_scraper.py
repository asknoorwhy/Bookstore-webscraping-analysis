import requests
from bs4 import BeautifulSoup
import pandas as pd

LISTING_URL = "https://books.toscrape.com/catalogue/page-1.html"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

response = requests.get(LISTING_URL, headers=headers)
print("Status code:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

# each product is in an article with class "product_pod"
product_cards = soup.select("article.product_pod")
print("Products found:", len(product_cards))

data = []

for card in product_cards:
    # title in <h3><a title="...">
    title_tag = card.select_one("h3 a")
    title = title_tag.get("title") if title_tag else None

    # price in <p class="price_color">£51.77
    price_tag = card.select_one("p.price_color")
    price_raw = price_tag.get_text(strip=True) if price_tag else None

    # rating in <p class="star-rating X">
    rating_tag = card.select_one("p.star-rating")
    rating_class = rating_tag.get("class", []) if rating_tag else []
    rating_text = None
    for c in rating_class:
        if c != "star-rating":
            rating_text = c
    rating_raw = rating_text

    data.append(
        {
            "title": title,
            "price_raw": price_raw,
            "rating_raw": rating_raw,
        }
    )

df = pd.DataFrame(data)
print(df.head())
print("Rows scraped:", len(df))

# ---------- CLEANING FUNCTIONS (ONLY ONCE) ----------

def clean_price(text):
    if not text:
        return None
    text = text.replace("Â", "").replace("£", "").strip()
    try:
        return float(text)
    except ValueError:
        return None

def rating_to_number(text):
    mapping = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }
    return mapping.get(text, None)

# ---------- APPLY CLEANING AND SAVE ----------

df["price"] = df["price_raw"].apply(clean_price)
df["rating"] = df["rating_raw"].apply(rating_to_number)

df.to_csv("books_page1_clean.csv", index=False)
print("Saved to books_page1_clean.csv")
