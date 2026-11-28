from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
import json

VALID_LEVELS = {'INFO', 'WARN', 'ERROR', 'DEBUG'}
print(type(VALID_LEVELS))
@dataclass
class LogRecord:
    level: str
    service: str
    msg: str
    duration_ms: int=0
    tags: list = field(default_factory=list)

    def __post_init__(self):
        if not isinstance(self.level, str):
            raise TypeError(f"level must be str, got {type(self.level).__name__}")
        if self.level not in VALID_LEVELS:
            raise ValueError(f"invalid level: {self.level!r}")
        if not isinstance(self.service, str) or not self.service:
            raise ValueError("service must be a non-empty str")
        if not isinstance(self.duration_ms, int) or self.duration_ms < 0:
            raise ValueError(f"duration_ms must be a non-negative int, got {self.duration_ms!r}")



def load_logs_lenient(path: str) -> tuple[list[LogRecord], list[dict]]:
    """return (valid_records, errors). never raises on bad rows."""
    valid, errors = [],[]
    with Path(path).open() as f:
        for lineno, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                raw = json.loads(line)
                valid.append(LogRecord(**raw))
            except Exception as e:
                errors.append({"line":lineno, "error": str(e), "raw": line})
    return valid, errors

valid, errors = load_logs_lenient("logs.jsonl")
print(f"{len(valid)} valid, {len(errors)} bad")
print("printing errors/n")
for e in errors[:5]:
    print(e["line"], e["error"])
