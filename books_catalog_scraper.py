"""
========================================================
  PROJECT 1: BOOK CATALOG SCRAPER
  Target: books.toscrape.com (a sandbox website made
          ONLY for practicing web scraping - legal)
  What it does:
    - Crawls all 50 pages (1,000 books) automatically
    - Extracts: title, price, star rating, stock, URL
    - Follows "next page" links by itself (pagination)
    - Waits politely between requests so it never
      hammers the server
    - Saves everything to books.csv (opens in Excel)
  Run:  python3 books_catalog_scraper.py
========================================================
"""

import requests
import csv
import time
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://books.toscrape.com/"

# Convert the word-based star rating ("Three") into a number (3)
RATINGS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def rating_to_number(class_list):
    for word in class_list:
        if word in RATINGS:
            return RATINGS[word]
    return ""


def main():
    books = []
    url = urljoin(BASE_URL, "catalogue/page-1.html")
    page = 1

    while url:  # keep going until there is no "next" page
        response = requests.get(url, timeout=20)
        soup = BeautifulSoup(response.text, "html.parser")

        # Each book on the page is inside <article class="product_pod">
        for article in soup.select("article.product_pod"):
            link_tag = article.select_one("h3 a")
            title = link_tag["title"]                              # full title
            link = urljoin(url, link_tag["href"])                 # product URL
            price = article.select_one("p.price_color").get_text(strip=True)
            rating = rating_to_number(
                article.select_one("p.star-rating").get("class", [])
            )
            stock = article.select_one(
                "p.instock.availability"
            ).get_text(strip=True)

            books.append([title, price, rating, stock, link])

        print(f"Page {page} scraped - {len(books)} books so far")

        # Find the "next" button; if missing, we have reached the last page
        next_button = soup.select_one("li.next a")
        url = urljoin(url, next_button["href"]) if next_button else None
        page += 1
        time.sleep(0.4)  # polite delay between requests

    # Write the collected data to CSV
    with open("books.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["title", "price_gbp", "rating_1_to_5",
                         "availability", "product_url"])
        writer.writerows(books)

    print(f"\nFinished: {len(books)} books saved to books.csv")


if __name__ == "__main__":
    main()
