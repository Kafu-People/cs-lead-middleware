import os


class Settings:
    SALESSMARTLY_URL = os.getenv("SALESSMARTLY_URL", "https://api.salessmartly.com/v1")
    SALESSMARTLY_KEY = os.getenv("SALESSMARTLY_KEY", "")
    SLACK_WEBHOOK = os.getenv("SLACK_WEBHOOK", "")
    ALERT_EMAIL = os.getenv("ALERT_EMAIL", "ops@example.com")
    MAX_RETRIES = int(os.getenv("MAX_RETRIES", "4"))
    # Use the in-memory mock unless a real key is set.
    MOCK = not SALESSMARTLY_KEY or SALESSMARTLY_KEY == "demo"


settings = Settings()
