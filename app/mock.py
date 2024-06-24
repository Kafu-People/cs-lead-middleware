"""In-memory SalesSmartly used when no real key is configured, so the success
path (sync + AI-bot trigger) works offline for demos."""
from datetime import datetime

_contacts = []
_bot_messages = []


def push_contact(contact: dict) -> dict:
    cid = f"c_{len(_contacts) + 1}"
    record = {"id": cid, "synced_at": datetime.utcnow().isoformat(), **contact}
    _contacts.append(record)
    return record


def trigger_bot(contact_id: str, text: str) -> dict:
    msg = {"contact_id": contact_id, "text": text, "at": datetime.utcnow().isoformat()}
    _bot_messages.append(msg)
    return msg


def synced():
    return list(reversed(_contacts))


def bot_messages():
    return list(reversed(_bot_messages))
