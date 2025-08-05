from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from typing import List, Optional
import logging

from ..models import (
    ChatRequest, ChatResponse, PlacesSearchRequest, PlacesSearchResponse,
    DirectionsRequest, DirectionsResponse, ErrorResponse
)
from ..services.maps_service import GoogleMapsService
from ..services.llm_service import LLMService
from ..config import settings

logger = logging.getLogger(__name__)

# Rate limiter setup
limiter = Limiter(key_func=get_remote_address)

# Initialize services
maps_service = GoogleMapsService()
llm_service = LLMService()

router = APIRouter(prefix="/api", tags=["api"])

@router.post("/chat", response_model=ChatResponse)
@limiter.limit(f"{settings.rate_limit_per_minute}/minute")
async def chat_with_llm(
    request: Request,
    chat_request: ChatRequest
):
    """
    Send a message to the LLM and get location suggestions
    """
    try:
        # Process the chat request
        response = await llm_service.process_chat_request(
            chat_request.message, 
            chat_request.context
        )
        
        # Extract location keywords and search for places
        location_keywords = llm_service.extract_location_keywords(response.message)
        
        locations = []
        # If no keywords found, try to extract from the message itself
        if not location_keywords:
            message_lower = chat_request.message.lower()
            if any(word in message_lower for word in ['coffee', 'cafe', 'coffee shop']):
                location_keywords = ['coffee', 'cafe']
            elif any(word in message_lower for word in ['restaurant', 'food', 'eat', 'dining']):
                location_keywords = ['restaurant', 'food']
            elif any(word in message_lower for word in ['hotel', 'accommodation', 'stay']):
                location_keywords = ['hotel', 'accommodation']
            elif any(word in message_lower for word in ['shopping', 'mall', 'store']):
                location_keywords = ['shopping', 'mall']
            elif any(word in message_lower for word in ['park', 'recreation']):
                location_keywords = ['park', 'recreation']
        
        for keyword in location_keywords[:3]:  # Limit to 3 searches
            try:
                # Use location from request if provided
                search_location = chat_request.location if hasattr(chat_request, 'location') and chat_request.location else None
                places = await maps_service.search_places(keyword, location=search_location)
                locations.extend(places[:2])  # Limit to 2 places per keyword
            except Exception as e:
                logger.warning(f"Failed to search for '{keyword}': {str(e)}")
                continue
        
        response.locations = locations
        return response
        
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/places/{query}", response_model=PlacesSearchResponse)
@limiter.limit(f"{settings.rate_limit_per_minute}/minute")
async def search_places(
    request: Request,
    query: str,
    location: Optional[str] = None,
    radius: int = 5000
):
    """
    Search for places using Google Maps API
    """
    try:
        places = await maps_service.search_places(query, location, radius)
        
        return PlacesSearchResponse(
            places=places,
            query=query,
            total_results=len(places)
        )
        
    except Exception as e:
        logger.error(f"Error in places search: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/directions", response_model=DirectionsResponse)
@limiter.limit(f"{settings.rate_limit_per_minute}/minute")
async def get_directions(
    request: Request,
    directions_request: DirectionsRequest
):
    """
    Get directions between two points
    """
    try:
        directions = await maps_service.get_directions(
            directions_request.origin,
            directions_request.destination,
            directions_request.mode
        )
        
        if not directions:
            raise HTTPException(status_code=404, detail="No route found")
        
        return DirectionsResponse(
            directions=directions,
            status="success"
        )
        
    except Exception as e:
        logger.error(f"Error in directions: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/geocode/{coordinates}")
async def reverse_geocode(
    request: Request,
    coordinates: str
):
    """
    Reverse geocode coordinates to get address
    """
    try:
        lat, lng = map(float, coordinates.split(','))
        address = await maps_service.reverse_geocode(lat, lng)
        
        if address:
            return {"address": address, "coordinates": coordinates}
        else:
            raise HTTPException(status_code=404, detail="Address not found")
            
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid coordinates format")
    except Exception as e:
        logger.error(f"Error in reverse geocode: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {"status": "healthy", "service": "LLM Maps API"} 