import csv
import json
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Record:
    features: tuple[float, ...]
    label: int

def row_to_record(row, feature_names, label_field="label"):
    if label_field not in row:
        raise ValueError(f"missing label field: {label_field}")
    extra = set(row) - set(feature_names) - {label_field}
    if extra:
        raise ValueError(f"unexpected fields: {sorted(extra)}")
    missing = [name for name in feature_names if name not in row]
    if missing:
        raise ValueError(f"missing fields: {missing}")
    features = tuple(float(row[name]) for name in feature_names)
    return Record(features, int(row[label_field]))

def load_records(path, label_field="label"):
    path = Path(path)
    if path.suffix == ".json":
        rows = json.loads(path.read_text(encoding="utf-8"))
    elif path.suffix == ".csv":
        with path.open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
    else:
        raise ValueError(f"unsupported file type: {path.suffix}")
    if not rows:
        return []
    feature_names = [name for name in rows[0] if name != label_field]
    return [row_to_record(row, feature_names, label_field) for row in rows]

print(load_records("demo.csv"))
print(load_records("demo.json"))
