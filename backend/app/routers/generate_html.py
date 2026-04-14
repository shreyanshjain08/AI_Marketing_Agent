"""Manual HTML generation endpoint for existing campaigns."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import json
import logging

from ..database import get_db
from ..models import Campaign
from ..services.landing_html_generator import html_generator

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/campaign", tags=["campaign"])


@router.post("/{campaign_id}/generate-html")
async def generate_html_for_campaign(
    campaign_id: int,
    db: Session = Depends(get_db)
):
    """
    Manually generate HTML landing pages for an existing campaign.
    Useful if HTML generation failed during pipeline.
    """
    campaign = db.query(Campaign).filter(Campaign.id == campaign_id).first()
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    if not campaign.context_json:
        raise HTTPException(status_code=400, detail="Campaign not completed yet")
    
    try:
        context = json.loads(campaign.context_json)
        
        # Extract landing page data
        landing_page = context.get("landing_page", {})
        if not landing_page:
            raise HTTPException(status_code=400, detail="Landing page not generated in campaign")
        
        landing_page_data = {
            "headline": landing_page.get("hero", {}).get("headline", "Transform Your Business"),
            "subheadline": landing_page.get("hero", {}).get("subheadline", "Get started today"),
            "benefits": [
                {
                    "title": vp.get("benefit", ""),
                    "description": vp.get("outcome", "")
                }
                for vp in landing_page.get("value_propositions", [])
            ],
            "social_proof": [
                {
                    "text": t.get("quote", ""),
                    "author": t.get("name", "Customer")
                }
                for t in landing_page.get("social_proof", {}).get("testimonials", [])
            ],
            "cta": landing_page.get("hero", {}).get("cta_text", "Get Started")
        }
        
        business_info = {
            "name": context.get("business_name") or "Business",
            "phone": "",
            "location": context.get("location") or ""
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
        
        # Update context with HTML
        context["landing_page_html"] = templates
        campaign.context_json = json.dumps(context)
        db.commit()
        
        logger.info(f"HTML landing pages generated for campaign {campaign_id}")
        
        return {
            "success": True,
            "message": "HTML landing pages generated successfully",
            "templates": list(templates.keys())
        }
        
    except Exception as e:
        logger.error(f"Failed to generate HTML for campaign {campaign_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))
