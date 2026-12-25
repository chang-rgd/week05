# week_05_exercise_5.py - 課堂練習 5：使用中介字元分析 authors.csv

import re
from pathlib import Path

import pandas as pd

df = pd.read_csv(Path(__file__).with_name("authors.csv"))


def first_row(name):
    return df[df["name"] == name].iloc[0]


einstein = first_row("Albert Einstein")
monroe = first_row("Marilyn Monroe")
rowling = first_row("J.K. Rowling")

born = einstein["born_date"]
print("① 日：", re.findall(r"\b\d{1,2}\b", born))
print("② 開頭月份：", re.findall(r"^[A-Z][a-z]+", born))
print(
    "③ 國家：",
    re.findall(r"[A-Z][^,]*$", einstein["born_location"]),
    "／",
    re.findall(r"[A-Z][^,]*$", monroe["born_location"]),
)
print("④ 英文縮寫：", re.findall(r"[A-Z]\.", rowling["name"]))

print("   [對照] 沒加 \\b：", re.findall(r"\d{1,2}", born))
print("   [對照] 沒跳脫：", re.findall(r"[A-Z].", rowling["name"]))
