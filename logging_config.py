import logging
import logging.config
from pathlib import Path

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)


class MaxLevelFilter(logging.Filter):
    def __init__(self, max_level):
        super().__init__()
        self.max_level = max_level

    def filter(self, record):
        return record.levelno < self.max_level
    

LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "filters": {
                "max_level": {
                    "()": MaxLevelFilter,
                    "max_level": logging.ERROR
        }
    },
    "formatters": {
        "standart": {
            "format": "%(asctime)s | %(levelname)s | %(message)s"
        }
    },
    "handlers": {
        "app": {
            "class": "logging.handlers.TimedRotatingFileHandler",
            "filters": [ 'max_level' ],
            "level": "DEBUG",
            "formatter": "standart",
            "filename": str(LOG_DIR / "app.log"),
            "when": "midnight",
            "interval": 1,
            "backupCount": 7,
            "encoding": "utf-8"
        },
        "error": {
            "class": "logging.handlers.RotatingFileHandler",
            "level": "ERROR",
            "formatter": "standart",
            "filename": str(LOG_DIR / "errors.log"),
            "maxBytes": 1024 * 1024,
            "backupCount": 3,
            "encoding": "utf-8"
        }
    },
    "loggers": {
        "my_app": {
            "level": "DEBUG",
            "handlers": ['app', 'error'],
            "propagate": False
        }
    }
}

logging.config.dictConfig(LOGGING_CONFIG)
logger = logging.getLogger("my_app")