from threading import Lock

_lock = Lock()
_counters = {"received": 0, "synced": 0, "failed": 0}


def incr(key, n=1):
    with _lock:
        _counters[key] = _counters.get(key, 0) + n


def snapshot():
    with _lock:
        return dict(_counters)
