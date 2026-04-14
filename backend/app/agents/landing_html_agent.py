"""Landing Page HTML Generator Agent."""

from typing import Dict
from ..services.landing_html_generator import html_generator
import logging

logger = logging.getLogger(__name__)


async def landing_html_agent_node(state: Dict) -> Dict:
    """Generate downloadable HTML landing page."""
    
    context = state["context"]
    campaign_id = state["campaign_id"]
    
    logger.info("Generating HTML landing page...")
    
    try:
        # Extract data
        landing_page_data = {
            "headline": context.landing_page.get("headline", ""),
            "subheadline": context.landing_page.get("subheadline", ""),
            "benefits": context.landing_page.get("benefits", []),
            "social_proof": context.landing_page.get("social_proof", []),
            "cta": context.landing_page.get("cta", "Get Started")
        }
        
        business_info = {
            "name": context.business_name or "Business",
            "phone": context.business_phone or "",
            "location": context.location or ""
        }
        
        # Generate HTML for all templates
        templates = {}
        for template_name in ["modern_gradient", "minimal_clean", "bold_vibrant", "dark_mode"]:
            html_content = html_generator.generate(
                campaign_id=campaign_id,
                landing_page_data=landing_page_data,
                business_info=business_info,
                template_style=template_name,
                primary_color="#6366f1",
                api_url="http://localhost:8000"
            )
            templates[template_name] = html_content
        
        # Store in context
        context.landing_page_html = templates
        
        logger.info("HTML landing pages generated successfully")
        
    except Exception as e:
        logger.error(f"Error generating HTML landing page: {e}")
        context.landing_page_html = {}
    
    return state
