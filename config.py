from dotenv import load_dotenv
import os

load_dotenv()

FLIGHT_API_KEY = os.getenv("FLIGHT_API_KEY")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
PLACES_API_KEY = os.getenv("PLACES_API_KEY")
SAFETY_API_KEY = os.getenv("SAFETY_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
