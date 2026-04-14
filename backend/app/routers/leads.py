from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models import Lead
from ..schemas import LeadCreate, LeadResponse

router = APIRouter(prefix="/leads", tags=["leads"])


@router.post("", response_model=LeadResponse)
async def create_lead(lead: LeadCreate, db: Session = Depends(get_db)):
    """Capture a new lead from landing page or WhatsApp."""
    db_lead = Lead(
        campaign_id=lead.campaign_id,
        name=lead.name,
        email=lead.email,
        phone=lead.phone,
        source=lead.source,
        metadata_json=lead.metadata_json
    )
    db.add(db_lead)
    db.commit()
    db.refresh(db_lead)
    return db_lead


@router.get("", response_model=List[LeadResponse])
async def get_leads(
    campaign_id: int = Query(..., description="Filter by campaign ID"),
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all leads for a campaign with pagination."""
    leads = db.query(Lead).filter(
        Lead.campaign_id == campaign_id
    ).offset(skip).limit(limit).all()
    return leads


@router.get("/count")
async def get_lead_count(
    campaign_id: int = Query(..., description="Filter by campaign ID"),
    db: Session = Depends(get_db)
):
    """Get total lead count for a campaign."""
    count = db.query(Lead).filter(Lead.campaign_id == campaign_id).count()
    return {"count": count}
