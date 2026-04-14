from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from enum import Enum


class AgentStatus(str, Enum):
    pending = "pending"
    running = "running"
    done = "done"
    failed = "failed"


class Demographics(BaseModel):
    age_range: str
    income_level: str
    occupation: str
    family_status: str


class Psychographics(BaseModel):
    lifestyle: str
    values: List[str]
    interests: List[str]


class Persona(BaseModel):
    segment_name: str
    demographics: Demographics
    psychographics: Psychographics
    pain_points: List[str]
    desires: List[str]
    objections: List[str]
    preferred_channels: List[str]
    buying_trigger: str
    message_angle: str


class Channel(BaseModel):
    name: str
    why_it_works: str = ""
    target_personas: List[str] = Field(default_factory=list)
    content_strategy: str = ""
    posting_frequency: Optional[str] = None
    expected_reach: Optional[str] = None
    expected_conversion: Optional[str] = None
    budget_estimate: Optional[str] = None
    success_metrics: List[str] = Field(default_factory=list)
    quick_win: Optional[str] = None
    priority: int = 1


class PricingStrategy(BaseModel):
    tier: str
    reasoning: str
    suggested_offers: List[Any]


class ActionPlan(BaseModel):
    week_1: List[str] = Field(default_factory=list)
    week_2: List[str] = Field(default_factory=list)
    week_3: List[str] = Field(default_factory=list)
    week_4: List[str] = Field(default_factory=list)


class ContentPiece(BaseModel):
    platform: str
    content_type: str
    objective: Optional[str] = None
    headline: str
    body: str
    cta: str
    hashtags: List[str] = Field(default_factory=list)
    tone: Optional[str] = None
    visual_suggestion: Optional[str] = None
    best_time_to_post: Optional[str] = None
    expected_engagement: Optional[str] = None
    ab_test_variation: Optional[str] = None
    caption_length: Optional[str] = None
    hook: Optional[str] = None


class HeroSection(BaseModel):
    headline: str
    subheadline: str
    description: str
    cta_text: str
    cta_subtext: Optional[str] = None


class ValueProposition(BaseModel):
    benefit: str
    outcome: str
    timeframe: str
    icon_suggestion: Optional[str] = None


class Testimonial(BaseModel):
    quote: str
    name: str
    title: str
    result: str


class SocialProof(BaseModel):
    credibility: str
    testimonials: List[Testimonial]
    trust_badges: List[str]


class HowItWorksStep(BaseModel):
    step: int
    title: str
    description: str
    outcome: str


class Offer(BaseModel):
    headline: str
    price: str
    whats_included: List[str]
    guarantee: str


class Urgency(BaseModel):
    message: str
    deadline: str
    loss_aversion: str


class FAQ(BaseModel):
    question: str
    answer: str


class FinalCTA(BaseModel):
    headline: str
    subheadline: str
    cta_text: str
    cta_subtext: str


class LandingPage(BaseModel):
    hero: HeroSection
    value_propositions: List[ValueProposition]
    social_proof: SocialProof
    how_it_works: List[HowItWorksStep]
    offer: Offer
    urgency: Urgency
    faq: List[FAQ]
    final_cta: FinalCTA
    form_fields: List[str]
    form_headline: str
    form_privacy: str


class WhatsAppMessage(BaseModel):
    step: str
    trigger: str
    message: str
    options: List[str]
    next_step_mapping: Optional[Dict[str, str]] = None
    fallback_message: Optional[str] = None
    tone: Optional[str] = None
    context_to_save: Optional[str] = None
    upsell_opportunity: Optional[str] = None
    objection_types: Optional[Dict[str, str]] = None
    data_to_collect: Optional[List[str]] = None
    follow_up_action: Optional[str] = None
    nurture_content: Optional[str] = None


class BusinessInfo(BaseModel):
    name: str
    location: Optional[str] = None
    timings: Optional[str] = None
    contact: Optional[str] = None
    address: Optional[str] = None
    google_maps_link: Optional[str] = None


class QuickReplies(BaseModel):
    pricing: Optional[str] = None
    location: Optional[str] = None
    timings: Optional[str] = None
    offers: Optional[str] = None


class WhatsAppBot(BaseModel):
    whatsapp_flow: List[WhatsAppMessage]
    business_info: BusinessInfo
    quick_replies: QuickReplies


class PipelineStatus(BaseModel):
    strategy: AgentStatus = AgentStatus.pending
    content: AgentStatus = AgentStatus.pending
    lead_capture: AgentStatus = AgentStatus.pending
    whatsapp: AgentStatus = AgentStatus.pending
    dashboard: AgentStatus = AgentStatus.pending


class MarketingContext(BaseModel):
    """Shared context object that flows through all agents in the pipeline."""
    
    # Input
    raw_input: str = Field(..., description="Original user input")
    business_type: str = Field(default="", description="Extracted business type")
    business_name: Optional[str] = Field(default=None, description="Business name if provided")
    goal: str = Field(default="", description="Business goal")
    location: Optional[str] = Field(default=None, description="Business location")
    target_audience_hint: Optional[str] = Field(default=None, description="Target audience hint")
    budget_hint: Optional[str] = Field(default=None, description="Budget hint")
    timeline_hint: Optional[str] = Field(default=None, description="Timeline hint")
    
    # Strategy Agent output
    market_analysis: str = Field(default="", description="Market analysis")
    personas: List[Persona] = Field(default_factory=list)
    channels: List[Channel] = Field(default_factory=list)
    usp: str = Field(default="", description="Unique selling proposition")
    competitive_advantage: str = Field(default="", description="Competitive advantage")
    pricing_strategy: Optional[PricingStrategy] = None
    action_plan: Optional[ActionPlan] = None
    
    # Content Agent output
    content_pieces: List[ContentPiece] = Field(default_factory=list)
    
    # Lead Agent output
    landing_page: Optional[LandingPage] = None
    landing_page_html: Dict[str, str] = Field(default_factory=dict, description="Generated HTML templates")
    
    # WhatsApp Agent output
    whatsapp_bot: Optional[WhatsAppBot] = None
    
    # Legacy support (for backward compatibility)
    whatsapp_flow: List[WhatsAppMessage] = Field(default_factory=list)
    competitor_gap: str = Field(default="", description="Competitive gap (legacy)")
    
    # Pipeline tracking
    status: PipelineStatus = Field(default_factory=PipelineStatus)
    errors: dict = Field(default_factory=dict)
