# Quick Start Guide

## Prerequisites Check

Before starting, ensure you have:

1. **Google Gemini API Key**
   ```bash
   # Get your free API key from:
   # https://makersuite.google.com/app/apikey
   
   # Free tier includes:
   # - 15 requests per minute
   # - 1500 requests per day
   # - No credit card required
   ```

2. **Docker and Docker Compose installed**
   ```bash
   docker --version
   docker-compose --version
   ```

## Start the System

### Option 1: Using the startup script (Recommended)
```bash
./start.sh
```

### Option 2: Manual start
```bash
# Copy environment file
cp backend/.env.example backend/.env

# Edit .env and add your Gemini API key
nano backend/.env
# Set: GEMINI_API_KEY=your_actual_api_key_here

# Start all services
docker-compose up --build
```

## Access the Application

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## Test the System

1. Open http://localhost:5173
2. Enter a business description, for example:
   ```
   I run a small gym in Jaipur, want more members especially women
   ```
3. Click "Generate Marketing System"
4. Watch the pipeline progress through 5 stages
5. Explore the generated:
   - Marketing strategy with personas
   - Content pieces for different platforms
   - Landing page preview
   - WhatsApp bot simulator
   - Lead capture form

## Sample Inputs to Try

```
I run a dental clinic in Mumbai, want more appointments
```

```
Home bakery, want online cake orders
```

```
Driving school, need student enquiries
```

```
I fix cars and want more walk-ins
```

## Troubleshooting

### "Invalid API Key" or "Authentication Error"
```bash
# Verify your API key is correct
cat backend/.env | grep GEMINI_API_KEY

# Get a new key from:
# https://makersuite.google.com/app/apikey

# Update .env file
nano backend/.env
```

### "Rate Limit Exceeded"
```bash
# Free tier limits:
# - 15 requests per minute
# - 1500 requests per day

# Wait a minute and try again
# Or upgrade to paid tier for higher limits
```

### "Port already in use"
```bash
# Stop existing containers
docker-compose down

# Check what's using the port
lsof -i :8000  # Backend
lsof -i :5173  # Frontend

# Kill the process or change ports in docker-compose.yml
```

### "Database locked" error
```bash
# Stop containers
docker-compose down

# Remove database volume
docker volume rm ai-marketing-agent_backend-db

# Restart
docker-compose up --build
```

### Frontend not connecting to backend
1. Check backend is running: `curl http://localhost:8000/health`
2. Check browser console for CORS errors
3. Verify `CORS_ORIGINS` in `backend/.env` includes `http://localhost:5173`

## Development Mode

### Backend only (without Docker)
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Set environment variables
export GEMINI_API_KEY=your_api_key_here

uvicorn app.main:app --reload
```

### Frontend only (without Docker)
```bash
cd frontend
npm install
npm run dev
```

## Next Steps

1. **Customize prompts**: Edit files in `backend/app/prompts/`
2. **Add new agents**: Follow the guide in README.md
3. **Change Gemini model**: Update `GEMINI_MODEL` in `.env` (options: gemini-1.5-flash, gemini-1.5-pro)
4. **Deploy to production**: See README.md production section

## Getting Help

- Check logs: `docker-compose logs -f`
- Backend logs: `docker-compose logs -f backend`
- Frontend logs: `docker-compose logs -f frontend`
- API docs: http://localhost:8000/docs

## Gemini Models Available

| Model | Speed | Quality | Cost | Best For |
|-------|-------|---------|------|----------|
| gemini-1.5-flash | ⚡ Fast | Good | Free | Development, Testing |
| gemini-1.5-pro | Medium | Excellent | Paid | Production, Complex tasks |

Default: `gemini-1.5-flash` (recommended for getting started)
