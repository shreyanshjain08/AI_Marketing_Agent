#!/bin/bash

echo "🚀 Starting AI Marketing Employee System..."
echo ""

# Check if Ollama is running
if ! curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo "⚠️  Ollama is not running!"
    echo ""
    echo "Please install and start Ollama:"
    echo "  1. Download from https://ollama.ai"
    echo "  2. Install the application"
    echo "  3. Run: ollama pull llama3.2"
    echo ""
    echo "Once Ollama is running, run this script again."
    echo ""
    echo "Alternatively, you can start the system without Ollama:"
    echo "  docker-compose up"
    echo ""
    echo "(The system will start but won't generate campaigns until Ollama is available)"
    echo ""
    read -p "Start anyway? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
else
    echo "✅ Ollama is running"
fi

# Check if .env exists
if [ ! -f backend/.env ]; then
    echo "📝 Creating .env file from template..."
    cp backend/.env.example backend/.env
fi

echo "✅ Environment configured"
echo ""
echo "🐳 Starting Docker containers..."
echo ""

docker-compose up

echo ""
echo "🎉 System is ready!"
echo "   Frontend: http://localhost:5173"
echo "   Backend API: http://localhost:8000"
echo "   API Docs: http://localhost:8000/docs"
