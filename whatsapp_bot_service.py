#!/usr/bin/env python3
"""
Automated WhatsApp Bot Runner
Continuously listens for messages and responds using campaign flows.
Run this once and it handles all conversations automatically.
"""

import time
import json
from flask import Flask, request
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import sys
import os

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from backend.app.config import settings
from backend.app.models import Campaign, Lead
from backend.app.services.twilio_whatsapp_service import twilio_service

# Flask app for webhook
app = Flask(__name__)

# Database setup
engine = create_engine(settings.DATABASE_URL.replace('sqlite:///', 'sqlite:///backend/'))
SessionLocal = sessionmaker(bind=engine)

# In-memory conversation sessions
conversation_sessions = {}

def get_active_campaign(db):
    """Get the most recent completed campaign."""
    return db.query(Campaign).filter(
        Campaign.status == "completed"
    ).order_by(Campaign.id.desc()).first()

def process_whatsapp_message(from_number, message_body):
    """Process incoming WhatsApp message and return bot response."""
    
    db = SessionLocal()
    try:
        # Get active campaign
        campaign = get_active_campaign(db)
        if not campaign:
            return "No active campaign. Please create one first."
        
        # Load WhatsApp flow
        context = json.loads(campaign.context_json)
        whatsapp_flow = context.get("whatsapp_flow", [])
        
        if not whatsapp_flow:
            return "WhatsApp flow not generated yet."
        
        # Get or create session
        session_id = from_number.replace("whatsapp:", "")
        if session_id not in conversation_sessions:
            conversation_sessions[session_id] = {
                "current_step": "greet",
                "campaign_id": campaign.id,
                "collected_data": {}
            }
        
        session = conversation_sessions[session_id]
        
        # Find current step
        current_step_obj = next(
            (s for s in whatsapp_flow if s.get("step") == session["current_step"]),
            whatsapp_flow[0]
        )
        
        # Determine next step
        next_step_name = determine_next_step(current_step_obj, message_body)
        next_step_obj = next(
            (s for s in whatsapp_flow if s.get("step") == next_step_name),
            current_step_obj
        )
        
        # Collect data
        if "data_to_collect" in current_step_obj:
            for field in current_step_obj["data_to_collect"]:
                session["collected_data"][field] = message_body
        
        # Update session
        session["current_step"] = next_step_obj["step"]
        
        # Create lead if name collected
        if "name" in session["collected_data"] and session["collected_data"].get("name"):
            existing_lead = db.query(Lead).filter(
                Lead.phone == session_id,
                Lead.campaign_id == campaign.id
            ).first()
            
            if not existing_lead:
                lead = Lead(
                    campaign_id=campaign.id,
                    name=session["collected_data"].get("name", "Unknown"),
                    phone=session_id,
                    email=session["collected_data"].get("email"),
                    source="whatsapp",
                    metadata_json=json.dumps(session["collected_data"])
                )
                db.add(lead)
                db.commit()
                print(f"✅ Lead created: {lead.name} ({lead.phone})")
        
        # Format response
        bot_message = next_step_obj.get("message", "")
        options = next_step_obj.get("options", [])
        
        if options:
            formatted_msg = f"{bot_message}\n\n"
            for idx, opt in enumerate(options, 1):
                formatted_msg += f"{idx}. {opt}\n"
            return formatted_msg
        
        return bot_message
        
    finally:
        db.close()

def determine_next_step(current_step, user_message):
    """Determine next step based on user input."""
    next_step_mapping = current_step.get("next_step_mapping", {})
    options = current_step.get("options", [])
    user_lower = user_message.lower().strip()
    
    # Match with options
    for idx, option in enumerate(options):
        option_lower = option.lower().strip()
        if option_lower in user_lower or user_lower in option_lower:
            return next_step_mapping.get(f"option_{idx + 1}", current_step["step"])
    
    # Yes/No
    if user_lower in ["yes", "yeah", "yep", "sure", "ok", "okay", "y"]:
        return next_step_mapping.get("option_1", current_step.get("next_step", current_step["step"]))
    elif user_lower in ["no", "nope", "nah", "n"]:
        return next_step_mapping.get("option_2", current_step.get("next_step", current_step["step"]))
    
    return current_step.get("next_step", current_step["step"])

@app.route('/webhook', methods=['POST'])
def webhook():
    """Webhook endpoint for incoming messages."""
    
    from_number = request.form.get('From', '')
    message_body = request.form.get('Body', '')
    
    print(f"\n📱 Message from {from_number}: {message_body}")
    
    # Process message
    response_message = process_whatsapp_message(from_number, message_body)
    
    # Send response
    twilio_service.send_message(from_number, response_message)
    
    print(f"🤖 Bot replied: {response_message[:100]}...")
    
    return {'status': 'ok'}

@app.route('/test', methods=['POST'])
def test_message():
    """Test endpoint for local testing without Twilio."""
    
    data = request.json
    from_number = data.get('from', 'whatsapp:+919876543210')
    message_body = data.get('message', '')
    
    print(f"\n📱 TEST Message from {from_number}: {message_body}")
    
    # Process message
    response_message = process_whatsapp_message(from_number, message_body)
    
    print(f"🤖 Bot replied: {response_message}")
    
    return {
        'status': 'ok',
        'bot_response': response_message
    }

@app.route('/leads', methods=['GET'])
def get_leads():
    """Get all captured leads."""
    
    db = SessionLocal()
    try:
        leads = db.query(Lead).filter(Lead.source == "whatsapp").all()
        return {
            'total': len(leads),
            'leads': [
                {
                    'name': lead.name,
                    'phone': lead.phone,
                    'email': lead.email,
                    'created_at': str(lead.created_at)
                }
                for lead in leads
            ]
        }
    finally:
        db.close()

@app.route('/health', methods=['GET'])
def health():
    """Health check."""
    return {'status': 'running', 'service': 'WhatsApp Bot'}

if __name__ == '__main__':
    print("="*60)
    print("🤖 WhatsApp Bot Service Starting...")
    print("="*60)
    print("\n📍 Endpoints:")
    print("   Webhook:  POST http://localhost:5000/webhook")
    print("   Test:     POST http://localhost:5000/test")
    print("   Leads:    GET  http://localhost:5000/leads")
    print("   Health:   GET  http://localhost:5000/health")
    print("\n💡 Usage:")
    print("   1. Create campaign in UI (http://localhost:5173)")
    print("   2. Test bot: curl -X POST http://localhost:5000/test \\")
    print("                     -H 'Content-Type: application/json' \\")
    print("                     -d '{\"message\": \"hi\"}'")
    print("   3. View leads: curl http://localhost:5000/leads")
    print("\n🚀 Bot is ready! Waiting for messages...")
    print("="*60 + "\n")
    
    app.run(host='0.0.0.0', port=5000, debug=False)
