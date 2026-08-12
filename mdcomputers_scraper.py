import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_mdcomputers(search_term):
    url = f"https://mdcomputers.in/?route=product/search&search={search_term}"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    products = []

    # Product cards
    cards = soup.find_all("div", class_="product-layout")

    for card in cards:
        try:
            name_tag = card.find("h4")
            name = name_tag.get_text(strip=True) if name_tag else "N/A"

            price_tag = card.find("span", class_="price-new")
            if not price_tag:
                price_tag = card.find("p", class_="price")

            price = price_tag.get_text(strip=True) if price_tag else "N/A"

            link_tag = card.find("a")
            product_link = link_tag["href"] if link_tag else "N/A"

            products.append({
                "Product Name": name,
                "Price": price,
                "Product URL": product_link
            })

        except Exception:
            continue

    return products


if __name__ == "__main__":
    search_term = "external harddrive"

    data = scrape_mdcomputers(search_term)

    df = pd.DataFrame(data)

    print(df)

    df.to_csv("mdcomputers_products.csv", index=False)

    print(f"\nSaved {len(df)} products to mdcomputers_products.csv")