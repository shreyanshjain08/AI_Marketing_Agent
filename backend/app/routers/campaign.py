"""
Campaign router — generate, retrieve, and delete campaigns.

Endpoints
---------
POST   /api/v1/campaign/generate       Start a new campaign pipeline
GET    /api/v1/campaign/{id}           Get full campaign detail
GET    /api/v1/campaign/{id}/status    Poll pipeline status (lightweight)
DELETE /api/v1/campaign/{id}           Archive a campaign
"""

import json
import logging
import time
from datetime import datetime

from fastapi import APIRouter, Depends, BackgroundTasks, HTTPException, Request
from fastapi.responses import Response
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Campaign, Business, CampaignStatus
from ..schemas import CampaignCreate, CampaignResponse
from ..agents.orchestrator import MarketingOrchestrator
from ..utils.sanitization import sanitize_business_input
from ..services.landing_html_generator import html_generator

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/campaign", tags=["campaign"])


# ──────────────────────────────────────────────────────────────────────────
# Background task
# ──────────────────────────────────────────────────────────────────────────

async def _run_pipeline(campaign_id: int, raw_input: str, db: Session) -> None:
    """Background task: runs the full LangGraph pipeline for a campaign."""
    start = time.time()
    try:
        orchestrator = MarketingOrchestrator(db)
        await orchestrator.run(raw_input, campaign_id)

        elapsed = int(time.time() - start)
        # Persist timing
        campaign = db.query(Campaign).filter(Campaign.id == campaign_id).first()
        if campaign:
            campaign.generation_time_seconds = elapsed
            db.commit()

        logger.info("Campaign %d completed in %ds.", campaign_id, elapsed)
    except Exception as exc:
        logger.error("Campaign %d pipeline failed: %s", campaign_id, exc, exc_info=True)
        campaign = db.query(Campaign).filter(Campaign.id == campaign_id).first()
        if campaign:
            campaign.status = CampaignStatus.failed
            db.commit()


# ──────────────────────────────────────────────────────────────────────────
# Endpoints
# ──────────────────────────────────────────────────────────────────────────

@router.post("/generate", response_model=CampaignResponse)
async def generate_campaign(
    request: Request,
    body: CampaignCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
):
    """
    Start a new marketing campaign pipeline.

    The pipeline runs asynchronously.  Poll ``/campaign/{id}/status``
    to track progress.
    """
    # Sanitize and validate input
    try:
        clean_input = sanitize_business_input(body.raw_input)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))

    # Persist business + campaign records
    business = Business(raw_input=clean_input, type="pending", goal="pending")
    db.add(business)
    db.commit()
    db.refresh(business)

    campaign = Campaign(business_id=business.id, status=CampaignStatus.pending)
    db.add(campaign)
    db.commit()
    db.refresh(campaign)

    logger.info(
        "Campaign %d created | input_len=%d", campaign.id, len(clean_input)
    )

    background_tasks.add_task(_run_pipeline, campaign.id, clean_input, db)
    return CampaignResponse(campaign_id=campaign.id, status="running")


@router.get("/{campaign_id}")
async def get_campaign(campaign_id: int, db: Session = Depends(get_db)):
    """Return full campaign context."""
    campaign = db.query(Campaign).filter(Campaign.id == campaign_id).first()
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found.")

    context = None
    if campaign.context_json:
        try:
            context = json.loads(campaign.context_json)
        except json.JSONDecodeError:
            logger.warning("Could not decode context_json for campaign %d", campaign_id)

    return {
        "campaign_id": campaign.id,
        "status": campaign.status.value,
        "context": context,
        "generation_time_seconds": campaign.generation_time_seconds,
        "created_at": campaign.created_at,
        "completed_at": campaign.completed_at,
    }


@router.get("/{campaign_id}/status")
async def get_campaign_status(campaign_id: int, db: Session = Depends(get_db)):
    """Lightweight polling endpoint — returns pipeline agent states."""
    campaign = db.query(Campaign).filter(Campaign.id == campaign_id).first()
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found.")

    default_status = {
        "strategy": "pending",
        "content": "pending",
        "lead_capture": "pending",
        "whatsapp": "pending",
        "dashboard": "pending",
    }

    pipeline_status = default_status
    if campaign.context_json:
        try:
            ctx = json.loads(campaign.context_json)
            pipeline_status = ctx.get("status", default_status)
        except json.JSONDecodeError:
            pass

    return {
        "campaign_id": campaign.id,
        "overall_status": campaign.status.value,
        "pipeline_status": pipeline_status,
    }


@router.delete("/{campaign_id}", status_code=200)
async def archive_campaign(campaign_id: int, db: Session = Depends(get_db)):
    """
    Soft-delete (archive) a campaign.
    Archived campaigns are hidden from the default list but data is retained.
    """
    campaign = db.query(Campaign).filter(Campaign.id == campaign_id).first()
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found.")

    if campaign.status == CampaignStatus.running:
        raise HTTPException(
            status_code=409,
            detail="Cannot archive a campaign that is still running.",
        )

    campaign.status = CampaignStatus.archived
    db.commit()
    logger.info("Campaign %d archived.", campaign_id)
    return {"message": f"Campaign {campaign_id} archived successfully."}


@router.get("/{campaign_id}/download/landing-page")
async def download_landing_page(
    campaign_id: int,
    template: str = "modern_gradient",
    db: Session = Depends(get_db)
):
    """
    Download HTML landing page file.
    
    Query params:
    - template: modern_gradient | minimal_clean | bold_vibrant | dark_mode
    """
    campaign = db.query(Campaign).filter(Campaign.id == campaign_id).first()
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    if not campaign.context_json:
        raise HTTPException(status_code=404, detail="Campaign not completed yet")
    
    try:
        context = json.loads(campaign.context_json)
        landing_page_html = context.get("landing_page_html", {})
        
        if not landing_page_html:
            raise HTTPException(status_code=404, detail="Landing page HTML not generated")
        
        html_content = landing_page_html.get(template)
        if not html_content:
            raise HTTPException(status_code=404, detail=f"Template '{template}' not found")
        
        filename = f"landing-page-{campaign_id}-{template}.html"
        
        return Response(
            content=html_content,
            media_type="text/html",
            headers={
                "Content-Disposition": f'attachment; filename="{filename}"',
                "Content-Type": "text/html; charset=utf-8"
            }
        )
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="Invalid campaign data")


@router.get("/{campaign_id}/preview/landing-page")
async def preview_landing_page(
    campaign_id: int,
    template: str = "modern_gradient",
    db: Session = Depends(get_db)
):
    """
    Preview HTML landing page in browser.
    
    Query params:
    - template: modern_gradient | minimal_clean | bold_vibrant | dark_mode
    """
    campaign = db.query(Campaign).filter(Campaign.id == campaign_id).first()
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    if not campaign.context_json:
        raise HTTPException(status_code=404, detail="Campaign not completed yet")
    
    try:
        context = json.loads(campaign.context_json)
        landing_page_html = context.get("landing_page_html", {})
        
        if not landing_page_html:
            raise HTTPException(status_code=404, detail="Landing page HTML not generated")
        
        html_content = landing_page_html.get(template)
        if not html_content:
            raise HTTPException(status_code=404, detail=f"Template '{template}' not found")
        
        return Response(
            content=html_content,
            media_type="text/html"
        )
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="Invalid campaign data")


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
