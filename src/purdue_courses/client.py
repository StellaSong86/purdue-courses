import time

def get_with_retry(session, url, params=None):
    """Send a GET request and retry the same URL if the API rate-limits it."""
    for attempt in range(3):
        reply = session.get(url, params=params, timeout=15)

        if reply.status_code != 429 or attempt == 2:
            reply.raise_for_status()
            return reply

        wait_seconds = int(reply.headers.get("Retry-After", "1"))
        time.sleep(wait_seconds)