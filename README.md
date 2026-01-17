# Book Store Web Scraping & Price Analysis (Python + Excel)

## Overview
This project scrapes book data from an online catalogue and analyses how prices vary across different rating levels. The goal is to demonstrate end‑to‑end skills in web scraping, data cleaning, and basic exploratory data analysis using Excel charts and pivot tables.

## Dataset & Source
- Website: https://books.toscrape.com (practice site for web scraping)
- Pages scraped: 5 catalogue pages (page 1–5)
- Final dataset size: 100 books
- Key fields:
  - `title` – book title
  - `price` – book price (numeric, in pounds)
  - `rating` – star rating converted to numeric scale (1–5)

## Tech Stack
- **Language:** Python  
- **Libraries:** requests, BeautifulSoup, pandas  
- **Tools:** Microsoft Excel (PivotTables, charts)

## Project Steps

1. **Web Scraping**
   - Used `requests` to download HTML from 5 catalogue pages.
   - Parsed HTML with `BeautifulSoup` and extracted:
     - title (`h3 > a` tag)
     - price (`p.price_color`)
     - rating (`p.star-rating` class)

2. **Data Cleaning (pandas)**
   - Removed currency symbols and encoding characters from `price_raw` and converted to numeric `price`.
   - Mapped textual ratings ("One"–"Five") to numeric scores 1–5.
   - Saved cleaned dataset as `books_pages1_5_clean.csv`.

3. **Excel Analysis**
   - Built PivotTable 1: **Book Count by Rating** (rating vs count of titles).
   - Built PivotTable 2: **Average Price by Rating** (rating vs average price).
   - Created two column charts:
     - “Book Count by Rating”
     - “Average Price by Rating”

## Key Insights
- In the sample of 100 books, rating 3 has the highest count of titles, followed by ratings 1 and 2, while ratings 4 and 5 have slightly fewer books.
- Average prices by rating are fairly close, ranging roughly between £30 and £37, with 3‑star books being the most expensive on average and 5‑star books the cheapest in this sample.

## Files in this Repository
- `books_scraper.py` – scrapes one page (20 books) for initial testing.
- `books_multi_page.py` – scrapes 5 pages (~100 books) and creates the cleaned CSV.
- `books_pages1_5_clean.csv` – cleaned dataset used for analysis.
- `books_100_analysis.xlsx` – Excel file containing PivotTables and charts.
- `README.md` – project documentation.

## How to Run

1. Clone or download this repository.

2. Install requirements:
   pip install requests beautifulsoup4 pandas

3. Run the multi‑page scraper:
   python books_multi_page.py

4. Open `books_pages1_5_clean.csv` in Excel (or `books_100_analysis.xlsx`) to reproduce the PivotTables and charts or create your own analysis.



