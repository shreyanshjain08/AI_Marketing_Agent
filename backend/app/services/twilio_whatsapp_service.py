"""Twilio WhatsApp integration service."""

from typing import Dict, Optional
import logging
from twilio.rest import Client
from twilio.base.exceptions import TwilioRestException
from ..config import settings

logger = logging.getLogger(__name__)


class TwilioWhatsAppService:
    """Service for sending and receiving WhatsApp messages via Twilio."""
    
    def __init__(self):
        if not settings.TWILIO_ACCOUNT_SID or not settings.TWILIO_AUTH_TOKEN:
            logger.warning("Twilio credentials not configured - using mock mode")
            self.client = None
        else:
            self.client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
    
    def send_message(self, to_number: str, message: str) -> Dict:
        """Send WhatsApp message to user."""
        if not self.client:
            # Mock mode for testing
            logger.info(f"\n{'='*60}")
            logger.info(f"📤 MOCK WHATSAPP MESSAGE (Twilio not configured)")
            logger.info(f"{'='*60}")
            logger.info(f"To: {to_number}")
            logger.info(f"Message:\n{message}")
            logger.info(f"{'='*60}\n")
            return {"success": True, "message_sid": "MOCK_SID", "status": "mock"}
        
        try:
            if not to_number.startswith("whatsapp:"):
                to_number = f"whatsapp:{to_number}"
            
            msg = self.client.messages.create(
                from_=settings.TWILIO_WHATSAPP_NUMBER,
                body=message,
                to=to_number
            )
            
            return {
                "success": True,
                "message_sid": msg.sid,
                "status": msg.status
            }
        except TwilioRestException as e:
            logger.error(f"Twilio error: {e}")
            return {"success": False, "error": str(e)}
    
    def send_message_with_buttons(self, to_number: str, message: str, buttons: list) -> Dict:
        """Send WhatsApp message with interactive buttons."""
        formatted_message = f"{message}\n\n"
        for idx, button in enumerate(buttons, 1):
            formatted_message += f"{idx}. {button}\n"
        
        return self.send_message(to_number, formatted_message)


twilio_service = TwilioWhatsAppService()
