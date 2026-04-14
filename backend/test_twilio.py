"""Test script for Twilio WhatsApp integration."""

import os
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.services.twilio_whatsapp_service import twilio_service
from app.config import settings


def test_twilio_config():
    """Check if Twilio is configured."""
    print("🔍 Checking Twilio Configuration...")
    print(f"Account SID: {'✅ Set' if settings.TWILIO_ACCOUNT_SID else '❌ Missing'}")
    print(f"Auth Token: {'✅ Set' if settings.TWILIO_AUTH_TOKEN else '❌ Missing'}")
    print(f"WhatsApp Number: {settings.TWILIO_WHATSAPP_NUMBER}")
    print(f"Webhook URL: {settings.TWILIO_WEBHOOK_URL or '❌ Not set'}")
    
    if not settings.TWILIO_ACCOUNT_SID or not settings.TWILIO_AUTH_TOKEN:
        print("\n⚠️  Twilio credentials not configured!")
        print("Add TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN to .env file")
        return False
    
    return True


def test_send_message(to_number: str):
    """Test sending a WhatsApp message."""
    if not test_twilio_config():
        return
    
    print(f"\n📤 Sending test message to {to_number}...")
    
    message = "🤖 Test message from AI Marketing Agent!\n\nIf you received this, Twilio integration is working! ✅"
    
    result = twilio_service.send_message(to_number, message)
    
    if result.get("success"):
        print(f"✅ Message sent successfully!")
        print(f"Message SID: {result.get('message_sid')}")
        print(f"Status: {result.get('status')}")
    else:
        print(f"❌ Failed to send message")
        print(f"Error: {result.get('error')}")


def test_send_with_buttons(to_number: str):
    """Test sending a message with button options."""
    if not test_twilio_config():
        return
    
    print(f"\n📤 Sending message with buttons to {to_number}...")
    
    message = "Welcome to our gym! 💪\n\nHow can we help you today?"
    buttons = ["📅 Book a trial", "💰 View pricing", "📍 Get location", "👤 Talk to trainer"]
    
    result = twilio_service.send_message_with_buttons(to_number, message, buttons)
    
    if result.get("success"):
        print(f"✅ Message sent successfully!")
        print(f"Message SID: {result.get('message_sid')}")
    else:
        print(f"❌ Failed to send message")
        print(f"Error: {result.get('error')}")


if __name__ == "__main__":
    print("=" * 60)
    print("Twilio WhatsApp Integration Test")
    print("=" * 60)
    
    # Test configuration
    if not test_twilio_config():
        sys.exit(1)
    
    # Get phone number from command line
    if len(sys.argv) < 2:
        print("\n⚠️  Usage: python test_twilio.py <phone_number>")
        print("Example: python test_twilio.py +919876543210")
        sys.exit(1)
    
    phone_number = sys.argv[1]
    
    # Ensure whatsapp: prefix
    if not phone_number.startswith("whatsapp:"):
        phone_number = f"whatsapp:{phone_number}"
    
    # Run tests
    test_send_message(phone_number)
    
    print("\n" + "=" * 60)
    print("Test completed!")
    print("=" * 60)
