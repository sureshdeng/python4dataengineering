import csv
import json
import re
from pathlib import Path
from typing import Any
from pydantic import BaseModel, Field, ValidationError
from typing import Literal

# model
LogLevel = Literal["INFO", "WARN", "ERROR", "DEBUG", "FATAL"]
class LogRecord(BaseModel):
    id: int
    level: LogLevel
    service: str
    msg: str
    duration_ms: int = 0


# components
class JSONLReader:
    def __init__(self, path: str):
        self.path = Path(path)

    def read(self) -> list[dict]:
        rows = []
        with self.path.open(encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    try:
                        rows.append(json.loads(line))
                    except json.JSONDecodeError:
                        pass
        return rows

class KeyNormalizer:
    ALIASES = {
            "message": "msg",
            "service_name":"service",
            "durationms":"duration_ms",
            }
    FIELDS = ["id", "level", "service", "msg", "duration_ms"]
    
    @staticmethod
    def _key(k: str) -> str:
        k = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", k.strip())
        k = re.sub(r"[\s\-]+", "_", k).lower()
        return KeyNormalizer.ALIASES.get(k,k)

    def normalize(self, raw: dict) -> dict:
        mapped = {self._key(k): v for k , v in raw.items()}
        return {f: mapped.get(f) for f in self.FIELDS}

class CSVWriter:
    def __init__(self, path: str, fields: list[str]):
        self.path = Path(path)
        self.fields = fields

    def write(self, rows: list[dict]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("w", newline = "", encoding = "utf-8") as f:
            w = csv.DictWriter(f, fieldnames = self.fields)
            w.writeheader()
            w.writerows(rows)

class JSONToCSVPipeline:
    def __init__(self,reader: JSONReader, normalizer: KeyNormalizer, writer: CSVWriter):
        self.reader = reader
        self.normalizer = normalizer
        self.writer =writer

    def run(self) -> None:
        raw = self.reader.read()
        normalized = [self.normalizer.normalize(r) for r in raw]

        #optional validation
        clean = []
        for row in normalized:
            try:
                clean.append(LogRecord(**row).model_dump())
            except ValidationError as e:
                print(f"skip invalid: {row} -> {e.errors()[0]["msg"]}")

        self.writer.write(clean)
        print(f"wrote {len(clean)} rows")


pipeline = JSONToCSVPipeline(
        reader = JSONLReader("data/logs.jsonl"),
        normalizer = KeyNormalizer(),
        writer = CSVWriter("output/logs.csv",KeyNormalizer.FIELDS),
        )
pipeline.run()


