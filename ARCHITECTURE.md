# AI Marketing Employee - Complete System Architecture

## 📖 Table of Contents
1. [What is This Project?](#what-is-this-project)
2. [How Does It Work? (Simple Explanation)](#how-does-it-work-simple-explanation)
3. [System Architecture](#system-architecture)
4. [Complete Data Flow](#complete-data-flow)
5. [Component Details](#component-details)
6. [WhatsApp Integration](#whatsapp-integration)
7. [Automation & Integrations](#automation--integrations)
8. [Technology Stack](#technology-stack)
9. [Deployment](#deployment)
10. [Extension Guide](#extension-guide)

---

## 🎯 What is This Project?

**AI Marketing Employee** is an automated marketing system that helps small business owners create complete marketing campaigns in under 2 minutes.

### The Problem It Solves
Small business owners (gym, dental clinic, restaurant) struggle with:
- ❌ Don't know how to do marketing
- ❌ Can't afford expensive marketing agencies
- ❌ No time to create content for Instagram, Facebook, WhatsApp
- ❌ Don't know how to capture leads
- ❌ Can't build landing pages or chatbots

### The Solution
Business owner types **ONE sentence**: 
> "I run a gym in Jaipur, want more women members"

The system **automatically generates**:
1. ✅ **Marketing Strategy** - 3 target customer personas, 4 best marketing channels
2. ✅ **7 Content Pieces** - Instagram posts, Facebook ads, Google ads, WhatsApp messages
3. ✅ **Landing Page** - Professional webpage with lead capture form
4. ✅ **WhatsApp Bot** - 6-step conversational bot to qualify leads
5. ✅ **Lead Dashboard** - Track all captured leads in real-time

### Real-World Example
**Input:** "I run a dental clinic in Mumbai, need more patients"

**Output (in 90 seconds):**
- 3 customer personas (e.g., "Image-Conscious Professionals 28-45")
- 4 marketing channels (Google Ads, Instagram, WhatsApp, Referrals)
- 7 ready-to-post content pieces
- Landing page: "Get Hollywood Smile in 2 Visits - Book Free Consultation"
- WhatsApp bot that asks: Name → Problem → Budget → Books appointment
- All leads automatically saved to database

---

## 🚀 How Does It Work? (Simple Explanation)

### Step-by-Step User Journey

```
┌─────────────────────────────────────────────────────────────┐
│ STEP 1: Business Owner Opens Website                        │
│ http://localhost:5173                                       │
└─────────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────┐
│ STEP 2: Types Business Description                          │
│ "I run a gym in Jaipur, want more women members"           │
│ [Generate Campaign Button]                                  │
└─────────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────┐
│ STEP 3: AI Agents Work (90 seconds)                        │
│ ⏳ Extracting business info...        [████░░░░] 25%       │
│ ⏳ Creating marketing strategy...     [████████] 50%       │
│ ⏳ Generating content...              [████████] 75%       │
│ ⏳ Building landing page & bot...     [████████] 100%      │
└─────────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────┐
│ STEP 4: Campaign Ready! 🎉                                  │
│                                                             │
│ 📊 Strategy Tab                                             │
│   - 3 Customer Personas                                     │
│   - 4 Marketing Channels                                    │
│   - Unique Selling Proposition                              │
│                                                             │
│ 📝 Content Tab                                              │
│   - 7 Platform-Specific Posts                               │
│   - Instagram, Facebook, Google Ads, WhatsApp, SMS, Email  │
│                                                             │
│ 🌐 Landing Page Tab                                         │
│   - Professional webpage with lead form                     │
│   - Copy-paste ready HTML                                   │
│                                                             │
│ 💬 WhatsApp Bot Tab                                         │
│   - 6-step conversation flow                                │
│   - Test in simulator                                       │
│   - Connect to real WhatsApp                                │
│                                                             │
│ 👥 Leads Tab                                                │
│   - Real-time lead tracking                                 │
│   - Export to CSV                                           │
└─────────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────┐
│ STEP 5: Business Owner Uses Generated Assets                │
│                                                             │
│ ✅ Posts content to Instagram/Facebook                      │
│ ✅ Publishes landing page                                   │
│ ✅ Connects WhatsApp bot (via Twilio)                       │
│ ✅ Starts getting leads!                                    │
└─────────────────────────────────────────────────────────────┘
```

### What Happens Behind the Scenes?

1. **User Input** → Frontend sends to Backend API
2. **Backend** → Creates campaign in database, starts AI pipeline
3. **AI Pipeline** → 5 specialized agents work sequentially:
   - **Extract Agent**: Understands "gym in Jaipur for women"
   - **Strategy Agent**: Creates personas like "Working Women 25-40"
   - **Content Agent**: Writes 7 posts tailored to gym audience
   - **Landing Page Agent**: Designs conversion-optimized page
   - **WhatsApp Agent**: Builds conversation flow
4. **Database** → Saves everything
5. **Frontend** → Polls every 2 seconds, shows progress, displays results

---

## 🏗️ System Architecture

```
┌──────────────────────────────────────────────────────────────┐
│                         Frontend Layer                        │
│  React 18 + Vite + TailwindCSS + Zustand State Management   │
└───────────────────────────┬──────────────────────────────────┘
                            │ HTTP/REST
                            ▼
┌──────────────────────────────────────────────────────────────┐
│                      API Gateway Layer                        │
│              FastAPI + Pydantic Validation                    │
│  Routes: /campaign, /leads, /whatsapp, /health              │
└───────────────────────────┬──────────────────────────────────┘
                            │
                            ▼
┌──────────────────────────────────────────────────────────────┐
│                   Orchestration Layer                         │
│                    LangGraph Workflow                         │
│  State Management + Agent Coordination + Error Handling      │
└───────────────────────────┬──────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        ▼                   ▼                   ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│   Extract    │───▶│   Strategy   │───▶│   Content    │
│    Agent     │    │    Agent     │    │    Agent     │
└──────────────┘    └──────────────┘    └──────────────┘
                                               │
                    ┌──────────────────────────┘
                    ▼
        ┌──────────────────┬──────────────────┐
        ▼                  ▼                  ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│ Lead Capture │    │   WhatsApp   │    │  Dashboard   │
│    Agent     │    │    Agent     │    │    Agent     │
└──────────────┘    └──────────────┘    └──────────────┘
        │                  │                  │
        └──────────────────┴──────────────────┘
                            │
                            ▼
┌──────────────────────────────────────────────────────────────┐
│                      LLM Service Layer                        │
│              Google Gemini API Client + Retry Logic                  │
│           JSON Extraction + Token Management                  │
└───────────────────────────┬──────────────────────────────────┘
                            │
                            ▼
┌──────────────────────────────────────────────────────────────┐
│                    Google Gemini API                          │
│                  Cloud Model Inference                        │
│              (gemini-1.5-flash or gemini-1.5-pro)                       │
└──────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌──────────────────────────────────────────────────────────────┐
│                    Persistence Layer                          │
│         SQLAlchemy ORM + SQLite/PostgreSQL                    │
│    Tables: businesses, campaigns, leads, content             │
└──────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. Frontend Layer

**Technology**: React 18, Vite, TailwindCSS, Zustand

**Components**:
- `InputPanel`: Single-input interface for business description
- `StatusTracker`: Real-time pipeline progress visualization
- `StrategyPanel`: Displays personas, channels, USP
- `ContentPanel`: Grid of generated content pieces
- `LandingPagePreview`: Interactive landing page mockup
- `WhatsAppSimulator`: Chat interface for bot testing
- `LeadsTable`: Real-time lead management

**State Management**:
- Zustand store for global campaign state
- Polling mechanism for status updates (2s interval)
- Optimistic UI updates for lead capture

**API Communication**:
- Centralized Axios client (`api/client.js`)
- Automatic retry on network failures
- Error boundary for graceful degradation

### 2. API Gateway Layer

**Technology**: FastAPI, Pydantic v2

**Routers**:
- `campaign.py`: Campaign generation and retrieval
- `leads.py`: Lead CRUD operations
- `whatsapp.py`: Bot simulation
- `health.py`: System health checks

**Features**:
- Automatic OpenAPI documentation
- Request/response validation via Pydantic
- CORS middleware for cross-origin requests
- Background task execution for long-running pipelines

**Key Endpoints**:
```python
POST   /api/campaign/generate      # Start pipeline
GET    /api/campaign/{id}          # Get full campaign
GET    /api/campaign/{id}/status   # Poll status
POST   /api/leads                  # Create lead
GET    /api/leads                  # List leads
POST   /api/whatsapp/simulate      # Simulate bot
GET    /health                     # Health check
```

### 3. Orchestration Layer

**Technology**: LangGraph

**Core Component**: `MarketingOrchestrator`

**Workflow Graph**:
```
extract → strategy → content → lead_capture → whatsapp → END
```

**State Object**: `GraphState`
```python
{
    "context": MarketingContext,  # Shared data
    "campaign_id": int,            # DB reference
    "db": Session                  # DB session
}
```

**Features**:
- Sequential agent execution
- Shared context passing
- Database persistence after each step
- Error isolation (one agent failure doesn't crash pipeline)
- Status tracking for frontend polling

### 4. Agent Layer

Each agent is a LangGraph node that:
1. Reads shared `MarketingContext`
2. Calls LLM service with specialized prompt
3. Parses and validates LLM response
4. Updates context with its output
5. Persists state to database
6. Returns updated state

**Agent Responsibilities**:

| Agent | Input | Output | Purpose |
|-------|-------|--------|---------|
| Extract | Raw text | business_type, goal, location | Parse natural language |
| Strategy | Business info | personas, channels, USP | Market analysis |
| Content | Strategy | 7 content pieces | Content generation |
| Lead Capture | Content | landing_page | Conversion copy |
| WhatsApp | All above | whatsapp_flow | Bot conversation |

### 5. LLM Service Layer

**Technology**: Google Gemini API

**Class**: `LLMService`

**Features**:
- Async HTTP client (httpx)
- Exponential backoff retry (3 attempts)
- JSON extraction from markdown fences
- Token usage logging
- Timeout handling (120s)

**Request Flow**:
```python
1. Format prompt (system + user)
2. POST to Gemini API
3. Extract response text
4. Parse JSON (handle markdown)
5. Return structured data
```

### 6. Data Layer

**Technology**: SQLAlchemy ORM, SQLite (dev), PostgreSQL (prod)

**Models**:

```python
Business
├── id (PK)
├── name
├── type
├── goal
├── raw_input
└── created_at

Campaign
├── id (PK)
├── business_id (FK)
├── status (enum)
├── context_json (TEXT)
├── created_at
└── completed_at

Lead
├── id (PK)
├── campaign_id (FK)
├── name
├── email
├── phone
├── source
├── metadata_json
└── created_at

Content
├── id (PK)
├── campaign_id (FK)
├── platform
├── content_type
├── body
├── headline
├── cta
└── created_at
```

**Relationships**:
- Business 1:N Campaign
- Campaign 1:N Lead
- Campaign 1:N Content

## Data Flow

### Campaign Generation Flow

```
1. User submits: "I run a gym, need more members"
   ↓
2. Frontend: POST /api/campaign/generate
   ↓
3. Backend: Create Business + Campaign records
   ↓
4. Background Task: Start orchestrator
   ↓
5. Extract Agent: Parse input → business_type="gym", goal="member acquisition"
   ↓ (Update DB)
6. Strategy Agent: Generate 3 personas + 4 channels
   ↓ (Update DB)
7. Content Agent: Create 7 content pieces
   ↓ (Update DB)
8. Lead Capture Agent: Generate landing page
   ↓ (Update DB)
9. WhatsApp Agent: Build 6-step bot flow
   ↓ (Update DB)
10. Frontend: Poll status every 2s, display results when done
```

### Lead Capture Flow

```
1. User fills landing page form
   ↓
2. Frontend: POST /api/leads
   ↓
3. Backend: Create Lead record
   ↓
4. Frontend: Show success message
   ↓
5. LeadsTable: Auto-refresh (10s interval)
```

## Scalability Considerations

### Current Architecture (Single Server)
- Handles ~10 concurrent campaigns
- SQLite for simplicity
- In-memory state

### Production Scaling
1. **Database**: Migrate to PostgreSQL
2. **Queue**: Add Celery/Redis for background tasks
3. **Caching**: Redis for campaign status
4. **Load Balancer**: Nginx for multiple backend instances
5. **LLM**: Google Gemini API (cloud)

## Security

### Current Implementation
- JWT-based auth (placeholder)
- CORS restrictions
- Input validation via Pydantic
- SQL injection prevention (ORM)

### Production Hardening
- Rate limiting (per IP/user)
- API key authentication
- HTTPS only
- Database encryption
- Secrets management (Vault/AWS Secrets)

## Monitoring & Observability

### Logging
- Structured logging (JSON format)
- Log levels: INFO, WARNING, ERROR
- Agent execution tracking
- LLM token usage

### Metrics (Future)
- Campaign completion rate
- Average pipeline duration
- LLM response times
- Lead conversion rate

### Health Checks
- `/health` endpoint
- Database connectivity
- Gemini API availability

## Error Handling

### Agent Failures
- Isolated per agent (one failure doesn't crash pipeline)
- Error stored in `context.errors`
- Campaign status set to "failed"
- Frontend displays error state

### LLM Failures
- 3 retry attempts with exponential backoff
- Fallback to generic responses (future)
- Detailed error logging

### Database Failures
- Transaction rollback
- Connection pool management
- Automatic reconnection

## Extension Points

### Adding New Agents
1. Create agent function in `agents/`
2. Add node to LangGraph workflow
3. Update `MarketingContext` schema
4. Create prompt template
5. Add frontend component (optional)

### Custom LLM Models
1. Update `GEMINI_MODEL` in `.env`
2. Adjust prompts for model capabilities
3. Test output parsing

### Alternative LLM Providers
1. Create new service in `services/`
2. Implement same interface as `LLMService`
3. Update orchestrator to use new service

## Performance Optimization

### Current Bottlenecks
- Sequential agent execution (intentional for context building)
- LLM inference time (~5-30s per agent)
- Database writes after each agent

### Optimization Strategies
1. **Parallel Agents**: Run independent agents concurrently
2. **Caching**: Cache common business types
3. **Streaming**: Stream LLM responses to frontend
4. **Batch Processing**: Generate multiple campaigns in parallel

## Deployment Architecture

### Development
```
Docker Compose
├── Backend Container (FastAPI)
├── Frontend Container (Vite dev server)
└── 
```

### Production
```
Cloud Infrastructure
├── Load Balancer (Nginx/ALB)
├── Backend Cluster (K8s/ECS)
│   ├── API Pods
│   └── Worker Pods (Celery)
├── Database (RDS PostgreSQL)
├── Cache (ElastiCache Redis)
└── LLM Service (Dedicated GPU instance)
```

## Technology Choices Rationale

| Technology | Why Chosen |
|------------|------------|
| FastAPI | Async support, auto docs, Pydantic integration |
| LangGraph | State management, agent orchestration, extensibility |
| Google Gemini | Cloud LLM, fast inference, generous free tier |
| React | Component reusability, ecosystem |
| TailwindCSS | Rapid UI development, consistency |
| SQLite | Zero-config, perfect for dev/small deployments |
| Docker | Consistent environments, easy deployment |

## Future Enhancements

1. **Multi-language Support**: Detect input language, generate in same language
2. **A/B Testing**: Generate multiple content variants
3. **Analytics Dashboard**: Campaign performance metrics
4. **Email Integration**: Auto-send campaigns
5. **CRM Integration**: Sync leads to Salesforce/HubSpot
6. **Voice Input**: Speech-to-text for business description
7. **Image Generation**: AI-generated visuals for content
8. **Scheduling**: Auto-post content to social media


---

## 💬 WhatsApp Integration

### Overview
The system integrates with Twilio WhatsApp API to enable real conversational bots that capture leads automatically.

### Architecture

```
Customer WhatsApp → Twilio Platform → Your Backend Webhook → Process Message → Send Response → Customer
```

### How It Works

**1. Campaign Generation Creates Bot Flow**
```
WhatsApp Agent generates:
{
  "whatsapp_flow": [
    {
      "step": "greet",
      "message": "Hi! Welcome to FitLife Gym 💪",
      "options": ["Learn more", "Book trial"],
      "next_step": "qualify"
    },
    {
      "step": "qualify",
      "message": "What brings you here?",
      "data_to_collect": ["interest"],
      "next_step": "collect_name"
    },
    ...
  ]
}
```

**2. User Sends WhatsApp Message**
```
User: "Hi"
  ↓
Twilio receives message
  ↓
POST to your webhook: /api/v1/whatsapp/webhook
  ↓
Backend processes:
  - Loads campaign flow
  - Matches current conversation step
  - Collects data (name, email, phone)
  - Determines next step
  ↓
Sends response via Twilio API
  ↓
User receives: "Hi! Welcome to FitLife Gym 💪"
```

**3. Lead Auto-Creation**
```
When user provides name:
  ↓
Backend creates Lead record:
  - campaign_id: 1
  - name: "Rahul Kumar"
  - phone: "+919876543210"
  - source: "whatsapp"
  - metadata: {"interest": "weight loss"}
  ↓
Lead appears in dashboard instantly
```

### Components

**Backend Files:**
- `routers/whatsapp.py` - Webhook endpoint, simulate endpoint
- `services/twilio_whatsapp_service.py` - Twilio API wrapper
- `services/mock_whatsapp_service.py` - Local testing without Twilio

**Frontend Files:**
- `components/WhatsAppSimulator.jsx` - Chat UI for testing
- `pages/WhatsAppPage.jsx` - WhatsApp tab

### Configuration

**Environment Variables:**
```bash
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_token_here
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
```

### Testing Modes

**1. UI Simulator (No Twilio needed)**
```
User types in chat UI
  ↓
POST /api/v1/whatsapp/simulate
  ↓
Returns next bot message
```

**2. Local Webhook Testing**
```bash
curl -X POST http://localhost:8000/api/v1/whatsapp/webhook \
  -F "From=whatsapp:+919876543210" \
  -F "Body=Hi"
```

**3. Real WhatsApp (Twilio Sandbox)**
```
User sends to Twilio number
  ↓
Twilio forwards to your webhook (via ngrok)
  ↓
Bot responds in real WhatsApp
```

### Session Management

**In-Memory (Current):**
```python
conversation_sessions = {
  "+919876543210": {
    "current_step": "collect_name",
    "campaign_id": 1,
    "collected_data": {"interest": "weight loss"}
  }
}
```

**Production (Redis):**
```python
redis.setex(
  f"session:{phone}",
  3600,  # 1 hour TTL
  json.dumps(session_data)
)
```

### Lead Capture Logic

```python
# In webhook handler
if "name" in session["collected_data"]:
    # Check if lead already exists
    existing = db.query(Lead).filter(
        Lead.phone == user_phone,
        Lead.campaign_id == campaign_id
    ).first()
    
    if not existing:
        # Create new lead
        lead = Lead(
            campaign_id=campaign_id,
            name=session["collected_data"]["name"],
            phone=user_phone,
            email=session["collected_data"].get("email"),
            source="whatsapp",
            metadata_json=json.dumps(session["collected_data"])
        )
        db.add(lead)
        db.commit()
```

---

## 🔄 Automation & Integrations (n8n/Zapier)

### Overview
Connect the AI Marketing Agent with external tools to automate lead management, content publishing, and follow-ups.

### Architecture

```
AI Marketing Agent
        ↓
   Webhooks / API
        ↓
  n8n / Zapier
        ↓
External Services
(CRM, Email, SMS, Social Media)
```

### Integration Points

**1. Lead Created Event**
```
New lead captured
  ↓
Webhook fires: POST https://n8n.example.com/webhook/lead-created
  ↓
Payload: {
  "event": "lead.created",
  "lead": {
    "name": "Rahul",
    "phone": "+919876543210",
    "source": "whatsapp",
    "campaign_id": 1
  }
}
  ↓
n8n workflow:
  ├─ Add to Google Sheets
  ├─ Send to HubSpot CRM
  ├─ Send welcome email (SendGrid)
  └─ Notify sales team (Slack)
```

**2. Campaign Completed Event**
```
Campaign generation done
  ↓
Webhook fires: POST https://zapier.com/hooks/catch/xxx
  ↓
Payload: {
  "event": "campaign.completed",
  "campaign_id": 1,
  "content": [...7 posts...],
  "landing_page": "..."
}
  ↓
Zapier workflow:
  ├─ Schedule Instagram posts (Buffer)
  ├─ Create Facebook ads
  ├─ Email campaign summary to owner
  └─ Save to Google Drive
```

**3. WhatsApp Conversation Completed**
```
User completes bot flow
  ↓
Webhook fires
  ↓
Payload: {
  "event": "whatsapp.conversation_completed",
  "lead_id": 42,
  "collected_data": {
    "name": "Rahul",
    "interest": "weight loss",
    "budget": "₹5000/month"
  }
}
  ↓
n8n workflow:
  ├─ Send personalized offer via WhatsApp
  ├─ Create calendar appointment
  └─ Add to email nurture sequence
```

### Implementation

**Backend Changes Needed:**

**1. Webhook Service**
```python
# backend/app/services/webhook_service.py

class WebhookService:
    async def send_webhook(self, event: str, data: dict):
        """Send webhook to configured URLs."""
        webhooks = get_webhooks_for_event(event)
        
        for webhook in webhooks:
            try:
                await httpx.post(
                    webhook.url,
                    json={
                        "event": event,
                        "data": data,
                        "timestamp": datetime.utcnow()
                    },
                    headers={"X-Webhook-Secret": webhook.secret}
                )
            except Exception as e:
                log_webhook_failure(webhook.id, e)
```

**2. Trigger Points**
```python
# In leads.py after creating lead
lead = Lead(...)
db.add(lead)
db.commit()

# Send webhook
await webhook_service.send_webhook(
    event="lead.created",
    data=lead.to_dict()
)
```

**3. Automation Router**
```python
# backend/app/routers/automation.py

@router.post("/webhooks/register")
async def register_webhook(
    event_type: str,
    webhook_url: str,
    secret: str
):
    """Register webhook for specific event."""
    webhook = WebhookConfig(
        event_type=event_type,
        webhook_url=webhook_url,
        secret=secret
    )
    db.add(webhook)
    db.commit()
    return {"status": "registered"}

@router.get("/events")
async def list_events():
    """List all available webhook events."""
    return {
        "events": [
            "lead.created",
            "lead.updated",
            "campaign.started",
            "campaign.completed",
            "campaign.failed",
            "whatsapp.message_received",
            "whatsapp.conversation_completed"
        ]
    }
```

### Database Schema

```python
class WebhookConfig(Base):
    __tablename__ = "webhook_configs"
    
    id = Column(Integer, primary_key=True)
    event_type = Column(String)  # "lead.created"
    webhook_url = Column(String)
    secret = Column(String)
    is_active = Column(Boolean, default=True)
    retry_count = Column(Integer, default=3)
    created_at = Column(DateTime)

class WebhookLog(Base):
    __tablename__ = "webhook_logs"
    
    id = Column(Integer, primary_key=True)
    webhook_config_id = Column(Integer, ForeignKey("webhook_configs.id"))
    event_data = Column(Text)
    status = Column(String)  # "success" | "failed"
    response = Column(Text)
    created_at = Column(DateTime)
```

### Frontend UI

**New Page: Automations**
```
/campaign/{id}/automations

Components:
- Event list with toggle switches
- Webhook URL input
- Test webhook button
- Delivery logs table
- Popular templates (n8n/Zapier)
```

### Example n8n Workflow

```
Webhook Trigger
  ↓
Filter (only WhatsApp leads)
  ↓
HTTP Request → HubSpot API
  ↓
HTTP Request → SendGrid API
  ↓
Slack Notification
```

### Example Zapier Zap

```
Trigger: Webhook (Campaign Completed)
  ↓
Action: Buffer (Schedule 7 Instagram posts)
  ↓
Action: Gmail (Email campaign summary)
  ↓
Action: Google Sheets (Log campaign)
```

### Security

**Webhook Signature Verification:**
```python
import hmac
import hashlib

def verify_webhook(payload: str, signature: str, secret: str) -> bool:
    expected = hmac.new(
        secret.encode(),
        payload.encode(),
        hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(expected, signature)
```

### Use Cases

**1. Gym Owner**
```
Lead captured → Add to Google Sheets → Send trial pass via WhatsApp → Create calendar reminder
```

**2. Dental Clinic**
```
Campaign done → Schedule Instagram posts → Create Facebook ads → Email existing patients
```

**3. Restaurant**
```
WhatsApp lead → Send discount code via SMS → Add to Mailchimp → Create reservation
```

---

## 🛠️ Technology Stack

### Backend
- **Framework**: FastAPI 0.104+
- **Language**: Python 3.11+
- **ORM**: SQLAlchemy 2.0
- **Validation**: Pydantic v2
- **AI Orchestration**: LangGraph
- **LLM**: Google Gemini 2.0 Flash / Groq Llama 3.3
- **Messaging**: Twilio WhatsApp API
- **Database**: SQLite (dev), PostgreSQL (prod)

### Frontend
- **Framework**: React 18
- **Build Tool**: Vite 5
- **Styling**: TailwindCSS 3
- **State**: Zustand with persist middleware
- **HTTP Client**: Axios
- **Routing**: React Router v6

### DevOps
- **Containerization**: Docker + Docker Compose
- **Process Manager**: Uvicorn (ASGI server)
- **Reverse Proxy**: Nginx (production)
- **Tunneling**: ngrok (local WhatsApp testing)

### External Services
- **LLM**: Google Gemini API / Groq API
- **WhatsApp**: Twilio API
- **Automation**: n8n / Zapier (optional)

---

## 🚀 Deployment

### Development (Docker Compose)

```bash
docker-compose up --build
```

**Services:**
- Backend: http://localhost:8001
- Frontend: http://localhost:5173

### Production (AWS Example)

```
┌─────────────────────────────────────────┐
│         CloudFront (CDN)                │
│         Static Frontend                 │
└────────────────┬────────────────────────┘
                 │
┌────────────────┴────────────────────────┐
│         ALB (Load Balancer)             │
└────────────────┬────────────────────────┘
                 │
        ┌────────┴────────┐
        │                 │
┌───────▼──────┐  ┌───────▼──────┐
│  ECS Task 1  │  │  ECS Task 2  │
│  (Backend)   │  │  (Backend)   │
└───────┬──────┘  └───────┬──────┘
        │                 │
        └────────┬────────┘
                 │
┌────────────────▼────────────────────────┐
│         RDS PostgreSQL                  │
└─────────────────────────────────────────┘
```

### Environment Variables (Production)

```bash
# LLM
GROQ_API_KEY=gsk_xxxxx
GROQ_MODEL=llama-3.3-70b-versatile

# Database
DATABASE_URL=postgresql://user:pass@rds.amazonaws.com:5432/marketing

# Security
SECRET_KEY=<strong-random-key>

# Twilio
TWILIO_ACCOUNT_SID=ACxxxxx
TWILIO_AUTH_TOKEN=xxxxx
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886

# Webhooks
N8N_WEBHOOK_URL=https://n8n.example.com/webhook/lead-created
WEBHOOK_SECRET=<random-secret>
```

---

## 📚 Extension Guide

### Adding a New Agent

**1. Create Agent File**
```python
# backend/app/agents/email_agent.py

async def email_agent_node(state: GraphState) -> GraphState:
    context = state["context"]
    
    # Call LLM
    prompt = EMAIL_AGENT_PROMPT.format(
        business_type=context.business_type,
        personas=context.personas
    )
    
    response = await llm_service.generate(prompt)
    
    # Update context
    context.email_campaigns = response["campaigns"]
    
    return state
```

**2. Add Prompt**
```python
# backend/app/prompts/__init__.py

EMAIL_AGENT_PROMPT = """
Generate 3 email campaigns for {business_type}...
"""
```

**3. Register in Orchestrator**
```python
# backend/app/agents/orchestrator.py

workflow.add_node("email_agent", self._email_agent_node)
workflow.add_edge("content", "email_agent")
workflow.add_edge("email_agent", "lead_capture")
```

**4. Update Schema**
```python
# backend/app/schemas/context.py

class MarketingContext(BaseModel):
    email_campaigns: Optional[List[dict]] = None
```

**5. Add Frontend Component**
```jsx
// frontend/src/pages/EmailPage.jsx

export default function EmailPage({ campaignData }) {
  const campaigns = campaignData?.email_campaigns || [];
  
  return (
    <div>
      {campaigns.map(campaign => (
        <EmailCampaignCard key={campaign.id} campaign={campaign} />
      ))}
    </div>
  );
}
```

### Adding New LLM Provider

**1. Create Service**
```python
# backend/app/services/openai_service.py

class OpenAIService:
    async def generate(self, prompt: str) -> dict:
        response = await openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}]
        )
        return json.loads(response.choices[0].message.content)
```

**2. Update Config**
```python
# backend/app/config.py

LLM_PROVIDER: str = "openai"  # or "gemini" or "groq"
OPENAI_API_KEY: str = ""
```

**3. Use in Orchestrator**
```python
# backend/app/agents/orchestrator.py

if settings.LLM_PROVIDER == "openai":
    self.llm_service = OpenAIService()
elif settings.LLM_PROVIDER == "gemini":
    self.llm_service = GeminiService()
```

---

## 📊 Performance Metrics

### Current Performance
- Campaign generation: ~90 seconds
- Concurrent campaigns: ~10
- Database: SQLite (single file)
- Memory usage: ~500MB per campaign

### Optimization Targets
- Campaign generation: <60 seconds
- Concurrent campaigns: 100+
- Database: PostgreSQL with connection pooling
- Memory usage: <200MB per campaign

### Bottlenecks
1. **LLM Inference**: 70% of total time
2. **Sequential Execution**: Agents run one after another
3. **Database Writes**: After each agent

### Solutions
1. **Parallel Agents**: Run independent agents concurrently
2. **Streaming**: Stream LLM responses to frontend
3. **Caching**: Cache common business types
4. **Batch Processing**: Generate multiple campaigns in parallel

---

## 🎓 Learning Resources

### For Beginners
- **What is this?** An AI system that creates marketing campaigns automatically
- **How to use?** Type your business description, get complete marketing in 90 seconds
- **No coding needed** for basic usage

### For Developers
- **FastAPI Docs**: https://fastapi.tiangolo.com
- **LangGraph Guide**: https://langchain-ai.github.io/langgraph
- **React Tutorial**: https://react.dev
- **Twilio WhatsApp**: https://www.twilio.com/docs/whatsapp

### For Contributors
- Read `ARCHITECTURE.md` (this file)
- Check `README.md` for setup
- See `TWILIO_QUICKSTART.md` for WhatsApp integration
- Review `WHATSAPP_ARCHITECTURE.md` for detailed flow

---

## 🤝 Contributing

### Areas for Contribution
1. **New Agents**: Email, SMS, Video content
2. **UI Improvements**: Animations, dark mode, mobile responsive
3. **Integrations**: More CRM, social media platforms
4. **Performance**: Caching, parallel execution
5. **Testing**: Unit tests, integration tests
6. **Documentation**: Tutorials, examples

### Development Workflow
1. Fork repository
2. Create feature branch
3. Make changes
4. Test locally with docker-compose
5. Submit pull request

---

**Last Updated**: 2024
**Version**: 1.0.0
**Maintainer**: AI Marketing Agent Team
