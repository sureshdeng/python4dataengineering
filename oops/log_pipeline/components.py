import csv
import json
from pathlib import Path
from pydantic import ValidationError
from models import LogRecord


class CSVReader:
    """Reades a csv file into a list of dicts (all values are stings). """
    def __init__(self, path:str):
        self.path = Path(path)

    def read(self) -> list[dict[str, str]]:
        with self.path.open(encoding="utf-8-sig") as f:
            return list(csv.DictReader(f))

class RowValidator:
    """Validates raw dict rows against the LogRecord model."""
    def __init__(self, model: type[LogRecord] = LogRecord):
        self.model=model

    def validate(self, rows: list[dict[str, str]]) -> tuple[list[LogRecord], list[dict]]:
        valid: list[LogRecord] = []
        invalid: list[dict] = []

        for line_num, row in enumerate(rows, start=2):
            try:
                valid.append(self.model(**row))
            except ValidationError as e:
                invalid.append({
                    "line":line_num,
                    "data":row,
                    "errors":e.errors(),
                    })
        return valid, invalid

class Transformer:
    def filter_by_level(self, records: list[LogRecord], level: str)-> list[LogRecord]:
        return [r for r in records if r.level == level]

    def stats(self, records: list[LogRecord]) -> dict[str, int]:
        counts: dict[str, int] = {}
        for r in records:
            counts[r.level] = counts.get(r.level, 0) + 1
        return counts


class JSONWriter:
    def __init__(self, path: str):
        self.path = Path(path)

    def write_valid(self, records: list[LogRecord]) -> None:
        with self.path.open("w", encoding="utf=8") as f:
            for r in records:
                f.write(r.model_dump_json() + "\n")

    def write_invalid(self, rows: list[dict]) -> None:
        with self.path.open("w", encoding="utf-8") as f:
            for row in rows:
                f.write(json.dumps(row, default=str) + "\n")

class ConsoleReporter:
    def report(self, valid: list[LogRecord], invalid: list[dict]) -> None:
        print(f"Valid: {len(valid)} records")
        print(f"Invalid: {len(invalid)} records")
        for e in invalid:
            first = e["errors"][0]
            field = ".".join(str(p) for p in first["loc"])
            print(f"   line {e['line']}: {field} -> {first['msg']}")
            
