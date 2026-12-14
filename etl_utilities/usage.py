from logging import get_logger

log = get_logger(__name__)
log.info("starting extract")
log.warning("row 5 has no timestamp")
log.exception("failed to write")

