import csv
import json
from pathlib import Path

def parse_jsonl(path: str) -> list[dict]:
    records = []
    with Path(path).open(encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return records

def write_csv(records: list[dict], path: str, fields: list[str]) -> None:
    with Path(path).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)

def run(in_path: str, out_path: str) -> None:
    raw_rows = parse_jsonl(in_path)
    normalized = [normalize_record(r) for r in raw_rows]
    write_csv(normalized, out_path, CANONICAL_FIELDS)

if __name__ == "__main__":
    run("data/logs.jsonl", "output/logs.csv")
    
