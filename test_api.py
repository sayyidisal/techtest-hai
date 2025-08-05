#!/usr/bin/env python3
"""
Test script for LLM Maps API
This script demonstrates the functionality of the API endpoints
"""

import requests
import json
import time
from typing import Dict, Any

class LLMMapsAPITester:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.session = requests.Session()
    
    def test_health(self) -> bool:
        """Test the health endpoint"""
        try:
            response = self.session.get(f"{self.base_url}/api/health")
            if response.status_code == 200:
                print("✅ Health check passed")
                return True
            else:
                print(f"❌ Health check failed: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Health check error: {str(e)}")
            return False
    
    def test_chat(self, message: str) -> Dict[str, Any]:
        """Test the chat endpoint"""
        try:
            payload = {
                "message": message,
                "context": "User is looking for places to visit"
            }
            
            print(f"🤖 Sending message: {message}")
            response = self.session.post(f"{self.base_url}/api/chat", json=payload)
            
            if response.status_code == 200:
                data = response.json()
                print("✅ Chat request successful")
                print(f"📝 LLM Response: {data.get('message', 'No message')}")
                
                locations = data.get('locations', [])
                if locations:
                    print(f"📍 Found {len(locations)} locations:")
                    for i, location in enumerate(locations, 1):
                        print(f"   {i}. {location['name']} - {location['address']}")
                else:
                    print("📍 No locations found")
                
                return data
            else:
                print(f"❌ Chat request failed: {response.status_code}")
                print(f"Error: {response.text}")
                return {}
                
        except Exception as e:
            print(f"❌ Chat request error: {str(e)}")
            return {}
    
    def test_places_search(self, query: str) -> Dict[str, Any]:
        """Test the places search endpoint"""
        try:
            print(f"🔍 Searching for places: {query}")
            response = self.session.get(f"{self.base_url}/api/places/{query}")
            
            if response.status_code == 200:
                data = response.json()
                print("✅ Places search successful")
                print(f"📍 Found {data.get('total_results', 0)} places")
                
                places = data.get('places', [])
                for i, place in enumerate(places[:3], 1):  # Show first 3
                    print(f"   {i}. {place['name']} - {place['address']}")
                
                return data
            else:
                print(f"❌ Places search failed: {response.status_code}")
                print(f"Error: {response.text}")
                return {}
                
        except Exception as e:
            print(f"❌ Places search error: {str(e)}")
            return {}
    
    def test_directions(self, origin: str, destination: str) -> Dict[str, Any]:
        """Test the directions endpoint"""
        try:
            payload = {
                "origin": origin,
                "destination": destination,
                "mode": "driving"
            }
            
            print(f"🗺️  Getting directions from {origin} to {destination}")
            response = self.session.post(f"{self.base_url}/api/directions", json=payload)
            
            if response.status_code == 200:
                data = response.json()
                directions = data.get('directions', {})
                print("✅ Directions request successful")
                print(f"📏 Distance: {directions.get('distance', 'N/A')}")
                print(f"⏱️  Duration: {directions.get('duration', 'N/A')}")
                
                return data
            else:
                print(f"❌ Directions request failed: {response.status_code}")
                print(f"Error: {response.text}")
                return {}
                
        except Exception as e:
            print(f"❌ Directions request error: {str(e)}")
            return {}
    
    def run_all_tests(self):
        """Run all API tests"""
        print("🧪 Running LLM Maps API Tests")
        print("=" * 40)
        
        # Test health endpoint
        if not self.test_health():
            print("❌ Health check failed, stopping tests")
            return
        
        print("\n" + "=" * 40)
        
        # Test chat endpoint
        test_messages = [
            "I'm looking for restaurants near me",
            "Where can I find good coffee shops?",
            "I need a hotel in the city center"
        ]
        
        for message in test_messages:
            self.test_chat(message)
            print("-" * 30)
            time.sleep(1)  # Rate limiting
        
        print("\n" + "=" * 40)
        
        # Test places search
        test_queries = [
            "restaurants",
            "coffee shops",
            "hotels"
        ]
        
        for query in test_queries:
            self.test_places_search(query)
            print("-" * 30)
            time.sleep(1)  # Rate limiting
        
        print("\n" + "=" * 40)
        
        # Test directions
        test_routes = [
            ("New York", "Boston"),
            ("Los Angeles", "San Francisco")
        ]
        
        for origin, destination in test_routes:
            self.test_directions(origin, destination)
            print("-" * 30)
            time.sleep(1)  # Rate limiting
        
        print("\n" + "=" * 40)
        print("✅ All tests completed!")

def main():
    """Main function to run the tests"""
    print("🚀 LLM Maps API Test Suite")
    print("This script tests the API endpoints")
    print("Make sure the backend is running on http://localhost:8000")
    print()
    
    # Check if backend is running
    try:
        response = requests.get("http://localhost:8000/api/health", timeout=5)
        if response.status_code != 200:
            print("❌ Backend is not running or not responding")
            print("Please start the backend first:")
            print("  cd backend && uvicorn app.main:app --reload")
            return
    except requests.exceptions.RequestException:
        print("❌ Cannot connect to backend")
        print("Please start the backend first:")
        print("  cd backend && uvicorn app.main:app --reload")
        return
    
    # Run tests
    tester = LLMMapsAPITester()
    tester.run_all_tests()

if __name__ == "__main__":
    main() 