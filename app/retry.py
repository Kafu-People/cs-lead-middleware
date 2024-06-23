import asyncio
import random


async def with_retry(fn, *, max_retries=4, base=0.5, factor=2.0):
    """Run async fn with exponential backoff + jitter. Re-raises after max."""
    attempt = 0
    while True:
        try:
            return await fn()
        except Exception as exc:  # noqa: BLE001
            attempt += 1
            if attempt > max_retries:
                raise
            delay = base * (factor ** (attempt - 1)) + random.uniform(0, 0.3)
            await asyncio.sleep(delay)
            last = exc  # noqa: F841
