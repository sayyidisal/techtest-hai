import googlemaps
import httpx
from typing import List, Optional, Dict, Any
from ..models import LocationInfo, DirectionInfo
from ..config import settings
import logging

logger = logging.getLogger(__name__)

class GoogleMapsService:
    def __init__(self):
        if not settings.google_maps_api_key or settings.google_maps_api_key == "DEMO_KEY":
            logger.warning("Google Maps API key not configured or using demo key. Maps functionality will be limited.")
            self.gmaps = None
        else:
            try:
                self.gmaps = googlemaps.Client(key=settings.google_maps_api_key)
            except Exception as e:
                logger.error(f"Failed to initialize Google Maps client: {str(e)}")
                self.gmaps = None
    
    async def search_places(self, query: str, location: Optional[str] = None, radius: int = 5000) -> List[LocationInfo]:
        """
        Search for places using Google Places API
        """
        if not self.gmaps:
            logger.warning("Google Maps API not available. Returning demo data.")
            # Return demo data
            return [
                LocationInfo(
                    name=f"Demo {query.title()}",
                    address=f"123 Demo Street, Demo City",
                    place_id="demo_place_id",
                    latitude=40.7128,
                    longitude=-74.0060,
                    rating=4.5,
                    types=["restaurant", "food"],
                    google_maps_url="https://www.google.com/maps"
                )
            ]
        
        try:
            # If location is provided, include it in the query
            search_query = query
            location_bias = None
            
            if location:
                # Check if location is coordinates (lat,lng format)
                if ',' in location and location.replace('.', '').replace('-', '').replace(',', '').isdigit():
                    try:
                        lat, lng = map(float, location.split(','))
                        location_bias = f"circle:{radius}@{lat},{lng}"
                        search_query = query
                        logger.info(f"Using coordinates: {lat}, {lng}")
                    except ValueError:
                        search_query = f"{query} in {location}"
                        logger.info(f"Searching for: {search_query}")
                else:
                    search_query = f"{query} in {location}"
                    logger.info(f"Searching for: {search_query}")
            
            # Search for places
            places_result = self.gmaps.places(
                query=search_query,
                radius=radius
            )
            
            locations = []
            for place in places_result.get('results', []):
                location_info = LocationInfo(
                    name=place.get('name', ''),
                    address=place.get('formatted_address', ''),
                    place_id=place.get('place_id', ''),
                    latitude=place['geometry']['location']['lat'],
                    longitude=place['geometry']['location']['lng'],
                    rating=place.get('rating'),
                    types=place.get('types', []),
                    google_maps_url=f"https://www.google.com/maps/place/?q=place_id:{place.get('place_id', '')}"
                )
                locations.append(location_info)
            
            return locations
            
        except Exception as e:
            logger.error(f"Error searching places: {str(e)}")
            raise Exception(f"Failed to search places: {str(e)}")
    
    async def get_place_details(self, place_id: str) -> Optional[LocationInfo]:
        """
        Get detailed information about a specific place
        """
        if not self.gmaps:
            logger.warning("Google Maps API not available. Returning demo data.")
            return LocationInfo(
                name="Demo Place",
                address="123 Demo Street, Demo City",
                place_id=place_id,
                latitude=40.7128,
                longitude=-74.0060,
                rating=4.5,
                types=["restaurant", "food"],
                google_maps_url="https://www.google.com/maps"
            )
        
        try:
            place_details = self.gmaps.place(
                place_id,
                fields=['name', 'formatted_address', 'geometry', 'rating', 'types', 'place_id']
            )
            
            if place_details.get('result'):
                place = place_details['result']
                return LocationInfo(
                    name=place.get('name', ''),
                    address=place.get('formatted_address', ''),
                    place_id=place.get('place_id', ''),
                    latitude=place['geometry']['location']['lat'],
                    longitude=place['geometry']['location']['lng'],
                    rating=place.get('rating'),
                    types=place.get('types', []),
                    google_maps_url=f"https://www.google.com/maps/place/?q=place_id:{place.get('place_id', '')}"
                )
            
            return None
            
        except Exception as e:
            logger.error(f"Error getting place details: {str(e)}")
            raise Exception(f"Failed to get place details: {str(e)}")
    
    async def get_directions(self, origin: str, destination: str, mode: str = "driving") -> Optional[DirectionInfo]:
        """
        Get directions between two points
        """
        if not self.gmaps:
            logger.warning("Google Maps API not available. Returning demo data.")
            return DirectionInfo(
                origin=origin,
                destination=destination,
                distance="10 km",
                duration="20 mins",
                steps=["Demo step 1", "Demo step 2"],
                google_maps_url=f"https://www.google.com/maps/dir/{origin}/{destination}"
            )
        
        try:
            directions_result = self.gmaps.directions(
                origin=origin,
                destination=destination,
                mode=mode
            )
            
            if directions_result:
                route = directions_result[0]
                leg = route['legs'][0]
                
                steps = []
                for step in leg.get('steps', []):
                    steps.append(step.get('html_instructions', ''))
                
                return DirectionInfo(
                    origin=leg.get('start_address', origin),
                    destination=leg.get('end_address', destination),
                    distance=leg.get('distance', {}).get('text', ''),
                    duration=leg.get('duration', {}).get('text', ''),
                    steps=steps,
                    google_maps_url=f"https://www.google.com/maps/dir/{origin}/{destination}"
                )
            
            return None
            
        except Exception as e:
            logger.error(f"Error getting directions: {str(e)}")
            raise Exception(f"Failed to get directions: {str(e)}")
    
    async def geocode_address(self, address: str) -> Optional[Dict[str, float]]:
        """
        Convert address to coordinates
        """
        try:
            geocode_result = self.gmaps.geocode(address)
            if geocode_result:
                location = geocode_result[0]['geometry']['location']
                return {
                    'latitude': location['lat'],
                    'longitude': location['lng']
                }
            return None
            
        except Exception as e:
            logger.error(f"Error geocoding address: {str(e)}")
            raise Exception(f"Failed to geocode address: {str(e)}")
    
    async def reverse_geocode(self, latitude: float, longitude: float) -> Optional[str]:
        """
        Convert coordinates to address
        """
        try:
            reverse_geocode_result = self.gmaps.reverse_geocode((latitude, longitude))
            if reverse_geocode_result:
                return reverse_geocode_result[0]['formatted_address']
            return None
            
        except Exception as e:
            logger.error(f"Error reverse geocoding: {str(e)}")
            raise Exception(f"Failed to reverse geocode: {str(e)}")
    
    def create_maps_url(self, latitude: float, longitude: float, zoom: int = 15) -> str:
        """
        Create a Google Maps URL for a specific location
        """
        return f"https://www.google.com/maps?q={latitude},{longitude}&z={zoom}"
    
    def create_directions_url(self, origin: str, destination: str) -> str:
        """
        Create a Google Maps directions URL
        """
        return f"https://www.google.com/maps/dir/{origin}/{destination}" 