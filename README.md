# 🕷️ Web Scraping Projects

Python web scrapers that automatically collect public data from websites
and export it into clean, structured CSV files (ready for Excel or
Google Sheets).

Built with **Python 3**, **Requests**, and **BeautifulSoup4**.

---

## 📦 Projects

### 1. E-Commerce Catalog Scraper — `books_catalog_scraper.py`

A full-catalog crawler for [books.toscrape.com](https://books.toscrape.com/)
(a sandbox website created specifically for scraping practice).

- Automatically follows pagination through **all 50 pages**
- Collects **1,000 products**: title, price, star rating, stock
  availability, product URL
- Converts word-based ratings ("Three") into numbers (3)
- Polite scraping: request delays (`time.sleep`) and timeouts so the
  server is never hammered
- Output: `books.csv` (1,000 rows)

**Run it:**
```bash
pip install requests beautifulsoup4
python books_catalog_scraper.py
```

### 2. Quotes Dataset Extractor — `quotes_dataset_scraper.py`

A multi-page data extractor for [quotes.toscrape.com](https://quotes.toscrape.com/).

- Crawls **all 10 pages** automatically (next-page detection)
- Extracts **100 records**: quote text, author, topic tags
- Combines multiple tags into one clean structured field
- Rate-limited requests; output: `quotes_dataset.csv`

**Run it:**
```bash
python quotes_dataset_scraper.py
```

---

## 🛠️ Skills demonstrated

- HTML parsing with BeautifulSoup and CSS selectors
- Multi-page crawling / pagination handling
- Data structuring and CSV export
- Polite scraping: delays, timeouts, error handling
- Python fundamentals: loops, functions, dictionaries, lists

## 🌱 Currently learning

Selenium & Playwright (JavaScript-rendered sites), JSON APIs,
pandas for data analysis.

---

*All target sites in this repository are official practice sandboxes
that explicitly permit scraping.*
