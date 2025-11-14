from agno.tools import tool
import requests
import os

class WeatherTool(tool):
    name = "weather_lookup"
    description = "Fetch real-time weather using Open-Meteo (free, no API key needed)."

    def run(self, latitude, longitude):
        url = (
            f"https://api.open-meteo.com/v1/forecast?"
            f"latitude={latitude}&longitude={longitude}&hourly=temperature_2m,precipitation,weathercode"
        )

        response = requests.get(url)
        return response.json()
