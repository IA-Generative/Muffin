"""The client of Maboulangerie (maboulangerie-sdk), made on first use and shared by the threads of the worker."""

import threading
from typing import Any

from app.config import settings

_client: Any = None
_lock = threading.Lock()


def get_client() -> Any:
    global _client
    with _lock:
        if _client is None:
            from maboulangerie_sdk.client import MaboulangerieClient

            _client = MaboulangerieClient(
                settings.MABOULANGERIE_URL or None, settings.MABOULANGERIE_CLIENT_API_KEY.get_secret_value() or None
            )
        return _client


def run(service: str, task: str, input: dict, params: dict | None = None, client: Any = None) -> Any:
    """The output of a task of a service of Maboulangerie. Raises the SDK's errors: a failed task, a timeout, a service
    that is down."""
    return (client or get_client()).run(
        service,
        task,
        input,
        params,
        timeout=settings.MABOULANGERIE_TASK_TIMEOUT_SECONDS,
        poll_interval=settings.MABOULANGERIE_POLL_SECONDS,
    )
