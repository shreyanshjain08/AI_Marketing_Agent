"""Mock Twilio service for local testing without API calls."""

from typing import Dict
import logging

logger = logging.getLogger(__name__)


class MockTwilioService:
    """Mock Twilio service that prints messages instead of sending them."""
    
    def __init__(self):
        self.sent_messages = []
        logger.info("🧪 Using Mock Twilio Service (no actual messages sent)")
    
    def send_message(self, to_number: str, message: str) -> Dict:
        """Mock send message - just logs it."""
        
        logger.info(f"\n{'='*60}")
        logger.info(f"📤 MOCK WHATSAPP MESSAGE")
        logger.info(f"{'='*60}")
        logger.info(f"To: {to_number}")
        logger.info(f"Message:\n{message}")
        logger.info(f"{'='*60}\n")
        
        # Store for testing
        self.sent_messages.append({
            "to": to_number,
            "message": message
        })
        
        return {
            "success": True,
            "message_sid": f"SM_MOCK_{len(self.sent_messages)}",
            "status": "sent_mock"
        }
    
    def send_message_with_buttons(self, to_number: str, message: str, buttons: list) -> Dict:
        """Mock send message with buttons."""
        
        formatted_message = f"{message}\n\n"
        for idx, button in enumerate(buttons, 1):
            formatted_message += f"{idx}. {button}\n"
        
        return self.send_message(to_number, formatted_message)
    
    def get_sent_messages(self):
        """Get all sent messages for testing."""
        return self.sent_messages


# Create mock instance
mock_twilio_service = MockTwilioService()
