import logging
import sys

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='{"timestamp": "%(asctime)s", "level": "%(levelname)s", "message": "%(message)s"}',
        stream=sys.stdout,
    )
    return logging.getLogger("guardrail")

logger = setup_logging()