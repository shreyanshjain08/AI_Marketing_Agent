"""
API request/response schemas with Pydantic validation.
All user-supplied strings have strict min/max length constraints.
"""

from pydantic import BaseModel, Field, field_validator
from typing import Optional, List
from datetime import datetime


# ── Campaign ──────────────────────────────────────────────────────────────

class CampaignCreate(BaseModel):
    raw_input: str = Field(
        ...,
        min_length=10,
        max_length=2000,
        description="Natural language business description (10–2000 characters)",
    )


class CampaignResponse(BaseModel):
    campaign_id: int
    status: str

    class Config:
        from_attributes = True


# ── Leads ─────────────────────────────────────────────────────────────────

class LeadCreate(BaseModel):
    campaign_id: int
    name: str = Field(..., min_length=1, max_length=200)
    email: Optional[str] = Field(default=None, max_length=255)
    phone: Optional[str] = Field(default=None, max_length=20)
    source: str = Field(
        ...,
        description="Lead source: landing_page | whatsapp | manual",
        max_length=50,
    )
    metadata_json: Optional[str] = Field(default=None, max_length=4096)

    @field_validator("source")
    @classmethod
    def validate_source(cls, v: str) -> str:
        allowed = {"landing_page", "whatsapp", "manual"}
        if v not in allowed:
            raise ValueError(f"source must be one of: {', '.join(allowed)}")
        return v


class LeadResponse(BaseModel):
    id: int
    campaign_id: int
    name: str
    email: Optional[str]
    phone: Optional[str]
    source: str
    created_at: datetime

    class Config:
        from_attributes = True


# ── WhatsApp ──────────────────────────────────────────────────────────────

class WhatsAppSimulate(BaseModel):
    campaign_id: int
    user_message: str = Field(..., min_length=1, max_length=1000)
    current_step: Optional[str] = Field(default=None, max_length=100)


class WhatsAppResponse(BaseModel):
    bot_message: str
    options: Optional[List[str]] = None
    next_step: Optional[str] = None


class WhatsAppWebhook(BaseModel):
    """Twilio webhook incoming message."""
    MessageSid: str
    From: str
    To: str
    Body: str
    ProfileName: Optional[str] = None


class WhatsAppSendMessage(BaseModel):
    campaign_id: int
    to_number: str = Field(..., min_length=10, max_length=20)
    message: Optional[str] = None
    step: Optional[str] = Field(default="greet", max_length=100)
