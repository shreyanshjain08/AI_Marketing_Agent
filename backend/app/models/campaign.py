import enum
from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import relationship
from datetime import datetime
from ..database import Base


class CampaignStatus(str, enum.Enum):
    pending = "pending"
    running = "running"
    done = "done"
    failed = "failed"
    archived = "archived"


class Campaign(Base):
    """A marketing campaign generated for a business."""

    __tablename__ = "campaigns"

    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id"), nullable=False)
    status = Column(SQLEnum(CampaignStatus), default=CampaignStatus.pending, nullable=False)
    context_json = Column(Text, nullable=True)
    # Analytics / timing fields
    generation_time_seconds = Column(Integer, nullable=True)   # Total pipeline duration
    regeneration_count = Column(Integer, default=0)            # How many times regenerated
    created_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)

    business = relationship("Business", back_populates="campaigns")
    leads = relationship("Lead", back_populates="campaign")
    content = relationship("Content", back_populates="campaign")
