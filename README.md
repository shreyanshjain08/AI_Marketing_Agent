# AI Marketing Employee - Local Business Growth Agent

A production-grade AI marketing automation system that generates complete marketing ecosystems from a single sentence. Built with FastAPI, LangGraph, Groq/Gemini, React, and TailwindCSS.

## 🎯 What It Does

Business owners describe their business in one sentence (e.g., "I run a dental clinic, get me more patients"), and the system **automatically generates in 90 seconds**:

- ✅ **Marketing Strategy** - 3 target personas, 4 marketing channels, USP analysis
- ✅ **7 Content Pieces** - Instagram, Facebook, Google Ads, WhatsApp, SMS, Email
- ✅ **Landing Page Copy** - Conversion-optimized with lead capture form
- ✅ **Landing Page HTML** - 4 ready-to-deploy templates (download & use immediately)
- ✅ **WhatsApp Bot** - 6-step conversational flow for lead qualification
- ✅ **WhatsApp Integration** - Real Twilio integration for live conversations
- ✅ **Lead Dashboard** - Real-time lead tracking and analytics

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- Groq API Key (free) - Get from [Groq Console](https://console.groq.com/keys)

### Setup (2 minutes)

```bash
# 1. Clone repository
git clone <repository-url>
cd AI_Marketing_Agent

# 2. Configure environment
cp backend/.env.example backend/.env
# Edit backend/.env and add:
# GROQ_API_KEY=your_api_key_here

# 3. Start everything
docker-compose up --build

# 4. Open browser
# http://localhost:5173
```

**That's it!** The system is ready to use.

## 💡 Example Usage

**Input:**
```
I run a gym in Jaipur, want more women members
```

**Output (90 seconds later):**
- 3 detailed customer personas (e.g., "Working Women 25-40")
- 4 marketing channels (Instagram, WhatsApp, Google Ads, Referrals)
- 7 ready-to-post content pieces
- Professional landing page copy
- 4 downloadable HTML landing pages (modern, minimal, bold, dark)
- WhatsApp bot with 6-step conversation flow
- Lead capture system

## 🎨 Landing Page HTML Generator

**NEW FEATURE**: Download ready-to-use HTML landing pages!

- 🎨 **4 Professional Templates**: Modern Gradient, Minimal Clean, Bold Vibrant, Dark Mode
- 📱 **Mobile Responsive**: Works on all devices
- ⚡ **Fast Loading**: Single HTML file, no dependencies
- 📝 **Easy to Customize**: Instructions included in HTML
- 🚀 **Deploy in 2 Minutes**: Upload to Netlify/Vercel/GitHub Pages
- 📊 **Form Connected**: Leads automatically saved to database

**How to use:**
1. Generate campaign
2. Go to Landing Page tab
3. Choose template style
4. Click "Download HTML File"
5. Upload to Netlify (drag & drop)
6. Your landing page is LIVE! ✨

## 🏗️ Tech Stack

**Backend:**
- FastAPI (Python 3.11+)
- LangGraph (AI orchestration)
- Groq API (Llama 3.3 70B) or Google Gemini
- SQLAlchemy + SQLite/PostgreSQL
- Twilio WhatsApp API

**Frontend:**
- React 18 + Vite
- TailwindCSS
- Zustand (state management)

**DevOps:**
- Docker + Docker Compose
- Single command deployment

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/campaign/generate` | Generate new campaign |
| GET | `/api/v1/campaign/{id}` | Get campaign data |
| GET | `/api/v1/campaign/{id}/status` | Check generation status |
| GET | `/api/v1/campaign/{id}/download/landing-page` | Download HTML file |
| GET | `/api/v1/campaign/{id}/preview/landing-page` | Preview in browser |
| POST | `/api/v1/campaign/{id}/generate-html` | Manually generate HTML |
| POST | `/api/v1/leads` | Create lead |
| GET | `/api/v1/leads` | List leads |
| POST | `/api/v1/whatsapp/webhook` | Twilio webhook |
| POST | `/api/v1/whatsapp/simulate` | Test bot |

**API Docs:** http://localhost:8001/docs

## 🔧 Configuration

**Required:**
```bash
GROQ_API_KEY=your_groq_api_key
```

**Optional (WhatsApp):**
```bash
TWILIO_ACCOUNT_SID=your_sid
TWILIO_AUTH_TOKEN=your_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
```

**Database:**
```bash
DATABASE_URL=sqlite:///./marketing.db  # Dev
# DATABASE_URL=postgresql://user:pass@host:5432/db  # Production
```

## 📁 Project Structure

```
AI_Marketing_Agent/
├── backend/
│   ├── app/
│   │   ├── agents/              # AI agents (strategy, content, etc.)
│   │   ├── routers/             # API endpoints
│   │   ├── services/            # Business logic
│   │   │   ├── llm_service.py           # LLM integration
│   │   │   ├── landing_html_generator.py # HTML templates
│   │   │   └── twilio_whatsapp_service.py # WhatsApp
│   │   ├── models/              # Database models
│   │   ├── schemas/             # Pydantic schemas
│   │   └── prompts/             # LLM prompts
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/          # React components
│   │   ├── pages/               # Page components
│   │   └── api/                 # API client
│   └── package.json
├── docker-compose.yml
└── README.md
```

## 💬 WhatsApp Integration

**Connect real WhatsApp to your bot:**

1. Sign up at [Twilio](https://www.twilio.com/try-twilio) (free)
2. Get Account SID & Auth Token
3. Add to `backend/.env`
4. Activate Twilio Sandbox
5. Configure webhook URL
6. Done! Bot responds to real WhatsApp messages

**See:** [TWILIO_QUICKSTART.md](TWILIO_QUICKSTART.md) for detailed setup.

## 🎯 Use Cases

**Gym Owner:**
- Generates personas: "Working Women 25-40", "College Students"
- Creates Instagram posts about fitness transformations
- Builds landing page: "Join Women-Only Gym - First Month Free"
- WhatsApp bot qualifies leads and books trials

**Dental Clinic:**
- Generates personas: "Image-Conscious Professionals 28-45"
- Creates Google Ads: "Hollywood Smile in 2 Visits"
- Landing page with before/after photos
- WhatsApp bot books consultations

**Restaurant:**
- Generates personas: "Foodies 25-40", "Families"
- Creates Facebook posts with menu highlights
- Landing page with reservation form
- WhatsApp bot takes orders

## 🛠️ Development

**Backend only:**
```bash
cd backend
pip3 install -r requirements.txt
python3 -m uvicorn app.main:app --reload
```

**Frontend only:**
```bash
cd frontend
npm install
npm run dev
```

**Test WhatsApp locally:**
```bash
python3 test_whatsapp_local.py interactive
```

## 🚀 Production Deployment

1. Use PostgreSQL instead of SQLite
2. Set strong `SECRET_KEY`
3. Configure production `CORS_ORIGINS`
4. Use environment-specific `.env`
5. Deploy with Docker Compose

## 📚 Documentation

- **Architecture**: [ARCHITECTURE.md](ARCHITECTURE.md) - Complete system design
- **WhatsApp Setup**: [TWILIO_QUICKSTART.md](TWILIO_QUICKSTART.md) - 5-minute integration
- **WhatsApp Architecture**: [WHATSAPP_ARCHITECTURE.md](WHATSAPP_ARCHITECTURE.md) - Technical details
- **Landing Page Guide**: [LANDING_PAGE_INSTRUCTIONS.md](LANDING_PAGE_INSTRUCTIONS.md) - Customization help

## 🐛 Troubleshooting

**Campaign not generating?**
- Check Groq API key in `.env`
- Verify backend is running: `curl http://localhost:8001/health`
- Check backend logs for errors

**Landing page HTML not available?**
- Click "🔄 Generate HTML Templates" button in Landing Page tab
- Wait a few seconds, then try download/preview again

**WhatsApp bot not responding?**
- Ensure campaign is completed
- Check Twilio credentials
- Verify webhook URL is accessible

**Frontend not loading?**
- Clear browser cache
- Check if backend is running on port 8001
- Verify CORS settings

## 🎓 Key Features

✅ **One-Sentence Input** - No complex forms
✅ **90-Second Generation** - Fast AI pipeline
✅ **Production-Ready** - Download & deploy immediately
✅ **Multi-Channel** - 7 platforms covered
✅ **Lead Capture** - Automatic lead management
✅ **WhatsApp Integration** - Real conversations
✅ **HTML Templates** - 4 professional designs
✅ **Mobile Responsive** - Works everywhere
✅ **Free to Use** - Open source MIT license

## 📄 License

MIT License - Free to use, modify, and distribute.

## 🤝 Contributing

Contributions welcome! Please open an issue or PR.

## ⭐ Star This Repo

If you find this useful, please star the repository!

---

**Built with ❤️ for small business owners who need marketing help but can't afford agencies.**
