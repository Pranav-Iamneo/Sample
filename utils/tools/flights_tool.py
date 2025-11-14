from agno.tools import Tool
import requests
import os
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
import random

class FlightSearchToolT(Tool):
    name = "flight_search"
    description = """
    Search for flight options with prices and details.
    Supports:
    - One-way and round-trip searches
    - Multiple airline options
    - Price comparison
    - Duration and layover information
    - Seat availability
    """

    def __init__(self):
        super().__init__()
        self.api_key = os.getenv("FLIGHT_API_KEY")
        self.amadeus_api_key = os.getenv("AMADEUS_API_KEY")
        self.amadeus_api_secret = os.getenv("AMADEUS_API_SECRET")

    def run(self,
            origin: str,
            destination: str,
            departure_date: str,
            return_date: Optional[str] = None,
            passengers: int = 1,
            class_type: str = "economy") -> Dict[str, Any]:
        """
        Search for flights between origin and destination.

        Args:
            origin: Origin airport code (e.g., 'JFK', 'LAX')
            destination: Destination airport code
            departure_date: Departure date (YYYY-MM-DD)
            return_date: Return date for round-trip (optional)
            passengers: Number of passengers
            class_type: economy, business, or first

        Returns:
            Dict containing flight options with prices and details
        """
        # Try real API first if credentials available
        if self.amadeus_api_key and self.amadeus_api_secret:
            try:
                return self._search_amadeus_api(
                    origin, destination, departure_date,
                    return_date, passengers, class_type
                )
            except Exception as e:
                print(f"API error: {e}. Using mock data.")

        # Fallback to comprehensive mock data
        return self._generate_mock_flight_data(
            origin, destination, departure_date,
            return_date, passengers, class_type
        )

    def _search_amadeus_api(self, origin, destination, departure_date,
                            return_date, passengers, class_type) -> Dict[str, Any]:
        """Search using Amadeus API (real implementation)."""
        # Get access token
        auth_url = "https://test.api.amadeus.com/v1/security/oauth2/token"
        auth_data = {
            "grant_type": "client_credentials",
            "client_id": self.amadeus_api_key,
            "client_secret": self.amadeus_api_secret
        }
        auth_response = requests.post(auth_url, data=auth_data)
        access_token = auth_response.json()["access_token"]

        # Search flights
        search_url = "https://test.api.amadeus.com/v2/shopping/flight-offers"
        headers = {"Authorization": f"Bearer {access_token}"}
        params = {
            "originLocationCode": origin,
            "destinationLocationCode": destination,
            "departureDate": departure_date,
            "adults": passengers,
            "travelClass": class_type.upper(),
            "max": 10
        }

        if return_date:
            params["returnDate"] = return_date

        response = requests.get(search_url, headers=headers, params=params)
        return self._parse_amadeus_response(response.json())

    def _parse_amadeus_response(self, data: Dict) -> Dict[str, Any]:
        """Parse Amadeus API response into standardized format."""
        flights = []
        for offer in data.get("data", []):
            flight_info = {
                "price": float(offer["price"]["total"]),
                "currency": offer["price"]["currency"],
                "airline": offer["validatingAirlineCodes"][0],
                "segments": []
            }

            for itinerary in offer["itineraries"]:
                for segment in itinerary["segments"]:
                    flight_info["segments"].append({
                        "departure": segment["departure"]["iataCode"],
                        "arrival": segment["arrival"]["iataCode"],
                        "departure_time": segment["departure"]["at"],
                        "arrival_time": segment["arrival"]["at"],
                        "flight_number": segment["number"],
                        "carrier": segment["carrierCode"]
                    })

            flights.append(flight_info)

        return {"flights": flights, "source": "amadeus_api"}

    def _generate_mock_flight_data(self, origin, destination, departure_date,
                                   return_date, passengers, class_type) -> Dict[str, Any]:
        """Generate realistic mock flight data."""

        # Airport city mapping
        airport_cities = {
            "JFK": "New York", "LAX": "Los Angeles", "ORD": "Chicago",
            "CDG": "Paris", "LHR": "London", "NRT": "Tokyo",
            "DXB": "Dubai", "DPS": "Bali", "BKK": "Bangkok",
            "SYD": "Sydney", "SIN": "Singapore", "HKG": "Hong Kong"
        }

        # Airline data
        airlines = {
            "AA": {"name": "American Airlines", "rating": 4.2},
            "UA": {"name": "United Airlines", "rating": 4.0},
            "DL": {"name": "Delta Airlines", "rating": 4.3},
            "BA": {"name": "British Airways", "rating": 4.4},
            "AF": {"name": "Air France", "rating": 4.1},
            "EK": {"name": "Emirates", "rating": 4.7},
            "SQ": {"name": "Singapore Airlines", "rating": 4.8},
            "QR": {"name": "Qatar Airways", "rating": 4.6},
            "LH": {"name": "Lufthansa", "rating": 4.2},
            "JL": {"name": "Japan Airlines", "rating": 4.5}
        }

        # Base prices by class
        base_prices = {
            "economy": 500,
            "business": 2000,
            "first": 5000
        }

        base_price = base_prices.get(class_type, 500)

        # Generate multiple flight options
        flights = []
        airline_codes = list(airlines.keys())

        for i in range(5):  # Generate 5 options
            airline_code = random.choice(airline_codes)
            airline_info = airlines[airline_code]

            # Price variation
            price_multiplier = random.uniform(0.8, 1.5)
            total_price = base_price * price_multiplier * passengers

            # Number of stops (0-2)
            num_stops = random.choice([0, 0, 1, 1, 2])  # Bias towards fewer stops

            # Flight duration (8-18 hours depending on stops)
            base_duration = random.randint(8, 14)
            layover_time = num_stops * random.randint(2, 5)
            total_duration = base_duration + layover_time

            flight = {
                "option": i + 1,
                "airline": airline_info["name"],
                "airline_code": airline_code,
                "rating": airline_info["rating"],
                "price": round(total_price, 2),
                "currency": "USD",
                "class": class_type,
                "passengers": passengers,
                "price_per_person": round(total_price / passengers, 2),
                "stops": num_stops,
                "total_duration": f"{total_duration}h {random.randint(0, 59)}m",
                "departure": {
                    "airport": origin,
                    "city": airport_cities.get(origin, "Unknown"),
                    "time": f"{random.randint(6, 22)}:{random.randint(0, 59):02d}",
                    "date": departure_date
                },
                "arrival": {
                    "airport": destination,
                    "city": airport_cities.get(destination, "Unknown"),
                    "time": f"{random.randint(6, 22)}:{random.randint(0, 59):02d}",
                    "date": departure_date
                },
                "baggage": {
                    "carry_on": "1 piece (up to 10kg)",
                    "checked": f"{1 if class_type == 'economy' else 2} piece(s) (up to 23kg each)"
                },
                "amenities": self._get_amenities(class_type, airline_code),
                "cancellation_policy": "Flexible" if class_type != "economy" else "Standard",
                "seats_available": random.randint(4, 15)
            }

            flights.append(flight)

        # Sort by price
        flights.sort(key=lambda x: x["price"])

        result = {
            "search_parameters": {
                "origin": origin,
                "destination": destination,
                "departure_date": departure_date,
                "return_date": return_date,
                "passengers": passengers,
                "class": class_type
            },
            "flights": flights,
            "cheapest_option": flights[0],
            "fastest_option": min(flights, key=lambda x: int(x["total_duration"].split("h")[0])),
            "best_rated_option": max(flights, key=lambda x: x["rating"]),
            "recommendations": self._generate_recommendations(flights, class_type),
            "source": "mock_data",
            "last_updated": datetime.now().isoformat()
        }

        if return_date:
            result["return_flights"] = self._generate_mock_flight_data(
                destination, origin, return_date, None, passengers, class_type
            )["flights"][:3]  # Just 3 return options

        return result

    def _get_amenities(self, class_type: str, airline_code: str) -> List[str]:
        """Get amenities based on class and airline."""
        base_amenities = ["In-flight entertainment", "Meals included"]

        if class_type == "business":
            base_amenities.extend([
                "Lie-flat seats",
                "Priority boarding",
                "Lounge access",
                "Premium meals",
                "Extra legroom"
            ])
        elif class_type == "first":
            base_amenities.extend([
                "Private suites",
                "Priority boarding",
                "Lounge access",
                "Gourmet dining",
                "Chauffeur service",
                "Amenity kit"
            ])
        elif class_type == "economy":
            base_amenities.extend(["Standard seat pitch", "Snacks"])

        # Premium airlines get extra amenities
        if airline_code in ["EK", "SQ", "QR"]:
            base_amenities.append("WiFi included")

        return base_amenities

    def _generate_recommendations(self, flights: List[Dict], class_type: str) -> Dict[str, Any]:
        """Generate flight recommendations based on various factors."""
        cheapest = min(flights, key=lambda x: x["price"])
        fastest = min(flights, key=lambda x: int(x["total_duration"].split("h")[0]))
        best_rated = max(flights, key=lambda x: x["rating"])

        return {
            "budget_friendly": f"Option {cheapest['option']} - {cheapest['airline']} at ${cheapest['price']}",
            "fastest": f"Option {fastest['option']} - {fastest['total_duration']}",
            "highest_rated": f"Option {best_rated['option']} - {best_rated['airline']} ({best_rated['rating']}★)",
            "human_intervention_suggested": any(f["price"] > 3000 for f in flights),
            "notes": "Prices may vary. Book early for better rates."
        }
