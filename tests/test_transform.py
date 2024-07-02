from app.transform import transform, to_e164


def test_e164():
    assert to_e164("0712-345-678") == "+1712345678"


def test_transform_maps_fields():
    body = {"data": {"fields": [
        {"label": "Full name", "value": "Jane Doe"},
        {"label": "Phone", "value": "555 100 2000"},
        {"label": "Region", "value": "Toronto"},
        {"label": "Service", "value": "Business immigration"},
    ]}}
    out = transform(body)
    assert out["name"] == "Jane Doe"
    assert out["service_type"] == "Business immigration"
    assert "Source: Tally" in out["tags"]
    assert "Canada" in out["tags"]      # region -> country tag
    assert "Business" in out["tags"]    # business keyword
