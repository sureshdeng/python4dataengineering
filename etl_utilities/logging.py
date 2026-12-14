import logging
import sys
from config import settings

_configured = False

def _configure() -> None:
    global _configured
    if _configured:
        return
    logging.basicConfig(
            level = getattr(logging, settings.log_level),
            format = "%(asctime)s %(levelname)-7s %(name)s: %(message)s",
            datefmt = "%Y-%m-%d %H:%M:%S",
            stream = sys.stderr,
            force = True, #reconfugure even in another lib set it up
            )
    _configured = True


def get_logger(name: str) -> logging.Logger:
    _configure()
    return logging.getLogger(name)

