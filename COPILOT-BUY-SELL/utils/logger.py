
import logging
from config import LOG_LEVEL_SETTING

class CustomLogFormatter(logging.Formatter):
    def format(self, record):
        # Можно добавить дополнительные поля, если нужно
        fmt = "%(asctime)s - %(levelname)s - %(message)s"
        formatter = logging.Formatter(fmt)
        return formatter.format(record)

def get_logger(name="COPILOT_BUY_SELL"):
    logger = logging.getLogger(name)
    if LOG_LEVEL_SETTING == "DEBUG":
        logger.setLevel(logging.DEBUG)
    else:
        logger.setLevel(logging.INFO)
    handler = logging.StreamHandler()
    handler.setFormatter(CustomLogFormatter())
    if logger.hasHandlers():
        logger.handlers.clear()
    logger.addHandler(handler)
    logger.propagate = False
    return logger