#!/bin/bash

echo "🔍 AI Marketing Employee - System Validation"
echo "=============================================="
echo ""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Counters
PASSED=0
FAILED=0

# Test function
test_check() {
    if [ $? -eq 0 ]; then
        echo -e "${GREEN}✓${NC} $1"
        ((PASSED++))
    else
        echo -e "${RED}✗${NC} $1"
        ((FAILED++))
    fi
}

echo "1. Checking Prerequisites..."
echo "----------------------------"

# Check Docker
docker --version > /dev/null 2>&1
test_check "Docker installed"

# Check Docker Compose
docker-compose --version > /dev/null 2>&1
test_check "Docker Compose installed"

# Check Ollama
curl -s http://localhost:11434/api/tags > /dev/null 2>&1
test_check "Ollama running on localhost:11434"

# Check if llama3.2 model exists
if curl -s http://localhost:11434/api/tags | grep -q "llama3.2"; then
    echo -e "${GREEN}✓${NC} llama3.2 model available"
    ((PASSED++))
else
    echo -e "${YELLOW}⚠${NC} llama3.2 model not found (run: ollama pull llama3.2)"
    ((FAILED++))
fi

echo ""
echo "2. Checking Project Structure..."
echo "--------------------------------"

# Check backend files
[ -f "backend/app/main.py" ]
test_check "Backend main.py exists"

[ -f "backend/app/config.py" ]
test_check "Backend config.py exists"

[ -f "backend/app/agents/orchestrator.py" ]
test_check "Orchestrator exists"

[ -f "backend/requirements.txt" ]
test_check "Backend requirements.txt exists"

# Check frontend files
[ -f "frontend/package.json" ]
test_check "Frontend package.json exists"

[ -f "frontend/src/App.jsx" ]
test_check "Frontend App.jsx exists"

[ -f "frontend/src/api/client.js" ]
test_check "API client exists"

# Check Docker files
[ -f "docker-compose.yml" ]
test_check "docker-compose.yml exists"

[ -f "backend/Dockerfile" ]
test_check "Backend Dockerfile exists"

[ -f "frontend/Dockerfile" ]
test_check "Frontend Dockerfile exists"

echo ""
echo "3. Checking Configuration..."
echo "----------------------------"

# Check .env file
if [ -f "backend/.env" ]; then
    echo -e "${GREEN}✓${NC} .env file exists"
    ((PASSED++))
    
    # Check required env vars
    if grep -q "OLLAMA_API_URL" backend/.env; then
        echo -e "${GREEN}✓${NC} OLLAMA_API_URL configured"
        ((PASSED++))
    else
        echo -e "${RED}✗${NC} OLLAMA_API_URL missing"
        ((FAILED++))
    fi
    
    if grep -q "OLLAMA_MODEL" backend/.env; then
        echo -e "${GREEN}✓${NC} OLLAMA_MODEL configured"
        ((PASSED++))
    else
        echo -e "${RED}✗${NC} OLLAMA_MODEL missing"
        ((FAILED++))
    fi
else
    echo -e "${RED}✗${NC} .env file missing (copy from .env.example)"
    ((FAILED++))
fi

echo ""
echo "4. Testing Backend Components..."
echo "---------------------------------"

# Check if Python syntax is valid
cd backend
python3 -m py_compile app/main.py 2>/dev/null
test_check "main.py syntax valid"

python3 -m py_compile app/config.py 2>/dev/null
test_check "config.py syntax valid"

python3 -m py_compile app/agents/orchestrator.py 2>/dev/null
test_check "orchestrator.py syntax valid"

cd ..

echo ""
echo "5. Testing Frontend Components..."
echo "----------------------------------"

# Check if package.json is valid JSON
cd frontend
python3 -c "import json; json.load(open('package.json'))" 2>/dev/null
test_check "package.json valid JSON"

# Check if vite.config.js exists
[ -f "vite.config.js" ]
test_check "vite.config.js exists"

# Check if tailwind.config.js exists
[ -f "tailwind.config.js" ]
test_check "tailwind.config.js exists"

cd ..

echo ""
echo "6. Docker Validation..."
echo "-----------------------"

# Validate docker-compose.yml
docker-compose config > /dev/null 2>&1
test_check "docker-compose.yml valid"

echo ""
echo "=============================================="
echo "Summary:"
echo "  ${GREEN}Passed: $PASSED${NC}"
echo "  ${RED}Failed: $FAILED${NC}"
echo "=============================================="

if [ $FAILED -eq 0 ]; then
    echo ""
    echo -e "${GREEN}✓ All checks passed! System is ready.${NC}"
    echo ""
    echo "To start the system, run:"
    echo "  ./start.sh"
    echo ""
    echo "Or manually:"
    echo "  docker-compose up --build"
    exit 0
else
    echo ""
    echo -e "${YELLOW}⚠ Some checks failed. Please fix the issues above.${NC}"
    echo ""
    echo "Common fixes:"
    echo "  - Install Ollama: https://ollama.ai"
    echo "  - Pull model: ollama pull llama3.2"
    echo "  - Copy .env: cp backend/.env.example backend/.env"
    exit 1
fi
