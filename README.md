# lead-middleware

Backend middleware that sits between **Tally** and **SalesSmartly** (and other
SaaS tools) when no off-the-shelf Zap/Make scenario covers the logic. It
receives webhooks, transforms payloads, calls downstream APIs with retries and
structured logging, and alerts on failed leads via Slack/email.

## Why
