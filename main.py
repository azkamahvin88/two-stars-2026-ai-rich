import os

LINE = (
    "Two stars: I spent 2026 teaching an AI to make me rich; "
    "it learned to enter $2 contests, lose beautifully, and call it a portfolio."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
