import csv
import sys
from pathlib import Path

sys.path.insert(0, "code")
from main import load_records, make_dataset, peak_bytes, row_to_record, save_records


def stream_records(path, label_field="label"):
    with Path(path).open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        names = [name for name in reader.fieldnames or [] if name != label_field]
        for row in reader:
            yield row_to_record(row, names, label_field)


big = Path("big.csv")
if not big.exists():
    save_records(make_dataset(200_000), big)

print("load_records peak:  ", peak_bytes(lambda: load_records(big)))
print("stream_records peak:", peak_bytes(lambda: sum(1 for _ in stream_records(big))))
