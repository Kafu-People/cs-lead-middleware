# lead-middleware

Backend middleware that sits between **Tally** and **SalesSmartly** (and other
SaaS tools) when no off-the-shelf Zap/Make scenario covers the logic. It
receives webhooks, transforms payloads, calls downstream APIs with retries and
structured logging, and alerts on failed leads via Slack/email.

## Why
SalesSmartly can't always do everything directly. This is the glue: webhook in,
mapped + validated, pushed downstream, retried on failure, never silently lost.

## Features
- FastAPI webhook handler
- Payload transform + validation
- Retry with exponential backoff + jitter
- Structured JSON logging
- Dead-letter store for failed leads
- Slack / email alerts on failure

## Run
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```
