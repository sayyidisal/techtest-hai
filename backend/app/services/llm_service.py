import httpx
import json
import re
from typing import List, Optional, Dict, Any
from datetime import datetime
from ..models import LocationInfo, ChatResponse
from ..config import settings
import logging

logger = logging.getLogger(__name__)

class LLMService:
    def __init__(self):
        self.base_url = settings.llm_base_url
        self.model = settings.llm_model
    
    async def chat_with_llm(self, message: str, context: Optional[str] = None) -> str:
        """
        Send a message to the LLM and get a response
        """
        try:
            # Prepare the prompt with location context
            system_prompt = """You are a helpful assistant that can help users find places to go, eat, visit, etc. 
            When users ask about locations, provide helpful suggestions and include specific place names and addresses when possible.
            If you mention specific places, format them clearly so they can be searched on Google Maps."""
            
            if context:
                system_prompt += f"\n\nContext: {context}"
            
            # Prepare the request payload for Open WebUI
            payload = {
                "model": self.model,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": message}
                ],
                "stream": False,
                "temperature": 0.7,
                "max_tokens": 1000
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/v1/chat/completions",
                    json=payload,
                    timeout=5.0  # Shorter timeout
                )
                
                if response.status_code == 200:
                    result = response.json()
                    return result['choices'][0]['message']['content']
                else:
                    logger.warning(f"LLM API not available, using demo response")
                    return self._get_demo_response(message)
                    
        except Exception as e:
            logger.warning(f"LLM not available, using demo response: {str(e)}")
            return self._get_demo_response(message)
    
    def _get_demo_response(self, message: str) -> str:
        """
        Get a demo response when LLM is not available
        """
        message_lower = message.lower()
        
        if any(word in message_lower for word in ['restaurant', 'food', 'eat', 'dining']):
            return "I can help you find great restaurants! Here are some popular options: Italian restaurants, sushi places, and local cafes. Would you like me to search for specific types of cuisine?"
        
        elif any(word in message_lower for word in ['coffee', 'cafe', 'coffee shop']):
            return "Looking for coffee shops? I can find you some great cafes with excellent coffee, pastries, and a cozy atmosphere. Popular chains like Starbucks and local artisanal coffee shops are available."
        
        elif any(word in message_lower for word in ['hotel', 'accommodation', 'stay', 'lodging']):
            return "Need a place to stay? I can help you find hotels, from budget-friendly options to luxury accommodations. Popular hotel chains and boutique hotels are available in most areas."
        
        elif any(word in message_lower for word in ['shopping', 'mall', 'store', 'retail']):
            return "Looking for shopping options? I can find shopping malls, department stores, and specialty shops. From clothing stores to electronics, there are many options available."
        
        elif any(word in message_lower for word in ['park', 'recreation', 'outdoor']):
            return "Want to enjoy the outdoors? I can help you find parks, hiking trails, and recreational areas. There are beautiful parks and outdoor spaces available for activities."
        
        else:
            return "I'm here to help you find places to go, eat, visit, or explore! You can ask me about restaurants, coffee shops, hotels, shopping centers, parks, and many other types of places. What are you looking for?"
    
    def extract_location_keywords(self, text: str) -> List[str]:
        """
        Extract potential location keywords from LLM response
        """
        # Common location-related keywords
        location_keywords = [
            'restaurant', 'cafe', 'hotel', 'museum', 'park', 'shopping', 'mall',
            'theater', 'cinema', 'hospital', 'school', 'university', 'airport',
            'station', 'bus', 'train', 'subway', 'metro', 'gym', 'fitness',
            'spa', 'salon', 'bank', 'post office', 'library', 'church',
            'temple', 'mosque', 'synagogue', 'market', 'grocery', 'pharmacy'
        ]
        
        # Extract words that might be location names
        words = re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b', text)
        locations = []
        
        for word in words:
            if any(keyword in word.lower() for keyword in location_keywords):
                locations.append(word)
        
        return locations
    
    async def process_chat_request(self, message: str, context: Optional[str] = None) -> ChatResponse:
        """
        Process a chat request and return response with potential locations
        """
        # Get response from LLM
        llm_response = await self.chat_with_llm(message, context)
        
        # Extract potential location keywords
        location_keywords = self.extract_location_keywords(llm_response)
        
        return ChatResponse(
            message=llm_response,
            locations=[],  # Will be populated by maps service
            timestamp=datetime.now()
        ) 