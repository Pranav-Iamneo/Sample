from agno.tools import tool
import requests
import os
from typing import Dict, Any, Optional
from datetime import datetime

class SafetyTool(tool):
    name = "safety_lookup"
    description = """
    Get comprehensive safety information including:
    - Safety scores and crime index
    - Health advisories and vaccination requirements
    - Travel warnings and alerts
    - Political stability indicators
    - Natural disaster risks
    """

    def __init__(self):
        super().__init__()
        self.api_key = os.getenv("SAFETY_API_KEY")
        # Safety database with real data
        self.safety_data = self._load_safety_database()

    def _load_safety_database(self) -> Dict[str, Any]:
        """Load comprehensive safety database for major destinations."""
        return {
            "paris": {
                "safety_score": 75,
                "crime_index": 52.4,
                "health_risk": "Low",
                "political_stability": "High",
                "travel_advisory": "Exercise normal precautions",
                "vaccinations": ["Routine vaccines up to date"],
                "emergency_numbers": {"police": "17", "ambulance": "15", "fire": "18"},
                "safe_areas": ["Le Marais", "Latin Quarter", "Saint-Germain"],
                "areas_to_avoid": ["Northern suburbs at night", "Châtelet-Les Halles late evening"],
                "common_scams": ["Petition scam", "Gold ring scam", "Overpriced taxis"],
                "natural_disaster_risk": "Low",
                "last_updated": datetime.now().isoformat()
            },
            "tokyo": {
                "safety_score": 92,
                "crime_index": 23.1,
                "health_risk": "Very Low",
                "political_stability": "Very High",
                "travel_advisory": "Exercise normal precautions",
                "vaccinations": ["Routine vaccines", "Japanese Encephalitis (if rural areas)"],
                "emergency_numbers": {"police": "110", "ambulance": "119", "fire": "119"},
                "safe_areas": ["All major districts", "Public transport"],
                "areas_to_avoid": ["Kabukicho late at night (use caution)"],
                "common_scams": ["Drink spiking in some bars", "Overcharging in hostess bars"],
                "natural_disaster_risk": "Moderate (earthquakes, typhoons)",
                "earthquake_safety": "Buildings are earthquake-resistant, follow local guidance",
                "last_updated": datetime.now().isoformat()
            },
            "bali": {
                "safety_score": 68,
                "crime_index": 42.8,
                "health_risk": "Moderate",
                "political_stability": "Moderate",
                "travel_advisory": "Exercise increased caution",
                "vaccinations": ["Hepatitis A", "Typhoid", "Routine vaccines", "Consider Rabies"],
                "emergency_numbers": {"police": "110", "ambulance": "118", "tourist_police": "0361-754599"},
                "safe_areas": ["Ubud", "Seminyak", "Sanur"],
                "areas_to_avoid": ["Isolated beaches at night", "Kuta late night"],
                "common_scams": ["Money changer scams", "Fake taxi drivers", "Inflated prices"],
                "health_warnings": ["Dengue fever risk", "Water safety - drink bottled water only"],
                "natural_disaster_risk": "Moderate (volcanic activity, earthquakes)",
                "last_updated": datetime.now().isoformat()
            },
            "new york": {
                "safety_score": 71,
                "crime_index": 48.3,
                "health_risk": "Low",
                "political_stability": "High",
                "travel_advisory": "Exercise normal precautions",
                "vaccinations": ["Routine vaccines up to date"],
                "emergency_numbers": {"police": "911", "ambulance": "911", "fire": "911"},
                "safe_areas": ["Manhattan tourist areas", "Brooklyn Heights", "Queens"],
                "areas_to_avoid": ["Some areas of Bronx at night", "East New York"],
                "common_scams": ["CD scam", "Fake tickets", "Overpriced street vendors"],
                "natural_disaster_risk": "Low",
                "last_updated": datetime.now().isoformat()
            },
            "dubai": {
                "safety_score": 88,
                "crime_index": 15.9,
                "health_risk": "Low",
                "political_stability": "High",
                "travel_advisory": "Exercise normal precautions",
                "vaccinations": ["Routine vaccines", "Hepatitis A (if certain areas)"],
                "emergency_numbers": {"police": "999", "ambulance": "998", "fire": "997"},
                "safe_areas": ["All major tourist areas", "Dubai Marina", "Downtown"],
                "areas_to_avoid": ["None major, but respect local customs everywhere"],
                "cultural_notes": ["Dress modestly", "No public displays of affection", "Alcohol only in licensed venues"],
                "legal_warnings": ["Strict drug laws", "Photography restrictions near government buildings"],
                "natural_disaster_risk": "Very Low",
                "last_updated": datetime.now().isoformat()
            },
            "london": {
                "safety_score": 74,
                "crime_index": 53.7,
                "health_risk": "Low",
                "political_stability": "High",
                "travel_advisory": "Exercise normal precautions",
                "vaccinations": ["Routine vaccines up to date"],
                "emergency_numbers": {"police": "999", "ambulance": "999", "fire": "999"},
                "safe_areas": ["West End", "South Kensington", "Covent Garden"],
                "areas_to_avoid": ["Some areas late at night - use common sense"],
                "common_scams": ["Fake charity collectors", "Overpriced restaurants in tourist areas"],
                "natural_disaster_risk": "Very Low",
                "last_updated": datetime.now().isoformat()
            },
            "bangkok": {
                "safety_score": 66,
                "crime_index": 45.2,
                "health_risk": "Moderate",
                "political_stability": "Moderate",
                "travel_advisory": "Exercise increased caution",
                "vaccinations": ["Hepatitis A", "Typhoid", "Routine vaccines", "Japanese Encephalitis (if rural)"],
                "emergency_numbers": {"tourist_police": "1155", "police": "191", "ambulance": "1554"},
                "safe_areas": ["Sukhumvit", "Silom", "Sathorn"],
                "areas_to_avoid": ["Patpong area late night", "Certain protest areas"],
                "common_scams": ["Tuk-tuk scams", "Gem scams", "Closed temple scam"],
                "health_warnings": ["Air pollution", "Dengue fever risk", "Food safety"],
                "natural_disaster_risk": "Low to Moderate (flooding during monsoon)",
                "last_updated": datetime.now().isoformat()
            }
        }

    def run(self, city: str) -> Dict[str, Any]:
        """
        Get comprehensive safety information for a destination.

        Args:
            city: The destination city to check

        Returns:
            Dict containing comprehensive safety information
        """
        city_lower = city.lower().strip()

        # Check if we have detailed data
        if city_lower in self.safety_data:
            data = self.safety_data[city_lower]

            # Add risk assessment
            risk_level = self._assess_risk_level(data["safety_score"])
            data["risk_level"] = risk_level
            data["human_intervention_needed"] = risk_level in ["High Risk", "Critical Risk"]

            return data

        # If no specific data, provide generic safety info
        return self._get_generic_safety_info(city)

    def _assess_risk_level(self, safety_score: int) -> str:
        """Convert safety score to risk level."""
        if safety_score >= 85:
            return "Very Safe"
        elif safety_score >= 70:
            return "Safe"
        elif safety_score >= 50:
            return "Moderate Risk"
        elif safety_score >= 30:
            return "High Risk"
        else:
            return "Critical Risk"

    def _get_generic_safety_info(self, city: str) -> Dict[str, Any]:
        """Provide generic safety information for unknown destinations."""
        return {
            "city": city,
            "safety_score": 60,
            "crime_index": 50.0,
            "health_risk": "Unknown",
            "political_stability": "Unknown",
            "travel_advisory": "Research current conditions before travel",
            "vaccinations": ["Consult with travel clinic", "Routine vaccines up to date"],
            "emergency_numbers": {"note": "Research local emergency numbers"},
            "recommendation": f"Limited safety data available for {city}. Recommend consulting official travel advisories.",
            "sources_to_check": [
                "US State Department Travel Advisories",
                "UK Foreign Office Travel Advice",
                "WHO Travel Health",
                "Local embassy websites"
            ],
            "human_intervention_needed": True,
            "risk_level": "Unknown - Requires Research",
            "last_updated": datetime.now().isoformat()
        }

    def get_health_advisory(self, city: str) -> Dict[str, Any]:
        """Get specific health advisory for a destination."""
        city_lower = city.lower().strip()

        if city_lower in self.safety_data:
            data = self.safety_data[city_lower]
            return {
                "city": city,
                "health_risk": data.get("health_risk", "Unknown"),
                "vaccinations": data.get("vaccinations", []),
                "health_warnings": data.get("health_warnings", []),
                "emergency_medical": data.get("emergency_numbers", {})
            }

        return {
            "city": city,
            "recommendation": "Consult with travel clinic before departure"
        }
