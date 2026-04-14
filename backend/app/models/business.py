from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from ..database import Base


class Business(Base):
    """Represents a business that owns one or more campaigns."""

    __tablename__ = "businesses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=True)
    type = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    goal = Column(String, nullable=False)
    raw_input = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    campaigns = relationship("Campaign", back_populates="business")
