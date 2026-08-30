"""
========================================================
  PROJECT 2: QUOTES DATASET EXTRACTOR
  Target: quotes.toscrape.com (practice sandbox site)
  What it does:
    - Crawls all 10 pages automatically (pagination)
    - Extracts: quote text, author, topic tags
    - Joins multiple tags into one clean field
    - Saves to quotes_dataset.csv for Excel/Sheets
  Run:  python3 quotes_dataset_scraper.py
========================================================
"""

import requests
import csv
import time
from bs4 import BeautifulSoup
from urllib.parse import urljoin


def main():
    rows = []
    url = "https://quotes.toscrape.com/"
    page = 1

    while url:
        response = requests.get(url, timeout=20)
        soup = BeautifulSoup(response.text, "html.parser")

        for quote in soup.select("div.quote"):
            text = quote.select_one("span.text").get_text(strip=True)
            author = quote.select_one("small.author").get_text(strip=True)
            tags = ", ".join(
                tag.get_text(strip=True)
                for tag in quote.select("div.tags a.tag")
            )
            rows.append([text, author, tags])

        print(f"Page {page} scraped - {len(rows)} quotes so far")

        next_button = soup.select_one("li.next a")
        url = urljoin(url, next_button["href"]) if next_button else None
        page += 1
        time.sleep(0.3)

    with open("quotes_dataset.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["quote", "author", "tags"])
        writer.writerows(rows)

    print(f"\nFinished: {len(rows)} quotes saved to quotes_dataset.csv")


if __name__ == "__main__":
    main()
