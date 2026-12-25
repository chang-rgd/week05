# week_05_exercise_8.py - 課堂練習 8：使用具名分組解析 w05.log

import re
from pathlib import Path

import pandas as pd

LOG_PATH = Path(__file__).with_name("w05.log")
LOG_PATTERN = r"(?P<level>[A-Z]+) (?P<date>\d{4}-\d{2}-\d{2}): (?P<message>.+)"

with open(LOG_PATH, encoding="utf-8") as f:
    lines = f.read().splitlines()

rows = []
for line in lines:
    m = re.fullmatch(LOG_PATTERN, line)
    if m is None:
        print("[SKIP]", line)
        continue
    rows.append(m.groupdict())

print("①", rows[3])

df = pd.DataFrame(rows)
print("②", df.shape)
print(df.to_string())

print("③", df["level"].value_counts().to_dict())
print("  ", df[df["level"] == "ERROR"]["message"].tolist())
