"""Auto-tagging: turn raw answers into SalesSmartly tags (Canada, Business,
High Intent, ...)."""
import re

COUNTRY = [
    (re.compile(r"canada|toronto|vancouver|montreal|ontario|quebec", re.I), "Canada"),
    (re.compile(r"united states|\busa?\b|new york|california|texas", re.I), "United States"),
    (re.compile(r"united kingdom|\buk\b|london|england", re.I), "United Kingdom"),
    (re.compile(r"china|shenzhen|beijing|shanghai|hong kong", re.I), "China"),
    (re.compile(r"uae|dubai|emirates", re.I), "UAE"),
]
BUSINESS = re.compile(r"business|company|corporate|commercial|startup|llc|enterprise|b2b", re.I)
HIGH = re.compile(r"urgent|asap|today|now|pay|payment|contract|sign|hire|retain|deadline|court", re.I)


def region_tag(region: str) -> str:
    for rx, label in COUNTRY:
        if rx.search(region or ""):
            return label
    return (region or "").strip().title()


def build_tags(contact: dict) -> list:
    text = f"{contact.get('service_type') or ''} {contact.get('message') or ''}"
    tags = ["Source: Tally", "Via: Middleware"]
    if contact.get("region"):
        tags.append(region_tag(contact["region"]))
    if contact.get("service_type"):
        tags.append(f"Service: {contact['service_type'].strip().title()}")
    if BUSINESS.search(text):
        tags.append("Business")
    if HIGH.search(text):
        tags.append("High Intent")
    elif contact.get("phone") and contact.get("service_type"):
        tags.append("Medium Intent")
    # de-dup, keep order
    seen, out = set(), []
    for t in tags:
        if t not in seen:
            seen.add(t)
            out.append(t)
    return out
