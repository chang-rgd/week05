# week_05_exercise_2.py - 課堂練習 2：讀取 authors.csv，去引號、統計各國作者數、找出最早出生作者

import re
from pathlib import Path

import pandas as pd

df = pd.read_csv(Path(__file__).with_name("authors.csv"))

print("① 作者：", df["name"].unique().tolist(), "共", df["name"].nunique(), "位")

df["quote_clean"] = [re.sub(r"[“”]", "", q) for q in df["quote"]]
print("② 去引號前：", df.loc[0, "quote"][:40])
print("   去引號後：", df.loc[0, "quote_clean"][:40])

authors = df.drop_duplicates("name").copy()
authors["country"] = [re.findall(r"[A-Z][^,]*$", loc)[0] for loc in authors["born_location"]]
print("③ 各國作者數：")
print(authors["country"].value_counts().to_string())

authors["born_year"] = [int(re.findall(r"\d{4}", b)[0]) for b in authors["born_date"]]
oldest = authors.loc[authors["born_year"].idxmin()]
print("④ 最早出生：", oldest["name"], oldest["born_year"])
