import logging
from pathlib import Path

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

app_handler = logging.FileHandler(LOG_DIR / "app.log", mode="w")
error_handler = logging.FileHandler(LOG_DIR / "errors.log", mode="w")

app_handler.setLevel(logging.DEBUG)
error_handler.setLevel(logging.ERROR)


formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(message)s"
)

app_handler.setFormatter(formatter)
error_handler.setFormatter(formatter)


logger.addHandler(app_handler)
logger.addHandler(error_handler)


logger.debug("DEBUG")
logger.info("INFO")
logger.warning("WARNING")
logger.error("ERROR")
logger.critical("CRITICAL")