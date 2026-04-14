from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from ..database import Base


class Content(Base):
    """
    A single normalized content piece for a campaign and platform.

    NOTE: Content pieces are ALSO stored inside campaign.context_json for
    full pipeline context. This table enables per-piece querying and filtering.
    """

    __tablename__ = "content"

    id = Column(Integer, primary_key=True, index=True)
    campaign_id = Column(Integer, ForeignKey("campaigns.id"), nullable=False)
    platform = Column(String, nullable=False)       # Instagram | Facebook | ...
    content_type = Column(String, nullable=False)   # post | ad | story | ...
    headline = Column(String, nullable=True)
    body = Column(Text, nullable=False)
    cta = Column(String, nullable=True)
    hashtags_json = Column(Text, nullable=True)     # JSON array of strings
    created_at = Column(DateTime, default=datetime.utcnow)

    campaign = relationship("Campaign", back_populates="content")
