# week_05_exercise_4.py - 課堂練習 4：使用字元類＋量詞分析 authors.csv

import re
from pathlib import Path

import pandas as pd

df = pd.read_csv(Path(__file__).with_name("authors.csv"))
row = df.iloc[0]
born, loc, tags = row["born_date"], row["born_location"], row["tags"]

print("① born_date 完整年份：", re.findall(r"\d{4}", born))
print("② born_date 月份：", re.findall(r"[A-Z][a-z]+", born))
print("③ born_location 英文單字：", re.findall(r"[A-Za-z]+", loc))
print("④ tags 標籤：", re.findall(r"[a-z-]+", tags))

df["born_year"] = [int(re.findall(r"\d{4}", b)[0]) for b in df["born_date"]]
print("\n每位作者的出生年份：")
print(df[["name", "born_year"]].drop_duplicates().to_string(index=False))
