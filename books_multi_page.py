import requests
from bs4 import BeautifulSoup
import pandas as pd

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

all_data = []

for page in range(1, 6):  # pages 1 to 5
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"
    print(f"Scraping page {page} ...")

    response = requests.get(url, headers=headers)
    print("Status code:", response.status_code)

    soup = BeautifulSoup(response.text, "html.parser")
    product_cards = soup.select("article.product_pod")
    print("Products found:", len(product_cards))

    for card in product_cards:
        title_tag = card.select_one("h3 a")
        title = title_tag.get("title") if title_tag else None

        price_tag = card.select_one("p.price_color")
        price_raw = price_tag.get_text(strip=True) if price_tag else None

        rating_tag = card.select_one("p.star-rating")
        rating_class = rating_tag.get("class", []) if rating_tag else []
        rating_text = None
        for c in rating_class:
            if c != "star-rating":
                rating_text = c

        all_data.append(
            {
                "title": title,
                "price_raw": price_raw,
                "rating_raw": rating_text,
            }
        )

df = pd.DataFrame(all_data)
print("Total rows before cleaning:", len(df))

def clean_price(text):
    if not text:
        return None
    text = text.replace("Â", "").replace("£", "").strip()
    try:
        return float(text)
    except ValueError:
        return None

def rating_to_number(text):
    mapping = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
    return mapping.get(text, None)

df["price"] = df["price_raw"].apply(clean_price)
df["rating"] = df["rating_raw"].apply(rating_to_number)

df.to_csv("books_pages1_5_clean.csv", index=False)
print("Saved to books_pages1_5_clean.csv")
print(df.head())
