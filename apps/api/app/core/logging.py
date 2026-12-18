"""Structured PII-safe logging utilities."""

import json
import logging
from datetime import UTC, datetime
from typing import Any

PROHIBITED_LOG_KEYS = frozenset(
    {"phone", "phone_e164", "email", "token", "access_token", "password", "secret", "card"}
)


def sanitize_log_context(payload: dict[str, Any]) -> dict[str, Any]:
    """Redact prohibited PII/secret keys before emitting structured logs."""
    sanitized: dict[str, Any] = {}
    for key, value in payload.items():
        if key.lower() in PROHIBITED_LOG_KEYS:
            sanitized[key] = "[REDACTED]"
        elif isinstance(value, dict):
            sanitized[key] = sanitize_log_context(value)
        else:
            sanitized[key] = value
    return sanitized


class JsonFormatter(logging.Formatter):
    """Format log records as single-line JSON for operational observability."""

    def format(self, record: logging.LogRecord) -> str:
        log_entry: dict[str, Any] = {
            "timestamp": datetime.now(UTC).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        context = getattr(record, "context", None)
        if isinstance(context, dict):
            log_entry["context"] = sanitize_log_context(context)
        return json.dumps(log_entry, default=str)


def configure_logging(level: str = "INFO") -> None:
    """Configure root logger with structured JSON output."""
    root = logging.getLogger()
    root.setLevel(level.upper())
    if not root.handlers:
        stream_handler = logging.StreamHandler()
        stream_handler.setFormatter(JsonFormatter())
        root.addHandler(stream_handler)
    else:
        for existing_handler in root.handlers:
            existing_handler.setFormatter(JsonFormatter())
