# Local LLM with Google Maps Integration

This project implements a local LLM that can output Google Maps when users ask about places to go, eat, or other locations. Users can view location directions on embedded maps or open links to Google Maps.

## Features

- Local LLM integration using Open WebUI
- Google Maps API integration for location search and directions
- **Auto-location detection** with browser geolocation
- **Current location support** with GPS coordinates
- Secure API key management
- Embedded maps and direct links to Google Maps
- RESTful API backend
- **Smart location-based search** with city detection

## Project Structure

```
sayyid-HeyPico.ai/
├── backend/                 # Python FastAPI backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py         # FastAPI application
│   │   ├── config.py       # Configuration settings
│   │   ├── models.py       # Pydantic models
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── maps_service.py  # Google Maps API service
│   │   │   └── llm_service.py   # LLM integration service
│   │   └── api/
│   │       ├── __init__.py
│   │       └── routes.py   # API routes
│   ├── requirements.txt
│   └── .env.example
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   └── App.js
│   ├── package.json
│   └── public/
├── docker-compose.yml      # Docker setup for easy deployment
├── .env.example           # Environment variables template
└── README.md
```

## Setup Instructions

### Prerequisites

1. **Google Cloud Account Setup:**
   - Create a new Google Cloud account at https://console.cloud.google.com/
   - Enable Google Maps Platform APIs:
     - Places API
     - Geocoding API
     - Directions API
   - Create API credentials and download the JSON key file

2. **Open WebUI Setup:**
   - Follow instructions at https://github.com/open-webui/open-webui
   - Choose a popular LLM (e.g., Llama 2, Mistral, etc.)

### Installation

1. **Clone and setup the project:**
   ```bash
   git clone <repository-url>
   cd sayyid-HeyPico.ai
   ```

2. **Backend Setup:**
   ```bash
   cd backend
   pip install -r requirements.txt
   cp .env.example .env
   # Edit .env with your Google Maps API key
   ```

3. **Frontend Setup:**
   ```bash
   cd frontend
   npm install
   ```

4. **Environment Variables:**
   Create a `.env` file in the root directory:
   ```env
   GOOGLE_MAPS_API_KEY=your_api_key_here
   LLM_BASE_URL=http://localhost:11434
   ```

### Running the Application

1. **Start the backend:**
   ```bash
   cd backend
   uvicorn app.main:app --reload
   ```

2. **Start the frontend:**
   ```bash
   cd frontend
   npm start
   ```

3. **Access the application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## API Endpoints

- `POST /api/chat` - Send a message to the LLM and get location suggestions
- `GET /api/places/{query}` - Search for places using Google Maps API
- `POST /api/directions` - Get directions between two points
- `GET /api/geocode/{coordinates}` - Reverse geocode coordinates to address
- `GET /api/health` - Health check endpoint

## Security Best Practices

- API keys are stored in environment variables
- Rate limiting implemented
- Input validation and sanitization
- CORS configuration for frontend integration

## Usage

1. **Open the web application** at http://localhost:3000
2. **Allow location access** when prompted (optional but recommended)
3. **Ask the LLM** about places to go, eat, or visit
4. **Use current location** by clicking the 📍 button
5. **Specify location** manually in the location field (e.g., "Jakarta", "Bandung")
6. **View results** with real Google Maps data
7. **Click locations** to view on embedded maps or open in Google Maps
8. **Get directions** with routing information

## Assumptions Made

1. **LLM Integration:** Using Open WebUI as suggested, with a local LLM that can understand location-related queries
2. **Google Maps API:** Using Places API for location search and Directions API for routing
3. **Frontend:** React-based interface for better user experience with geolocation support
4. **Backend:** FastAPI for robust API development with automatic documentation
5. **Security:** Environment variables for API keys and proper CORS configuration
6. **Geolocation:** Browser geolocation API for current location detection
7. **Deployment:** Docker setup for easy deployment and scaling (optional)

## Technologies Used

- **Backend:** Python, FastAPI, Google Maps API
- **Frontend:** React, Axios
- **LLM:** Open WebUI with local LLM
- **Deployment:** Docker, Docker Compose 