# week_05_exercise_6.py - 課堂練習 6：爬取 Albert Einstein 作者頁並萃取出生年、介紹年份、去世年、享年
# 來源：http://quotes.toscrape.com/author/Albert-Einstein/

import re

import requests
from bs4 import BeautifulSoup

URL = "http://quotes.toscrape.com/author/Albert-Einstein/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CourseBot/1.0 (A130E113 Week05)"
}

resp = requests.get(URL, headers=HEADERS, timeout=10)
resp.raise_for_status()
soup = BeautifulSoup(resp.text, "html.parser")

born_text = soup.select_one("span.author-born-date").get_text(strip=True)
desc = soup.select_one("div.author-description").get_text(strip=True)
print("born_text =", repr(born_text))
print("desc =", repr(desc[:30] + " …"), f"（共 {len(desc)} 字）")

born = int(re.findall(r"\d{4}", born_text)[0])
print("①", born)

years = sorted(set(re.findall(r"\b\d{4}\b", desc)))
print("②", years)

death_part = re.findall(r"death in \d{4}", desc)[0]
died = int(re.findall(r"\d{4}", death_part)[0])
print("③", died, f"（對照 max(years)={max(years)} 為引用年份）")

print("④", died - born)
