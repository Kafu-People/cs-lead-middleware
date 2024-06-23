import re

from .tagging import build_tags


def to_e164(raw: str, default_cc: str = "+1") -> str | None:
    if not raw:
        return None
    n = re.sub(r"[^\d+]", "", str(raw))
    if not n.startswith("+"):
        n = default_cc + n.lstrip("0")
    return n


# Map a raw Tally webhook body into a SalesSmartly contact payload.
def transform(body: dict) -> dict:
    fields = {f.get("label"): f.get("value") for f in body.get("data", {}).get("fields", [])}
    hidden = body.get("data", {}).get("hidden", {}) or {}
    contact = {
        "name": (fields.get("Full name") or fields.get("Name") or "").strip(),
        "phone": to_e164(fields.get("Phone")),
        "email": (fields.get("Email") or "").strip().lower(),
        "region": fields.get("Region"),
        "service_type": fields.get("Service") or fields.get("Service type"),
        "message": fields.get("Message") or fields.get("Details"),
        "force_fail": bool(hidden.get("force_fail")),
    }
    contact["tags"] = build_tags(contact)
    return contact
