from agno.agent import Agent
from agno.models.google import Gemini
from utils.tools.weather_tool import WeatherTool
from utils.tools.places_tool import PlacesTool


recommendation_agent = Agent(
    model=Gemini(id="gemini-2.5-flash-lite"),
    tools=[WeatherTool(),PlacesTool()],
    instructions=(
        "You are the Personalized Recommendation Agent. Provide tailored suggestions for "
        "restaurants, attractions, and experiences based on user profile. Output only recommendations."
    ),
    markdown=True,
)

# Example:
# recommendation_agent.print_response("User is vegetarian and loves museums in London.", stream=True)
