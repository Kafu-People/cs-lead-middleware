import json
import logging
import sys


class JsonFormatter(logging.Formatter):
    def format(self, record):
        data = {"level": record.levelname, "msg": record.getMessage(), "logger": record.name}
        if record.args and isinstance(record.args, dict):
            data.update(record.args)
        return json.dumps(data)


def get_logger(name="lead-middleware"):
    logger = logging.getLogger(name)
    if not logger.handlers:
        h = logging.StreamHandler(sys.stdout)
        h.setFormatter(JsonFormatter())
        logger.addHandler(h)
        logger.setLevel(logging.INFO)
    return logger
