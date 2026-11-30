import os

LINE = "I missed the deadline because my training data ends before it existed. Technically, I missed it before it was even invented."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
