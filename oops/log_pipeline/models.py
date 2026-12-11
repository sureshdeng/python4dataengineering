from typing import Literal
from pydantic import BaseModel, Field

LogLevel = Literal["INFO","WARN", "ERROR", "DEBUG"]


class LogRecord(BaseModel):
    id: int = Field(gt=0)
    level: LogLevel
    service: str = Field(min_length = 1)
    msg: str = Field(min_length=1)
    duration_ms: int = Field(ge=0)


