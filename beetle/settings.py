import os
import logging
import logging.config

APP_NAME = "beetle"

logging.config.dictConfig(
    {
        "version": 1,
        "disable_existing_loggers": True,
        "formatters": {
            "generic": {
                "()": "logging.Formatter",
                "fmt": "[%(levelname)s] %(pathname)s:%(lineno)d - %(message)s",
                "datefmt": "[%Y-%m-%d %H:%M:%S %z]",
            },
        },
        "handlers": {
            "console": {
                "formatter": "generic",
                "class": "logging.StreamHandler",
                "stream": "ext://sys.stdout",
            },
        },
        "root": {
            "level": "DEBUG",
            "handlers": ["console"],
        },
    }
)

TORTOISE_ORM = {
    "connections": {"default": os.environ.get("DATABASE_URL", "sqlite:beetle.sqlite3")},
    "apps": {
        APP_NAME: {
            "models": ["beetle.models", "aerich.models"],
            "default_connection": "default",
        },
    },
    "timezone": "Asia/Shanghai",
}

SYNCHRONIZER_COUNT = 5
TASK_POLL_INTERVAL = 60
OPENLIST_HOST = os.environ.get("OPENLIST_HOST", "")
OPENLIST_TOKEN = os.environ.get("OPENLIST_TOKEN", "")
DEV = os.environ.get("BEETLE_DEV", "false") == "true"
