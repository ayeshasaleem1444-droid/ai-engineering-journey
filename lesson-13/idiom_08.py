import csv
import json
from pathlib import Path

rows = [
    {"text": "great movie", "label": 1, "score": 0.93},
    {"text": "bad movie", "label": 0, "score": 0.12},
]

folder = Path("idiom_08_data")
folder.mkdir(exist_ok=True)

json_path = folder / "rows.json"
json_path.write_text(json.dumps(rows), encoding="utf-8")
from_json = json.loads(json_path.read_text(encoding="utf-8"))
print(from_json == rows, from_json[0]["label"], type(from_json[0]["label"]).__name__)

csv_path = folder / "rows.csv"
with csv_path.open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=["text", "label", "score"])
    writer.writeheader()
    writer.writerows(rows)
with csv_path.open(newline="", encoding="utf-8") as handle:
    from_csv = list(csv.DictReader(handle))
print(from_csv[0], type(from_csv[0]["label"]).__name__)

ranked = sorted(rows, key=lambda row: row["score"], reverse=True)
print([row["text"] for row in ranked])
best = max(rows, key=lambda row: row["score"])
print(best["text"])
