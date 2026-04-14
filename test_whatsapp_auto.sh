#!/bin/bash

# One-Command WhatsApp Bot Test
# This script tests the entire flow automatically

echo "🚀 Starting Complete WhatsApp Bot Test"
echo "======================================"

# Check if backend is running
if ! curl -s http://127.0.0.1:8000/health > /dev/null 2>&1; then
    echo "❌ Backend not running on port 8000"
    echo "   Start with: cd backend && python3 -m uvicorn app.main:app --reload"
    exit 1
fi

echo "✅ Backend is running"

# Test conversation flow
echo ""
echo "📱 Testing WhatsApp Conversation..."
echo "======================================"

# Message 1: Greeting
echo ""
echo "User: Hi"
curl -s -X POST http://127.0.0.1:8000/api/v1/whatsapp/webhook \
  -F "MessageSid=SM001" \
  -F "From=whatsapp:+916377994353" \
  -F "To=whatsapp:+14155238886" \
  -F "Body=Hi" \
  -F "ProfileName=Test User" | jq -r '.status'

sleep 2

# Message 2: Interest
echo ""
echo "User: I want to join"
curl -s -X POST http://127.0.0.1:8000/api/v1/whatsapp/webhook \
  -F "MessageSid=SM002" \
  -F "From=whatsapp:+916377994353" \
  -F "To=whatsapp:+14155238886" \
  -F "Body=I want to join" \
  -F "ProfileName=Test User" | jq -r '.status'

sleep 2

# Message 3: Name
echo ""
echo "User: My name is Rahul"
curl -s -X POST http://127.0.0.1:8000/api/v1/whatsapp/webhook \
  -F "MessageSid=SM003" \
  -F "From=whatsapp:+916377994353" \
  -F "To=whatsapp:+14155238886" \
  -F "Body=My name is Rahul" \
  -F "ProfileName=Test User" | jq -r '.status'

sleep 2

# Message 4: Email
echo ""
echo "User: rahul@example.com"
curl -s -X POST http://127.0.0.1:8000/api/v1/whatsapp/webhook \
  -F "MessageSid=SM004" \
  -F "From=whatsapp:+916377994353" \
  -F "To=whatsapp:+14155238886" \
  -F "Body=rahul@example.com" \
  -F "ProfileName=Test User" | jq -r '.status'

echo ""
echo "======================================"
echo "✅ Conversation test complete!"
echo ""
echo "📊 Check backend logs to see bot responses"
echo "💡 Lead should be created in database"
echo ""
echo "To view leads:"
echo "  curl http://127.0.0.1:8000/api/v1/leads"
