#!/bin/bash

echo "🚀 Setting up LLM Maps Project"
echo "================================"

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file from template..."
    cp .env.example .env
    echo "⚠️  Please edit .env file and add your Google Maps API key!"
    echo "   You can get one from: https://console.cloud.google.com/"
fi

# Check if Google Maps API key is set
if grep -q "your_google_maps_api_key_here" .env; then
    echo "⚠️  Please update the .env file with your Google Maps API key!"
    echo "   You can get one from: https://console.cloud.google.com/"
    echo "   Enable these APIs: Places API, Geocoding API, Directions API"
fi

echo ""
echo "📋 Setup Instructions:"
echo "1. Get a Google Maps API key from: https://console.cloud.google.com/"
echo "2. Enable these APIs: Places API, Geocoding API, Directions API"
echo "3. Update the .env file with your API key"
echo "4. Run: docker-compose up -d"
echo "5. Access the application at: http://localhost:3000"
echo ""
echo "🔧 Alternative setup (without Docker):"
echo "1. Backend: cd backend && pip install -r requirements.txt && uvicorn app.main:app --reload"
echo "2. Frontend: cd frontend && npm install && npm start"
echo ""
echo "📚 For more information, see README.md" 