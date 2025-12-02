"""
Minimal Loki logger shim so application code can depend on a stable API
even when Loki is not configured locally.
"""
from __future__ import annotations

import logging

logger = logging.getLogger("loki")


def log_to_loki(event_name: str, message: str) -> None:
    """
    Send a log entry to Loki.

    Since this project might run without an actual Loki backend, we just
    emit to the standard logger. Integrations can replace this module with
    a real client later without changing call sites.
    """
    logger.info("%s :: %s", event_name, message)

