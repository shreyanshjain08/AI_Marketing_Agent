"""
Prompts package — imports all agent prompts for easy access.

Each prompt lives in its own file for easy editing without risk of
touching other agents' prompts.
"""

from .extractor import EXTRACTOR_PROMPT
from .strategy import STRATEGY_PROMPT
from .content import CONTENT_PROMPT
from .lead_capture import LEAD_CAPTURE_PROMPT
from .whatsapp import WHATSAPP_PROMPT

__all__ = [
    "EXTRACTOR_PROMPT",
    "STRATEGY_PROMPT",
    "CONTENT_PROMPT",
    "LEAD_CAPTURE_PROMPT",
    "WHATSAPP_PROMPT",
]
