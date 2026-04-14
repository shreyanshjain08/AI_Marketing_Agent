import pytest
from app.schemas.context import MarketingContext, Persona, Channel


def test_marketing_context_creation():
    """Test that MarketingContext can be created with minimal data."""
    context = MarketingContext(
        raw_input="I run a gym, need more members",
        business_type="gym",
        goal="member acquisition"
    )
    assert context.business_type == "gym"
    assert context.goal == "member acquisition"
    assert len(context.personas) == 0
    assert len(context.content_pieces) == 0


def test_persona_creation():
    """Test Persona model validation."""
    persona = Persona(
        segment_name="Young Professionals",
        age_range="25-35",
        pain_points=["No time", "Expensive", "Intimidating"],
        desires=["Quick results", "Flexible timing", "Supportive environment"],
        preferred_channels=["Instagram", "WhatsApp"],
        buying_trigger="Free trial"
    )
    assert persona.segment_name == "Young Professionals"
    assert len(persona.pain_points) == 3


def test_channel_creation():
    """Test Channel model validation."""
    channel = Channel(
        name="Instagram",
        reason="Visual platform for fitness content",
        priority=1,
        estimated_reach="10,000 local users",
        content_format="Reels and Stories"
    )
    assert channel.priority == 1
    assert channel.name == "Instagram"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
