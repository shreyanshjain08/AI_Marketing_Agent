from fastapi import APIRouter, Depends, HTTPException, Form, Request
from sqlalchemy.orm import Session
import json
import logging
from ..database import get_db
from ..models import Campaign, Lead
from ..schemas import WhatsAppSimulate, WhatsAppResponse, WhatsAppSendMessage
from ..services.twilio_whatsapp_service import twilio_service

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/whatsapp", tags=["whatsapp"])

# Store conversation sessions in memory (use Redis in production)
conversation_sessions = {}


@router.post("/simulate")
async def simulate_whatsapp(
    request: dict,
    db: Session = Depends(get_db)
):
    """Simulate WhatsApp conversation for testing in UI."""
    
    campaign_id = request.get("campaign_id")
    user_message = request.get("user_message")
    current_step = request.get("current_step")
    
    campaign = db.query(Campaign).filter(Campaign.id == campaign_id).first()
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    try:
        context = json.loads(campaign.context_json)
        whatsapp_flow = context.get("whatsapp_flow", [])
    except:
        raise HTTPException(status_code=500, detail="Invalid campaign context")
    
    if not whatsapp_flow:
        raise HTTPException(status_code=404, detail="WhatsApp flow not generated")
    
    # Find current or next step
    if current_step:
        current_step_obj = next(
            (s for s in whatsapp_flow if s.get("step") == current_step),
            None
        )
        if current_step_obj:
            next_step_name = current_step_obj.get("next_step", current_step)
            next_step_obj = next(
                (s for s in whatsapp_flow if s.get("step") == next_step_name),
                whatsapp_flow[0]
            )
        else:
            next_step_obj = whatsapp_flow[0]
    else:
        next_step_obj = next(
            (s for s in whatsapp_flow if s.get("step") == "greet"),
            whatsapp_flow[0]
        )
    
    return {
        "bot_message": next_step_obj.get("message", ""),
        "options": next_step_obj.get("options"),
        "next_step": next_step_obj.get("step")
    }


@router.post("/webhook")
async def twilio_webhook(
    request: Request,
    Body: str = Form(...),
    From: str = Form(...),
    MessageSid: str = Form(...),
    ProfileName: str = Form(None),
    db: Session = Depends(get_db)
):
    """Handle incoming WhatsApp messages from Twilio."""
    logger.info(f"Received message from {From}: {Body}")
    
    user_phone = From.replace("whatsapp:", "")
    
    # Get or create session
    session_id = user_phone
    if session_id not in conversation_sessions:
        conversation_sessions[session_id] = {
            "current_step": "greet",
            "campaign_id": None,
            "collected_data": {}
        }
    
    session = conversation_sessions[session_id]
    
    # Find active campaign (use first campaign for now)
    campaign = db.query(Campaign).filter(Campaign.status == "completed").first()
    if not campaign:
        response_msg = "No active campaign found. Please contact support."
        twilio_service.send_message(From, response_msg)
        return {"status": "ok"}
    
    session["campaign_id"] = campaign.id
    
    # Load WhatsApp flow
    try:
        context = json.loads(campaign.context_json)
        whatsapp_flow = context.get("whatsapp_flow", [])
    except:
        response_msg = "Error loading conversation flow."
        twilio_service.send_message(From, response_msg)
        return {"status": "error"}
    
    # Find current step
    current_step_obj = next(
        (s for s in whatsapp_flow if s.get("step") == session["current_step"]),
        whatsapp_flow[0] if whatsapp_flow else None
    )
    
    if not current_step_obj:
        response_msg = "Conversation flow error."
        twilio_service.send_message(From, response_msg)
        return {"status": "error"}
    
    # Process user message and determine next step
    next_step_name = _determine_next_step(current_step_obj, Body)
    next_step_obj = next(
        (s for s in whatsapp_flow if s.get("step") == next_step_name),
        current_step_obj
    )
    
    # Collect data if needed
    if "data_to_collect" in current_step_obj:
        for field in current_step_obj["data_to_collect"]:
            session["collected_data"][field] = Body
    
    # Update session
    session["current_step"] = next_step_obj["step"]
    
    # Send response
    bot_message = next_step_obj.get("message", "")
    options = next_step_obj.get("options", [])
    
    if options:
        formatted_msg = f"{bot_message}\n\n"
        for idx, opt in enumerate(options, 1):
            formatted_msg += f"{idx}. {opt}\n"
        twilio_service.send_message(From, formatted_msg)
    else:
        twilio_service.send_message(From, bot_message)
    
    # Create lead if we have collected name
    if "name" in session["collected_data"] and session["collected_data"].get("name"):
        existing_lead = db.query(Lead).filter(
            Lead.phone == user_phone,
            Lead.campaign_id == campaign.id
        ).first()
        
        if not existing_lead:
            lead = Lead(
                campaign_id=campaign.id,
                name=session["collected_data"].get("name", "Unknown"),
                phone=user_phone,
                email=session["collected_data"].get("email"),
                source="whatsapp",
                metadata_json=json.dumps(session["collected_data"])
            )
            db.add(lead)
            db.commit()
            logger.info(f"Created lead from WhatsApp: {lead.name}")
    
    return {"status": "ok"}


@router.post("/send")
async def send_whatsapp_message(
    request: WhatsAppSendMessage,
    db: Session = Depends(get_db)
):
    """Send WhatsApp message to user."""
    campaign = db.query(Campaign).filter(Campaign.id == request.campaign_id).first()
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    try:
        context = json.loads(campaign.context_json)
        whatsapp_flow = context.get("whatsapp_flow", [])
    except:
        raise HTTPException(status_code=500, detail="Invalid campaign context")
    
    # Get step message
    step_obj = next(
        (s for s in whatsapp_flow if s.get("step") == request.step),
        whatsapp_flow[0] if whatsapp_flow else None
    )
    
    if not step_obj:
        raise HTTPException(status_code=404, detail="Step not found")
    
    message = request.message or step_obj.get("message", "")
    options = step_obj.get("options", [])
    
    result = twilio_service.send_message_with_buttons(
        request.to_number,
        message,
        options
    )
    
    return result


def _determine_next_step(current_step: dict, user_message: str) -> str:
    """Determine next step based on user input."""
    next_step_mapping = current_step.get("next_step_mapping", {})
    options = current_step.get("options", [])
    user_lower = user_message.lower().strip()
    
    # Try to match with options
    for idx, option in enumerate(options):
        option_lower = option.lower().strip()
        if option_lower in user_lower or user_lower in option_lower:
            return next_step_mapping.get(f"option_{idx + 1}", current_step["step"])
    
    # Check for yes/no
    if user_lower in ["yes", "yeah", "yep", "sure", "ok", "okay", "y"]:
        return next_step_mapping.get("option_1", current_step.get("next_step", current_step["step"]))
    elif user_lower in ["no", "nope", "nah", "n"]:
        return next_step_mapping.get("option_2", current_step.get("next_step", current_step["step"]))
    
    # Default to next_step or stay on current
    return current_step.get("next_step", current_step["step"])
