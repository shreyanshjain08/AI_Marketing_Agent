from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import json
import logging
from ..database import get_db
from ..models import Campaign
from ..services.llm_service import llm_service
from ..prompts import STRATEGY_PROMPT, CONTENT_PROMPT, LEAD_CAPTURE_PROMPT
from pydantic import BaseModel
from typing import List

router = APIRouter(prefix="/variations", tags=["variations"])
logger = logging.getLogger(__name__)


class VariationsRequest(BaseModel):
    campaign_id: int
    agent: str
    count: int = 3
    tone: str = "professional"  # professional, casual, aggressive


@router.post("/")
async def generate_variations(request: VariationsRequest, db: Session = Depends(get_db)):
    """Generate multiple variations for a specific agent output."""
    
    campaign = db.query(Campaign).filter(Campaign.id == request.campaign_id).first()
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    if not campaign.context_json:
        raise HTTPException(status_code=400, detail="Campaign has no context")
    
    try:
        context_dict = json.loads(campaign.context_json)
        
        variations = []
        
        # Generate multiple variations
        for i in range(request.count):
            if request.agent == "strategy":
                prompt = STRATEGY_PROMPT.format(
                    business_type=context_dict.get("business_type", "business"),
                    business_name=context_dict.get("business_name", "the business"),
                    goal=context_dict.get("goal", "growth"),
                    location=context_dict.get("location", "local area")
                )
                prompt += f"\n\nTONE: {request.tone.upper()}\nVARIATION: {i+1} of {request.count} - Make this unique and different from other variations."
                
            elif request.agent == "content":
                personas_summary = ", ".join([p.get("segment_name", "") for p in context_dict.get("personas", [])])
                channels_summary = ", ".join([c.get("name", "") for c in context_dict.get("channels", [])])
                
                prompt = CONTENT_PROMPT.format(
                    business_type=context_dict.get("business_type", "business"),
                    business_name=context_dict.get("business_name", "the business"),
                    goal=context_dict.get("goal", "growth"),
                    location=context_dict.get("location", "local area"),
                    usp=context_dict.get("usp", ""),
                    personas=personas_summary,
                    channels=channels_summary
                )
                prompt += f"\n\nTONE: {request.tone.upper()}\nVARIATION: {i+1} of {request.count} - Make this unique and different from other variations."
                
            elif request.agent == "landing":
                top_content = context_dict.get("content_pieces", [{}])[0]
                top_content_summary = f"{top_content.get('headline', '')}: {top_content.get('body', '')[:100]}"
                
                prompt = LEAD_CAPTURE_PROMPT.format(
                    business_type=context_dict.get("business_type", "business"),
                    business_name=context_dict.get("business_name", "the business"),
                    goal=context_dict.get("goal", "growth"),
                    location=context_dict.get("location", "local area"),
                    usp=context_dict.get("usp", ""),
                    top_content=top_content_summary
                )
                prompt += f"\n\nTONE: {request.tone.upper()}\nVARIATION: {i+1} of {request.count} - Make this unique and different from other variations."
            else:
                raise HTTPException(status_code=400, detail="Invalid agent name")
            
            result = await llm_service.generate(prompt, "", "json")
            variations.append({
                "variation_number": i + 1,
                "tone": request.tone,
                "data": result
            })
        
        return {
            "success": True,
            "agent": request.agent,
            "count": len(variations),
            "variations": variations
        }
        
    except Exception as e:
        logger.error(f"Variations generation failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
