from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import json
import logging
from ..database import get_db
from ..models import Campaign
from ..agents.orchestrator import MarketingOrchestrator
from ..schemas.context import MarketingContext
from pydantic import BaseModel

router = APIRouter(prefix="/regenerate", tags=["regenerate"])
logger = logging.getLogger(__name__)


class RegenerateRequest(BaseModel):
    campaign_id: int
    agent: str  # 'strategy', 'content', 'lead_capture', 'whatsapp'
    tone: str = "professional"  # 'professional', 'casual', 'aggressive'


@router.post("")
async def regenerate_agent(request: RegenerateRequest, db: Session = Depends(get_db)):
    """Regenerate output for a specific agent."""
    
    campaign = db.query(Campaign).filter(Campaign.id == request.campaign_id).first()
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    if not campaign.context_json:
        raise HTTPException(status_code=400, detail="Campaign has no context")
    
    try:
        context_dict = json.loads(campaign.context_json)
        context = MarketingContext(**context_dict)
        
        orchestrator = MarketingOrchestrator(db)
        
        # Regenerate specific agent
        if request.agent == "strategy":
            from ..agents.orchestrator import GraphState
            state = GraphState(context=context, campaign_id=request.campaign_id, db=db)
            state = await orchestrator._strategy_node(state)
            context = state["context"]
            
        elif request.agent == "content":
            from ..agents.orchestrator import GraphState
            state = GraphState(context=context, campaign_id=request.campaign_id, db=db)
            state = await orchestrator._content_node(state)
            context = state["context"]
            
        elif request.agent == "lead_capture":
            from ..agents.orchestrator import GraphState
            state = GraphState(context=context, campaign_id=request.campaign_id, db=db)
            state = await orchestrator._lead_capture_node(state)
            context = state["context"]
            
        elif request.agent == "whatsapp":
            from ..agents.orchestrator import GraphState
            state = GraphState(context=context, campaign_id=request.campaign_id, db=db)
            state = await orchestrator._whatsapp_node(state)
            context = state["context"]
        else:
            raise HTTPException(status_code=400, detail="Invalid agent name")
        
        # Update campaign
        campaign.context_json = context.model_dump_json()
        db.commit()
        
        return {
            "success": True,
            "agent": request.agent,
            "context": json.loads(context.model_dump_json())
        }
        
    except Exception as e:
        logger.error(f"Regenerate failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
