# Twilio WhatsApp Sandbox Integration Guide

## Overview

This guide walks you through integrating Twilio's WhatsApp Sandbox with the AI Marketing Agent to enable real WhatsApp conversations with your generated bot flows.

## Prerequisites

1. Twilio account (free tier available)
2. WhatsApp installed on your phone
3. Public URL for webhook (use ngrok for local development)

## Step 1: Get Twilio Credentials

1. Sign up at [Twilio](https://www.twilio.com/try-twilio)
2. Go to [Console Dashboard](https://console.twilio.com/)
3. Copy your **Account SID** and **Auth Token**

## Step 2: Activate WhatsApp Sandbox

1. Go to [Twilio Console > Messaging > Try it out > Send a WhatsApp message](https://console.twilio.com/us1/develop/sms/try-it-out/whatsapp-learn)
2. You'll see a sandbox number (e.g., `+1 415 523 8886`)
3. Send the join code from your WhatsApp to activate (e.g., "join <code>")
4. You'll receive a confirmation message

## Step 3: Configure Environment Variables

Add to `backend/.env`:

```bash
TWILIO_ACCOUNT_SID=your_account_sid_here
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
TWILIO_WEBHOOK_URL=https://your-domain.com/api/whatsapp/webhook
```

## Step 4: Expose Local Server (Development)

### Using ngrok:

```bash
# Install ngrok
brew install ngrok  # macOS
# or download from https://ngrok.com/download

# Start ngrok tunnel
ngrok http 8000

# Copy the HTTPS URL (e.g., https://abc123.ngrok.io)
```

Update `.env`:
```bash
TWILIO_WEBHOOK_URL=https://abc123.ngrok.io/api/whatsapp/webhook
```

## Step 5: Configure Twilio Webhook

1. Go to [Twilio Console > Messaging > Settings > WhatsApp Sandbox Settings](https://console.twilio.com/us1/develop/sms/settings/whatsapp-sandbox)
2. Under "When a message comes in", enter your webhook URL:
   ```
   https://your-domain.com/api/whatsapp/webhook
   ```
3. Set HTTP method to **POST**
4. Click **Save**

## Step 6: Test the Integration

1. Start your backend server:
   ```bash
   cd backend
   uvicorn app.main:app --reload
   ```

2. Generate a campaign through the UI

3. Send a WhatsApp message to your Twilio sandbox number

4. The bot should respond with the greeting from your generated flow!

## API Endpoints

### Webhook (Twilio calls this)
```
POST /api/whatsapp/webhook
```
Receives incoming messages from users.

### Send Message (Your app calls this)
```
POST /api/whatsapp/send
Content-Type: application/json

{
  "campaign_id": 1,
  "to_number": "+919876543210",
  "step": "greet"
}
```

## How It Works

1. **User sends message** → Twilio receives it
2. **Twilio forwards** → Your webhook endpoint
3. **Your bot processes** → Matches message to flow step
4. **Bot responds** → Via Twilio API
5. **User receives** → Response in WhatsApp

## Conversation Flow

The bot uses the generated `whatsapp_flow` from your campaign:

```json
[
  {
    "step": "greet",
    "message": "Hi! 👋 Welcome to [Business Name]",
    "options": ["Learn more", "Book appointment"],
    "next_step": "qualify"
  },
  {
    "step": "qualify",
    "message": "What brings you here today?",
    "data_to_collect": ["interest"],
    "next_step": "collect_name"
  }
]
```

## Lead Capture

When users provide their name, a lead is automatically created:

- **Source**: `whatsapp`
- **Phone**: User's WhatsApp number
- **Name**: Collected from conversation
- **Metadata**: All collected data stored as JSON

## Production Deployment

### 1. Get a Twilio WhatsApp Number

- Sandbox is for testing only
- Apply for a production WhatsApp Business number through Twilio
- Requires business verification

### 2. Use Redis for Sessions

Replace in-memory `conversation_sessions` with Redis:

```python
import redis
redis_client = redis.Redis(host='localhost', port=6379, db=0)
```

### 3. Add Rate Limiting

Prevent abuse with rate limits on webhook endpoint.

### 4. Add Message Queue

Use Celery/RabbitMQ for async message processing.

## Troubleshooting

### Messages not received
- Check webhook URL is publicly accessible
- Verify Twilio webhook configuration
- Check server logs for errors

### Bot not responding
- Ensure campaign has `whatsapp_flow` generated
- Check Twilio credentials are correct
- Verify account has credits

### Sandbox expired
- Sandbox sessions expire after 24 hours
- Re-send join code to reactivate

## Limitations

### Twilio Sandbox:
- 24-hour session timeout
- Limited to pre-approved users
- Cannot initiate conversations (user must message first)

### Production WhatsApp:
- Can send template messages to initiate
- No session timeout
- Requires Facebook Business Manager approval

## Next Steps

1. Test with real users
2. Monitor lead conversion rates
3. Optimize conversation flows based on data
4. Apply for production WhatsApp number
5. Integrate with CRM

## Resources

- [Twilio WhatsApp API Docs](https://www.twilio.com/docs/whatsapp)
- [WhatsApp Business Policy](https://www.whatsapp.com/legal/business-policy)
- [Twilio Sandbox Guide](https://www.twilio.com/docs/whatsapp/sandbox)
