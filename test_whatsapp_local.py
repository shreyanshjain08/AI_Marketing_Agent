#!/usr/bin/env python3
"""
Local WhatsApp Integration Test - No ngrok needed!
Simulates Twilio webhook calls locally for testing.
"""

import requests
import json
import sys

BASE_URL = "http://127.0.0.1:8000"

def test_webhook(user_phone="+919876543210", message="Hi"):
    """Simulate incoming WhatsApp message from Twilio."""
    
    print(f"\n📱 Simulating WhatsApp message from {user_phone}")
    print(f"💬 Message: {message}")
    print("-" * 60)
    
    # Simulate Twilio webhook payload
    webhook_data = {
        "MessageSid": f"SM{hash(message) % 10**32:032d}",
        "From": f"whatsapp:{user_phone}",
        "To": "whatsapp:+14155238886",
        "Body": message,
        "ProfileName": "Test User"
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/v1/whatsapp/webhook",
            data=webhook_data
        )
        
        print(f"✅ Status: {response.status_code}")
        print(f"📤 Response: {response.json()}")
        
        # Check what message was sent back (from logs)
        print("\n💡 Check your backend logs to see the bot's response!")
        
    except requests.exceptions.ConnectionError:
        print("❌ Backend not running!")
        print("   Start it with: cd backend && uvicorn app.main:app --reload")
    except Exception as e:
        print(f"❌ Error: {e}")

def test_send_message(campaign_id=1, to_number="+919876543210"):
    """Test sending WhatsApp message."""
    
    print(f"\n📤 Testing send message to {to_number}")
    print("-" * 60)
    
    payload = {
        "campaign_id": campaign_id,
        "to_number": to_number,
        "step": "greet"
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/v1/whatsapp/send",
            json=payload
        )
        
        print(f"✅ Status: {response.status_code}")
        print(f"📤 Response: {json.dumps(response.json(), indent=2)}")
        
    except requests.exceptions.ConnectionError:
        print("❌ Backend not running!")
    except Exception as e:
        print(f"❌ Error: {e}")

def interactive_test():
    """Interactive conversation test."""
    
    print("\n" + "="*60)
    print("🤖 WhatsApp Bot Local Test (No Twilio/ngrok needed)")
    print("="*60)
    
    phone = input("\n📱 Enter test phone number [+919876543210]: ").strip() or "+919876543210"
    
    print(f"\n💬 Starting conversation with {phone}")
    print("   Type 'quit' to exit\n")
    
    while True:
        message = input("You: ").strip()
        
        if message.lower() in ['quit', 'exit', 'q']:
            print("\n👋 Test ended!")
            break
        
        if not message:
            continue
        
        test_webhook(phone, message)
        print()

if __name__ == "__main__":
    print("="*60)
    print("WhatsApp Integration - Local Test")
    print("="*60)
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "interactive":
            interactive_test()
        elif sys.argv[1] == "send":
            test_send_message()
        else:
            test_webhook(message=sys.argv[1])
    else:
        print("\nUsage:")
        print("  python test_whatsapp_local.py interactive    # Interactive chat")
        print("  python test_whatsapp_local.py send           # Test send message")
        print("  python test_whatsapp_local.py 'Hi'           # Single message test")
        print("\nRunning interactive mode...\n")
        interactive_test()
