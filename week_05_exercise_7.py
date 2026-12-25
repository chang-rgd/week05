# week_05_exercise_7.py - 課堂練習 7：使用 re.sub 與 re.fullmatch 清理、驗證並遮罩電話號碼

import re

phones = [
    "+886912-345-678",
    "+886 922 111 886",
    "0928 888-666",
    "0966-123-345",
]

# ① 開頭 +886 轉換成 0
step1 = [re.sub(r"^\+886[ -]?", "0", phone) for phone in phones]
print("①", step1)

# ② 刪掉數字以外的符號
step2 = [re.sub(r"[^0-9]", "", phone) for phone in step1]
print("②", step2)

# ③ 檢查清理前後是否為 09 開頭的 10 碼數字
print("③ 清理前", [re.fullmatch(r"09\d{8}", phone) is not None for phone in step1])
print("   清理後", [re.fullmatch(r"09\d{8}", phone) is not None for phone in step2])

# ④ 利用 count 只顯示末 4 碼
masked = [re.sub(r"\d", "*", phone, count=6) for phone in step2]
print("④", masked)
