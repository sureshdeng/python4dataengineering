import json
from pathlib import Path
from dataclasses import dataclass

VALID_LEVELS = {"WARN", "ERROR", "DEBUG", "INFO"}


@dataclass
class LogRecordValidator:
    level: str
    service: str
    msg: str
    duration_ms: int = 0

    def __post_init__(self):
        if not isinstance(self.level, str):
            raise TypeError(f"level must be str, got {type(self.level).__name__}")
        if self.level not in VALID_LEVELS:                       # fixed typo
            raise ValueError(f"invalid level: {self.level!r}")
        if not isinstance(self.service, str) or not self.service.strip():
            raise ValueError("service must be a non-empty str")
        if not isinstance(self.duration_ms, int) or isinstance(self.duration_ms, bool):
            raise TypeError(f"duration_ms must be int, got {type(self.duration_ms).__name__}")
        if self.duration_ms < 0:
            raise ValueError(f"duration_ms must be >= 0, got {self.duration_ms}")


def load_json_data(path: str) -> tuple[list[LogRecordValidator], list[dict]]:
    valid, errors = [], []
    with Path(path).open() as f:
        for lineno, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                raw = json.loads(line)
                valid.append(LogRecordValidator(**raw))
            except (json.JSONDecodeError, TypeError, ValueError) as e:
                errors.append({
                    "line": lineno,
                    "type": type(e).__name__,
                    "error": str(e),
                    "raw": line,
                })
    return valid, errors


if __name__ == "__main__":
    valid, errors = load_json_data("logs.jsonl")
    print(f"valid: {len(valid)} records, errors: {len(errors)} lines")
    for e in errors[:5]:
        print(f"  line {e['line']} [{e['type']}]: {e['error']}")
