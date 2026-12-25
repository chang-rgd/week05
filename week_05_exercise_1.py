# week_05_exercise_1.py - 課堂練習 1：爬取 Quotes to Scrape 首頁名言與作者資訊並存成 authors.csv
# 來源：http://quotes.toscrape.com/

import time
from pathlib import Path
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

URL = "http://quotes.toscrape.com/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CourseBot/1.0 (A130E113 Week05)"
}


def get_soup(url):
    resp = requests.get(url, headers=HEADERS, timeout=10)
    resp.raise_for_status()
    return BeautifulSoup(resp.text, "html.parser")


home = get_soup(URL)
cards = home.select("div.quote")
print(f"[Step 1] 首頁找到 {len(cards)} 張名言卡片")

authors = {}
rows = []
for card in cards:
    quote = card.select_one("span.text").get_text(strip=True)
    tags = ";".join(t.get_text(strip=True) for t in card.select("a.tag"))
    link = urljoin(URL, card.select_one("span a").get("href"))

    if link not in authors:
        page = get_soup(link)
        authors[link] = {
            "name": page.select_one("h3.author-title").get_text(strip=True),
            "born_date": page.select_one("span.author-born-date").get_text(strip=True),
            "born_location": page.select_one("span.author-born-location").get_text(strip=True),
            "description": page.select_one("div.author-description").get_text(strip=True),
        }
        print(f"[Step 2] 抓作者頁：{authors[link]['name']}")
        time.sleep(0.5)

    rows.append({**authors[link], "quote": quote, "tags": tags})

df = pd.DataFrame(rows)
output_filepath = Path(__file__).with_name("authors.csv")
df.to_csv(output_filepath, index=False, encoding="utf-8-sig")
print(f"[OK] 已存檔：{output_filepath.name} 共 {len(df)} 筆")
