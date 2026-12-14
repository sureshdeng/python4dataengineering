import json
from datetime import date
from pathlib import Path

def extract_since(input_path: str, since: str, output_path: str) -> None:
    since_date = date.fromisoformat(since) # validates yyyymmdd raises on bad input
    kept = 0
    Path(output_path).parent.mkdir(parents=True, exists_ok=True)

    with Path(input_path).open(encoding="utf-8") as fin, \
            Path(output_path).open("w", encoding="utf-8") as fout:
        for line in fin:
            line = line.strip()
            if not line:
                continue
            row = json.loads(line)
            ts = row.get("ts") or row.get("timestamp")
            if not ts:
                continue
            if date.fromisoformat(ts[:10]) >= since_date:
                fout.write(json.dumps(row) + "\n")
                kept += 1

    print(f"extracted {kept} rows since {since} -> {output_path}")

            
