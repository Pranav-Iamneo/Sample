from agno.tools import tool
import requests
import os
from typing import Dict, Any, List, Optional
from datetime import datetime

class PlacesTool(tool):
    name = "places_search"
    description = """
    Search for attractions, restaurants, cafes, museums, and points of interest.
    Provides detailed information including:
    - Ratings and reviews
    - Opening hours
    - Price levels
    - Popular times
    - Accessibility information
    """

    def __init__(self):
        super().__init__()
        self.api_key = os.getenv("PLACES_API_KEY")
        self.places_database = self._load_places_database()

    def _load_places_database(self) -> Dict[str, List[Dict]]:
        """Load comprehensive places database by destination."""
        return {
            "paris": [
                {
                    "name": "Eiffel Tower",
                    "type": "landmark",
                    "rating": 4.6,
                    "reviews_count": 425000,
                    "price_level": "$$",
                    "description": "Iconic iron lattice tower on the Champ de Mars",
                    "opening_hours": "9:30 AM - 11:45 PM",
                    "average_visit_duration": "2-3 hours",
                    "best_time_to_visit": "Early morning or sunset",
                    "ticket_price": "26 EUR (summit access)",
                    "accessibility": "Elevator available",
                    "must_see": True
                },
                {
                    "name": "Louvre Museum",
                    "type": "museum",
                    "rating": 4.7,
                    "reviews_count": 380000,
                    "price_level": "$$",
                    "description": "World's largest art museum and historic monument",
                    "opening_hours": "9:00 AM - 6:00 PM (Closed Tuesdays)",
                    "average_visit_duration": "3-4 hours minimum",
                    "best_time_to_visit": "Wednesday/Friday evenings (less crowded)",
                    "ticket_price": "17 EUR",
                    "accessibility": "Wheelchair accessible",
                    "must_see": True
                },
                {
                    "name": "Le Marais District",
                    "type": "neighborhood",
                    "rating": 4.5,
                    "reviews_count": 12000,
                    "price_level": "$$-$$$",
                    "description": "Historic district with trendy boutiques and cafes",
                    "opening_hours": "Always open (shops vary)",
                    "average_visit_duration": "Half day",
                    "best_time_to_visit": "Afternoon for shopping, evening for dining",
                    "ticket_price": "Free to explore",
                    "accessibility": "Cobblestone streets",
                    "must_see": False
                },
                {
                    "name": "L'Ambroisie",
                    "type": "restaurant",
                    "rating": 4.8,
                    "reviews_count": 2500,
                    "price_level": "$$$$",
                    "description": "Three Michelin star French cuisine",
                    "opening_hours": "12:00 PM - 1:30 PM, 8:00 PM - 9:30 PM",
                    "average_visit_duration": "2-3 hours",
                    "best_time_to_visit": "Reserve weeks in advance",
                    "ticket_price": "200-400 EUR per person",
                    "accessibility": "Call ahead",
                    "must_see": False
                }
            ],
            "tokyo": [
                {
                    "name": "Senso-ji Temple",
                    "type": "temple",
                    "rating": 4.5,
                    "reviews_count": 95000,
                    "price_level": "Free",
                    "description": "Ancient Buddhist temple in Asakusa",
                    "opening_hours": "6:00 AM - 5:00 PM",
                    "average_visit_duration": "1-2 hours",
                    "best_time_to_visit": "Early morning to avoid crowds",
                    "ticket_price": "Free",
                    "accessibility": "Wheelchair accessible main areas",
                    "must_see": True
                },
                {
                    "name": "TeamLab Borderless",
                    "type": "museum",
                    "rating": 4.7,
                    "reviews_count": 42000,
                    "price_level": "$$",
                    "description": "Digital art museum with immersive installations",
                    "opening_hours": "10:00 AM - 7:00 PM",
                    "average_visit_duration": "2-3 hours",
                    "best_time_to_visit": "Weekday mornings",
                    "ticket_price": "3200 JPY",
                    "accessibility": "Wheelchair accessible",
                    "must_see": True
                },
                {
                    "name": "Tsukiji Outer Market",
                    "type": "market",
                    "rating": 4.4,
                    "reviews_count": 38000,
                    "price_level": "$-$$",
                    "description": "Fresh seafood and street food market",
                    "opening_hours": "5:00 AM - 2:00 PM (varies by shop)",
                    "average_visit_duration": "2 hours",
                    "best_time_to_visit": "Early morning for freshest options",
                    "ticket_price": "Free to explore",
                    "accessibility": "Narrow pathways, can be crowded",
                    "must_see": True
                },
                {
                    "name": "Sukiyabashi Jiro",
                    "type": "restaurant",
                    "rating": 4.9,
                    "reviews_count": 1800,
                    "price_level": "$$$$",
                    "description": "World-famous sushi restaurant",
                    "opening_hours": "By reservation only",
                    "average_visit_duration": "30-45 minutes",
                    "best_time_to_visit": "Reserve months in advance",
                    "ticket_price": "30,000+ JPY",
                    "accessibility": "Limited space",
                    "must_see": False
                }
            ],
            "bali": [
                {
                    "name": "Tegalalang Rice Terraces",
                    "type": "nature",
                    "rating": 4.3,
                    "reviews_count": 28000,
                    "price_level": "$",
                    "description": "Stunning rice paddies with scenic jungle swings",
                    "opening_hours": "8:00 AM - 6:00 PM",
                    "average_visit_duration": "2 hours",
                    "best_time_to_visit": "Morning for best light",
                    "ticket_price": "20,000 IDR donation",
                    "accessibility": "Steep stairs",
                    "must_see": True
                },
                {
                    "name": "Ubud Monkey Forest",
                    "type": "nature",
                    "rating": 4.4,
                    "reviews_count": 52000,
                    "price_level": "$",
                    "description": "Sacred forest sanctuary with free-roaming monkeys",
                    "opening_hours": "9:00 AM - 6:00 PM",
                    "average_visit_duration": "1-2 hours",
                    "best_time_to_visit": "Early morning or late afternoon",
                    "ticket_price": "80,000 IDR",
                    "accessibility": "Uneven paths",
                    "must_see": True
                },
                {
                    "name": "Locavore",
                    "type": "restaurant",
                    "rating": 4.7,
                    "reviews_count": 3200,
                    "price_level": "$$$",
                    "description": "Award-winning restaurant with Indonesian ingredients",
                    "opening_hours": "12:00 PM - 3:00 PM, 6:00 PM - 10:00 PM",
                    "average_visit_duration": "2-3 hours",
                    "best_time_to_visit": "Reserve in advance",
                    "ticket_price": "1,000,000 IDR tasting menu",
                    "accessibility": "Wheelchair accessible",
                    "must_see": False
                }
            ],
            "dubai": [
                {
                    "name": "Burj Khalifa",
                    "type": "landmark",
                    "rating": 4.7,
                    "reviews_count": 235000,
                    "price_level": "$$-$$$",
                    "description": "World's tallest building with observation decks",
                    "opening_hours": "8:30 AM - 11:00 PM",
                    "average_visit_duration": "2 hours",
                    "best_time_to_visit": "Sunset time (book in advance)",
                    "ticket_price": "149-378 AED depending on level",
                    "accessibility": "Fully accessible",
                    "must_see": True
                },
                {
                    "name": "Dubai Mall",
                    "type": "shopping",
                    "rating": 4.6,
                    "reviews_count": 180000,
                    "price_level": "$$-$$$$",
                    "description": "One of world's largest malls with aquarium",
                    "opening_hours": "10:00 AM - 12:00 AM",
                    "average_visit_duration": "3-4 hours",
                    "best_time_to_visit": "Weekday mornings",
                    "ticket_price": "Free entry (aquarium separate)",
                    "accessibility": "Fully accessible",
                    "must_see": True
                },
                {
                    "name": "Gold Souk",
                    "type": "market",
                    "rating": 4.3,
                    "reviews_count": 42000,
                    "price_level": "$$-$$$$",
                    "description": "Traditional gold and jewelry market",
                    "opening_hours": "10:00 AM - 10:00 PM (Closed Fridays AM)",
                    "average_visit_duration": "1-2 hours",
                    "best_time_to_visit": "Evening when cooler",
                    "ticket_price": "Free to browse",
                    "accessibility": "Crowded narrow lanes",
                    "must_see": True
                }
            ]
        }

    def run(self, query: str, location: str, type_filter: Optional[str] = None) -> Dict[str, Any]:
        """
        Search for places in a location.

        Args:
            query: What to search for (e.g., "restaurants", "museums")
            location: City or destination
            type_filter: Optional filter (restaurant, museum, landmark, etc.)

        Returns:
            Dict containing matching places with details
        """
        location_lower = location.lower().strip()

        # Try Google Places API first if available
        if self.api_key:
            try:
                return self._search_google_places(query, location)
            except Exception as e:
                print(f"API error: {e}. Using local database.")

        # Use local database
        return self._search_local_database(query, location_lower, type_filter)

    def _search_google_places(self, query: str, location: str) -> Dict[str, Any]:
        """Search using Google Places API."""
        url = f"https://maps.googleapis.com/maps/api/place/textsearch/json"
        params = {
            "query": f"{query} in {location}",
            "key": self.api_key
        }

        response = requests.get(url, params=params)
        data = response.json()

        places = []
        for result in data.get("results", [])[:10]:
            places.append({
                "name": result["name"],
                "rating": result.get("rating", "N/A"),
                "address": result.get("formatted_address", "N/A"),
                "price_level": "$" * result.get("price_level", 2),
                "types": result.get("types", []),
                "open_now": result.get("opening_hours", {}).get("open_now", "Unknown")
            })

        return {
            "location": location,
            "query": query,
            "places": places,
            "source": "google_places_api",
            "count": len(places)
        }

    def _search_local_database(self, query: str, location: str, type_filter: Optional[str] = None) -> Dict[str, Any]:
        """Search local database for places."""
        if location not in self.places_database:
            return {
                "location": location,
                "query": query,
                "places": [],
                "message": f"No local data for {location}. Please use Google Places API or add data.",
                "source": "local_database"
            }

        places = self.places_database[location]

        # Filter by type if specified
        if type_filter:
            places = [p for p in places if p["type"].lower() == type_filter.lower()]

        # Filter by query
        query_lower = query.lower()
        if query_lower not in ["all", "everything", ""]:
            places = [p for p in places if
                     query_lower in p["name"].lower() or
                     query_lower in p["type"].lower() or
                     query_lower in p["description"].lower()]

        # Categorize results
        must_see = [p for p in places if p.get("must_see", False)]
        highly_rated = [p for p in places if p.get("rating", 0) >= 4.5]

        return {
            "location": location.title(),
            "query": query,
            "total_results": len(places),
            "places": places,
            "must_see_attractions": must_see,
            "highly_rated": highly_rated,
            "categories": list(set(p["type"] for p in places)),
            "source": "local_database",
            "last_updated": datetime.now().isoformat()
        }

    def get_place_details(self, place_name: str, location: str) -> Dict[str, Any]:
        """Get detailed information about a specific place."""
        location_lower = location.lower().strip()

        if location_lower not in self.places_database:
            return {"error": f"No data for {location}"}

        for place in self.places_database[location_lower]:
            if place["name"].lower() == place_name.lower():
                return {
                    "place": place,
                    "recommendations": self._generate_place_recommendations(place)
                }

        return {"error": f"Place {place_name} not found in {location}"}

    def _generate_place_recommendations(self, place: Dict) -> Dict[str, str]:
        """Generate recommendations for visiting a place."""
        recommendations = {
            "timing": place.get("best_time_to_visit", "Check current conditions"),
            "duration": place.get("average_visit_duration", "Plan accordingly"),
            "budget": place.get("ticket_price", "Check current prices")
        }

        if place.get("rating", 0) >= 4.5:
            recommendations["note"] = "Highly rated - definitely worth a visit!"

        if place.get("must_see", False):
            recommendations["priority"] = "Must-see attraction - make this a priority!"

        return recommendations
