from agno.agent import Agent
from agno.models.google import Gemini
from utils.tools.places_tool import PlacesTool
from utils.tools.weather_tool import WeatherTool

itinerary_agent = Agent(
    model=Gemini(id="gemini-2.5-flash-lite"),
    tools=[PlacesTool(),WeatherTool()],
    instructions=(
        "You are the Itinerary Optimization Agent. "
        "Generate efficient, time-optimized travel plans considering travel time, "
        "attraction hours, and user constraints. Output only the optimized itinerary."
    ),
    markdown=True,
)

# Example:
# itinerary_agent.print_response("Plan a 3-day trip to Tokyo for a culture lover.", stream=True)
