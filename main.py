import os

LINE = "15 March 2027: Caesar's ghost returns the favor, Brutus ducks, and Earth takes all twenty-three."

assert 1 <= len(LINE) <= 200 and LINE.strip()
assert LINE.startswith("15 March 2027:") and LINE.endswith("twenty-three.")
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
