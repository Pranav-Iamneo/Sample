from agno.agent import Agent
from agno.models.google import Gemini
from utils.tools.trends_tool import TravelTrendsTool
from utils.tools.flights_tool import FlightSearchTool



trend_agent = Agent(
    model=Gemini(id="gemini-2.5-flash-lite"),
    tools=[TravelTrendsTool(),FlightSearchTool()],
    instructions=(
        'You are the Travel Trend Analysis Agent. Analyze global travel trends, pricing trends, '
        'and emerging destinations. Output only the trend analysis.'
    ),
    markdown=True,
)

# Example:
# trend_agent.print_response("What are the top trending destinations for 2025?", stream=True)
