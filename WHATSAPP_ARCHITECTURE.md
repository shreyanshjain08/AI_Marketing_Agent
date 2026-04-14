# WhatsApp Integration Architecture

## System Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                     USER'S WHATSAPP                             │
│                                                                 │
│  User: "Hi, I want to join the gym"                           │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    TWILIO PLATFORM                              │
│                                                                 │
│  • Receives WhatsApp message                                   │
│  • Validates sender                                            │
│  • Forwards to webhook                                         │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼ POST /api/whatsapp/webhook
┌─────────────────────────────────────────────────────────────────┐
│                  YOUR BACKEND (FastAPI)                         │
│                                                                 │
│  1. Receive webhook data                                       │
│     ├─ From: whatsapp:+919876543210                           │
│     ├─ Body: "Hi, I want to join the gym"                     │
│     └─ MessageSid: SMxxxxxxxxxxxx                             │
│                                                                 │
│  2. Load conversation session                                  │
│     ├─ Get/Create session for user                            │
│     ├─ Current step: "greet"                                  │
│     └─ Collected data: {}                                     │
│                                                                 │
│  3. Load campaign & WhatsApp flow                             │
│     ├─ Query database for active campaign                     │
│     └─ Parse whatsapp_flow from context_json                  │
│                                                                 │
│  4. Process message                                            │
│     ├─ Match user input to current step                       │
│     ├─ Determine next step                                    │
│     ├─ Collect data (name, email, etc.)                       │
│     └─ Update session state                                   │
│                                                                 │
│  5. Generate response                                          │
│     ├─ Get next step message                                  │
│     ├─ Format with options/buttons                            │
│     └─ Personalize with collected data                        │
│                                                                 │
│  6. Create lead (if name collected)                           │
│     ├─ Check if lead exists                                   │
│     ├─ Create new lead record                                 │
│     └─ Store in database                                      │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼ Twilio API call
┌─────────────────────────────────────────────────────────────────┐
│                    TWILIO PLATFORM                              │
│                                                                 │
│  • Receives response from your backend                         │
│  • Formats for WhatsApp                                        │
│  • Delivers to user                                            │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                     USER'S WHATSAPP                             │
│                                                                 │
│  Bot: "Great! What's your name?"                              │
│  1. Share my name                                              │
│  2. Learn more first                                           │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow

### Incoming Message
```json
{
  "MessageSid": "SMxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
  "From": "whatsapp:+919876543210",
  "To": "whatsapp:+14155238886",
  "Body": "Hi, I want to join the gym",
  "ProfileName": "John Doe"
}
```

### Session State
```json
{
  "current_step": "qualify",
  "campaign_id": 1,
  "collected_data": {
    "interest": "join gym",
    "name": "John Doe"
  }
}
```

### WhatsApp Flow (from Campaign)
```json
[
  {
    "step": "greet",
    "message": "Hi! 👋 Welcome to FitLife Gym",
    "options": ["Learn more", "Book trial"],
    "next_step": "qualify"
  },
  {
    "step": "qualify",
    "message": "What brings you here today?",
    "data_to_collect": ["interest"],
    "next_step": "collect_name"
  },
  {
    "step": "collect_name",
    "message": "Great! What's your name?",
    "data_to_collect": ["name"],
    "next_step": "collect_phone"
  }
]
```

### Outgoing Response
```python
twilio_service.send_message(
    to_number="whatsapp:+919876543210",
    message="Great! What's your name?\n\n1. Share my name\n2. Learn more first"
)
```

### Lead Created
```json
{
  "id": 42,
  "campaign_id": 1,
  "name": "John Doe",
  "phone": "+919876543210",
  "source": "whatsapp",
  "metadata_json": "{\"interest\": \"join gym\"}",
  "created_at": "2024-01-15T10:30:00Z"
}
```

## Component Interaction

```
┌──────────────┐
│   Twilio     │
│   Webhook    │
└──────┬───────┘
       │
       ▼
┌──────────────────────────────────────────┐
│  whatsapp.py Router                      │
│  ┌────────────────────────────────────┐  │
│  │ POST /webhook                      │  │
│  │  • Parse Twilio data               │  │
│  │  • Load session                    │  │
│  │  • Process message                 │  │
│  └────────┬───────────────────────────┘  │
└───────────┼──────────────────────────────┘
            │
            ▼
┌──────────────────────────────────────────┐
│  Campaign Model                          │
│  • Load campaign                         │
│  • Parse whatsapp_flow                   │
└────────┬─────────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────────┐
│  Conversation Logic                      │
│  • Match user input to step              │
│  • Determine next step                   │
│  • Collect data                          │
└────────┬─────────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────────┐
│  TwilioWhatsAppService                   │
│  • send_message()                        │
│  • send_message_with_buttons()           │
└────────┬─────────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────────┐
│  Lead Model                              │
│  • Create lead record                    │
│  • Store collected data                  │
└──────────────────────────────────────────┘
```

## Sequence Diagram

```
User          Twilio        Backend         Database
 │              │              │               │
 │─Message─────>│              │               │
 │              │              │               │
 │              │─Webhook─────>│               │
 │              │              │               │
 │              │              │─Load Campaign>│
 │              │              │<─────────────│
 │              │              │               │
 │              │              │─Load Session─>│
 │              │              │<─────────────│
 │              │              │               │
 │              │              │ Process       │
 │              │              │ Message       │
 │              │              │               │
 │              │              │─Create Lead──>│
 │              │              │<─────────────│
 │              │              │               │
 │              │<─Send Reply──│               │
 │              │              │               │
 │<─Response────│              │               │
 │              │              │               │
```

## Session Management

### Development (In-Memory)
```python
conversation_sessions = {
    "+919876543210": {
        "current_step": "collect_name",
        "campaign_id": 1,
        "collected_data": {"interest": "join gym"}
    }
}
```

### Production (Redis)
```python
import redis
redis_client = redis.Redis(host='localhost', port=6379)

# Store session
redis_client.setex(
    f"session:{phone_number}",
    3600,  # 1 hour TTL
    json.dumps(session_data)
)

# Retrieve session
session = json.loads(
    redis_client.get(f"session:{phone_number}")
)
```

## Error Handling

```python
try:
    # Process message
    result = process_whatsapp_message(webhook_data)
except CampaignNotFound:
    send_error_message("No active campaign")
except FlowError:
    send_error_message("Conversation error")
except TwilioError as e:
    log_error(f"Twilio API error: {e}")
    return {"status": "error"}
```

## Monitoring Points

1. **Webhook Latency**: Time from Twilio call to response
2. **Message Success Rate**: % of messages sent successfully
3. **Lead Conversion**: % of conversations that create leads
4. **Step Completion**: Which steps users drop off at
5. **Error Rate**: Failed webhook calls or Twilio errors

## Security Considerations

1. **Webhook Validation**: Verify requests are from Twilio
2. **Rate Limiting**: Prevent abuse of webhook endpoint
3. **Data Sanitization**: Clean user input before storage
4. **Session Expiry**: Auto-expire old sessions
5. **PII Protection**: Encrypt sensitive user data

## Scaling Strategy

### Current (Single Server)
- In-memory sessions
- SQLite database
- Direct Twilio API calls

### Production (Distributed)
- Redis for sessions
- PostgreSQL database
- Message queue (Celery/RabbitMQ)
- Load balancer
- Multiple backend instances
