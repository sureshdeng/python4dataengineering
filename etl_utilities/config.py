import os
from dataclasses import dataclass, field
from pathlib import Path

def _env(key: str, default: str) -> str:
    return os.getenv(key, default)

@dataclass(frozen=True)
class Settings:
    input_dir: Path = field(default_factory = lambda: Path(_env("ETL_INPUT_DIR", "data")))
    output_dir: Path = field(default_factory=lambda: Path(_env("ETL_OUTPUT_DIR", "output")))
    log_level: str = field(default_factory=lambda: _env("ETL_LOG_LEVEL", "INFO"))
    batch_size: int = field(default_factory = lambda: int(_env("ETL_BATCH_SIZE", "1000")))
    max_retries: int = field(default_factory=lambda: int(_env("ETL_MAX_RETRIES", "3")))

    def __post_init__(self):
        if self.batch_size <= 0:
            raise ValueError("batch_size must be > 0")
        if self.log_level not in {"DEBUG", "INFO", "WARNING", "ERROR"}:
            raise ValueError(f"bad log_level: {self.log_level}")

settings = Settings()
## usages 
## from etl_utils.config import settings
##print(settings.output_dir)
