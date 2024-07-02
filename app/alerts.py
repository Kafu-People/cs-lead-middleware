import httpx
from .config import settings
from .logging_setup import get_logger

log = get_logger()


async def alert_failed_lead(contact: dict, error: str):
    text = f":rotating_light: Lead failed to sync: {contact.get('name')} / {contact.get('phone')} - {error}"
    log.error("lead_sync_failed", {"contact": contact, "error": error})
    if settings.SLACK_WEBHOOK:
        try:
            async with httpx.AsyncClient(timeout=5.0) as c:
                await c.post(settings.SLACK_WEBHOOK, json={"text": text})
        except Exception:  # noqa: BLE001
            log.error("slack_alert_failed", {"contact": contact.get("phone")})
