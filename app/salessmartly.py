import httpx
from .config import settings
from . import mock


async def push_contact(contact: dict) -> dict:
    if settings.MOCK:
        # Allow demos to force a failure to exercise the retry/dead-letter path.
        if contact.get("force_fail"):
            raise RuntimeError("forced failure (demo)")
        return mock.push_contact(contact)
    headers = {"Authorization": f"Bearer {settings.SALESSMARTLY_KEY}"}
    async with httpx.AsyncClient(timeout=8.0) as client:
        resp = await client.post(f"{settings.SALESSMARTLY_URL}/contacts",
                                 json=contact, headers=headers)
        resp.raise_for_status()
        return resp.json()


# Challenge 3: trigger the SalesSmartly AI bot to send the first follow-up.
async def trigger_bot(contact_id: str, text: str) -> dict:
    if settings.MOCK:
        return mock.trigger_bot(contact_id, text)
    headers = {"Authorization": f"Bearer {settings.SALESSMARTLY_KEY}"}
    async with httpx.AsyncClient(timeout=8.0) as client:
        resp = await client.post(
            f"{settings.SALESSMARTLY_URL}/contacts/{contact_id}/messages",
            json={"author": "bot", "text": text, "trigger_bot": True}, headers=headers)
        resp.raise_for_status()
        return resp.json()
