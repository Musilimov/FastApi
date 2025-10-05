import json
import requests
from bs4 import BeautifulSoup

def parse_kaspi_product():
    with open("seed.json", "r", encoding="utf-8") as f:
        url = json.load(f)["product_url"]

    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(response.text, "html.parser")
    name = soup.find("h1", class_="item__title").text.strip() if soup.find("h1", class_="item__title") else "N/A"
    category = soup.find("a", class_="breadcrumb__link").text.strip() if soup.find("a", class_="breadcrumb__link") else "N/A"
    rating_tag = soup.find("span", class_="reviews__score")
    rating = float(rating_tag.text.strip()) if rating_tag else 0.0
    reviews_tag = soup.find("a", class_="reviews__count")
    reviews_count = int(reviews_tag.text.strip().split()[0]) if reviews_tag else 0
    prices = [float(p.text.replace("₸", "").replace(" ", "").strip()) for p in soup.find_all("span", class_="sellers-table__price-text")]
    min_price = min(prices) if prices else 0
    max_price = max(prices) if prices else 0

    product_data = {
        "name": name,
        "category": category,
        "min_price": min_price,
        "max_price": max_price,
        "rating": rating,
        "reviews_count": reviews_count
    }
    with open("export/product.json", "w", encoding="utf-8") as f:
        json.dump(product_data, f, ensure_ascii=False, indent=4)

    return product_data
