# week_05_exercise_3.py - 課堂練習 3：使用正規表達式字元類分析 authors.csv

import re
from pathlib import Path

import pandas as pd

df = pd.read_csv(Path(__file__).with_name("authors.csv"))
row = df.iloc[0]
born, loc, tags, quote = row["born_date"], row["born_location"], row["tags"], row["quote"]

print("① born_date 所有數字：", re.findall(r"[0-9]", born))
print("② born_location 所有大寫字母：", re.findall(r"[A-Z]", loc))
print("③ tags 非小寫字母字元：", re.findall(r"[^a-z]", tags))
print("④ quote 所有標點符號：", re.findall(r"[^\w\s]", quote))
