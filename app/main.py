import json
import os
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from functools import partial
from .transform import transform
from .salessmartly import push_contact, trigger_bot
from .retry import with_retry
from .alerts import alert_failed_lead
from .deadletter import store, PATH
from .config import settings
from .logging_setup import get_logger
from . import metrics, mock

app = FastAPI(title="lead-middleware")
log = get_logger()


def first_followup(contact: dict) -> str:
    name = (contact.get("name") or "there").split(" ")[0]
    topic = (contact.get("service_type") or "your enquiry").lower()
    return (f"Hi {name}, thanks for your enquiry about {topic}. "
            f"I'm the SalesSmartly assistant — could you share a few more details so we can help?")


@app.post("/webhook/tally")
async def webhook(request: Request):
    body = await request.json()
    contact = transform(body)
    metrics.incr("received")
    if not contact["phone"] and not contact["email"]:
        return {"ok": False, "reason": "missing contact"}

    try:
        result = await with_retry(partial(push_contact, contact),
                                  max_retries=settings.MAX_RETRIES)
        metrics.incr("synced")
        # Challenge 3: trigger the AI bot's first follow-up message.
        await trigger_bot(result.get("id"), first_followup(contact))
        log.info("lead_synced", {"phone": contact["phone"], "tags": contact["tags"]})
        return {"ok": True, "id": result.get("id"), "tags": contact["tags"]}
    except Exception as exc:  # noqa: BLE001
        metrics.incr("failed")
        store(contact, str(exc))
        await alert_failed_lead(contact, str(exc))
        return {"ok": False, "reason": "downstream_failed"}


@app.get("/stats")
def stats():
    return metrics.snapshot()


@app.get("/synced")
def synced():
    return {"contacts": mock.synced(), "bot_messages": mock.bot_messages()}


@app.get("/deadletter")
def deadletter():
    if not os.path.exists(PATH):
        return []
    with open(PATH, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


@app.get("/health")
def health():
    return {"ok": True}


# Serve the ops dashboard at the root. API routes above take priority.
_web = os.path.join(os.path.dirname(__file__), "..", "web")
app.mount("/", StaticFiles(directory=_web, html=True), name="web")
