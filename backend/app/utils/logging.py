"""
Structured logging configuration for the AI Marketing Employee backend.

Usage anywhere in the codebase:
    from app.utils.logging import get_logger
    logger = get_logger(__name__)
"""

import logging
import sys
from datetime import datetime, timezone


class _StructuredFormatter(logging.Formatter):
    """Formats log records as human-readable structured lines."""

    LEVEL_COLORS = {
        "DEBUG":    "\033[36m",   # cyan
        "INFO":     "\033[32m",   # green
        "WARNING":  "\033[33m",   # yellow
        "ERROR":    "\033[31m",   # red
        "CRITICAL": "\033[35m",   # magenta
    }
    RESET = "\033[0m"

    def format(self, record: logging.LogRecord) -> str:
        ts = datetime.now(tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
        level = record.levelname
        color = self.LEVEL_COLORS.get(level, "")
        name = record.name.split(".")[-1]   # short module name

        msg = record.getMessage()
        if record.exc_info:
            msg += "\n" + self.formatException(record.exc_info)

        return f"{color}[{ts}] {level:<8s} | {name:<20s} | {msg}{self.RESET}"


def setup_logging(level: str = "INFO") -> None:
    """
    Call once at startup (from main.py) to configure root logger.
    Silences noisy third-party libraries.
    """
    root = logging.getLogger()
    root.setLevel(getattr(logging, level.upper(), logging.INFO))

    # Remove default handlers
    root.handlers.clear()

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(_StructuredFormatter())
    root.addHandler(handler)

    # Silence noisy libraries
    for noisy in ("httpx", "httpcore", "langchain", "openai", "groq"):
        logging.getLogger(noisy).setLevel(logging.WARNING)


def get_logger(name: str) -> logging.Logger:
    """Return a named logger (call after setup_logging)."""
    return logging.getLogger(name)
