import json
import os
from datetime import datetime

PATH = os.getenv("DEADLETTER_PATH", "deadletter.jsonl")


def store(contact: dict, error: str):
    record = {"ts": datetime.utcnow().isoformat(), "contact": contact, "error": error}
    with open(PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
