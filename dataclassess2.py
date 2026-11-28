from dataclasses import dataclass, field, asdict
from datetime import datetime


@dataclass

class LogRecord:
    level: str
    service: str
    msg: str
    duration_ms: int=0
    tags: list = field(default_factory=list)
    ts: datetime=field(default_factory=datetime.utcnow)

record = LogRecord(level="ERROR", service="paymentss", msg = "timeout", duration_ms=1500)
print(record)
print(asdict(record))


