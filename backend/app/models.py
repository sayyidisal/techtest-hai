from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime

class ChatRequest(BaseModel):
    message: str = Field(..., description="User's message to the LLM")
    context: Optional[str] = Field(None, description="Additional context for the LLM")
    location: Optional[str] = Field(None, description="Location to search around (e.g., 'Jakarta', 'Bandung')")

class LocationInfo(BaseModel):
    name: str
    address: str
    place_id: str
    latitude: float
    longitude: float
    rating: Optional[float] = None
    types: List[str] = []
    google_maps_url: str

class DirectionInfo(BaseModel):
    origin: str
    destination: str
    distance: str
    duration: str
    steps: List[str] = []
    google_maps_url: str

class ChatResponse(BaseModel):
    message: str
    locations: List[LocationInfo] = []
    directions: Optional[DirectionInfo] = None
    timestamp: Optional[datetime] = None

class PlacesSearchRequest(BaseModel):
    query: str = Field(..., description="Search query for places")
    location: Optional[str] = Field(None, description="Location to search around")
    radius: Optional[int] = Field(5000, description="Search radius in meters")

class PlacesSearchResponse(BaseModel):
    places: List[LocationInfo]
    query: str
    total_results: int

class DirectionsRequest(BaseModel):
    origin: str = Field(..., description="Starting location")
    destination: str = Field(..., description="Destination location")
    mode: Optional[str] = Field("driving", description="Travel mode: driving, walking, bicycling, transit")

class DirectionsResponse(BaseModel):
    directions: DirectionInfo
    status: str

class ErrorResponse(BaseModel):
    error: str
    detail: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.now) 