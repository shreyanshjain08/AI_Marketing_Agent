"""
Input sanitization utilities — protects against prompt injection,
excessive input, and invalid characters.
"""

import re
import logging

logger = logging.getLogger(__name__)

# Patterns that look like prompt injection attempts
_INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?(previous|above|prior)\s+instructions?",
    r"forget\s+everything",
    r"you\s+are\s+now\s+a",
    r"act\s+as\s+(if\s+you\s+(are|were)|a)",
    r"system\s*:\s*",
    r"<\s*/?system\s*>",
    r"<\s*/?prompt\s*>",
    r"\[INST\]",
    r"\[/INST\]",
    r"###\s*(instruction|system|prompt)",
]

_INJECTION_RE = re.compile("|".join(_INJECTION_PATTERNS), re.IGNORECASE)

MAX_INPUT_LENGTH = 2000
MIN_INPUT_LENGTH = 10


def sanitize_business_input(text: str) -> str:
    """
    Sanitize a raw business description from the user.

    - Enforces length limits
    - Removes non-printable control characters
    - Detects and blocks prompt injection attempts
    - Normalizes whitespace

    Returns cleaned text or raises ValueError.
    """
    if not text or not isinstance(text, str):
        raise ValueError("Business description must be a non-empty string.")

    # Strip surrounding whitespace
    text = text.strip()

    # Length guards
    if len(text) < MIN_INPUT_LENGTH:
        raise ValueError(
            f"Business description too short (minimum {MIN_INPUT_LENGTH} characters)."
        )
    if len(text) > MAX_INPUT_LENGTH:
        logger.warning(f"Input truncated from {len(text)} to {MAX_INPUT_LENGTH} chars")
        text = text[:MAX_INPUT_LENGTH]

    # Remove non-printable control characters (keep newline/tab for readability)
    text = "".join(
        ch for ch in text if ch.isprintable() or ch in ("\n", "\t")
    )

    # Detect prompt injection
    if _INJECTION_RE.search(text):
        logger.warning(f"Prompt injection attempt blocked: {text[:100]!r}")
        raise ValueError(
            "Input contains disallowed content. Please describe your business naturally."
        )

    # Collapse excessive whitespace / newlines
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r" {2,}", " ", text)

    return text.strip()
