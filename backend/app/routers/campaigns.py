"""
Campaigns list router — browse and manage past campaigns.

Endpoints
---------
GET /api/v1/campaigns   List all campaigns (paginated, newest first)
"""

import json
import logging

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Campaign, CampaignStatus

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/campaigns", tags=["campaigns"])


@router.get("")
async def list_campaigns(
    skip: int = Query(default=0, ge=0, description="Records to skip"),
    limit: int = Query(default=20, ge=1, le=100, description="Max records to return"),
    status: str = Query(default=None, description="Filter by status: pending|running|done|failed"),
    db: Session = Depends(get_db),
):
    """
    Return a paginated list of campaigns, newest first.

    Excludes archived campaigns by default.
    Use ``status=archived`` to see archived ones.
    """
    query = db.query(Campaign)

    if status:
        try:
            query = query.filter(Campaign.status == CampaignStatus(status))
        except ValueError:
            pass  # Unknown status — ignore filter, return all
    else:
        # Exclude archived by default
        query = query.filter(Campaign.status != CampaignStatus.archived)

    total = query.count()
    campaigns = (
        query.order_by(Campaign.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )

    items = []
    for c in campaigns:
        # Extract a brief preview from context JSON without loading the full payload
        preview = None
        if c.context_json:
            try:
                ctx = json.loads(c.context_json)
                preview = {
                    "business_type": ctx.get("business_type"),
                    "goal": ctx.get("goal"),
                    "location": ctx.get("location"),
                    "persona_count": len(ctx.get("personas") or []),
                    "content_count": len(ctx.get("content_pieces") or []),
                }
            except (json.JSONDecodeError, KeyError):
                pass

        items.append({
            "campaign_id": c.id,
            "status": c.status.value,
            "preview": preview,
            "generation_time_seconds": c.generation_time_seconds,
            "created_at": c.created_at,
            "completed_at": c.completed_at,
        })

    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "campaigns": items,
    }
