import requests
from bs4 import BeautifulSoup
from .models import Book

def scrape_books():
    base_url = "https://books.toscrape.com/catalogue/page-{}.html"

    for page in range(1, 6):   # 5 pages scrape karega
        url = base_url.format(page)

        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")

        books = soup.find_all("article", class_="product_pod")

        for book in books:
            title = book.h3.a["title"]
            rating = book.p["class"][1]
            image_tag = book.find("img")
            image_url = "https://books.toscrape.com/" + image_tag["src"].replace("../", "")

            rating_map = {
                "One": 1, "Two": 2, "Three": 3,
                "Four": 4, "Five": 5
            }
            rating_value = rating_map.get(rating, 0)

            if not Book.objects.filter(title=title).exists():
                Book.objects.create(
                    title=title,
                    author="Unknown",
                    rating=rating_value,
                    image=image_url,
                )
    return "Multi-page scraping done!"