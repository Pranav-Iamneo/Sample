from agno.agent import Agent
from agno.models.google import Gemini
from utils.tools.flights_tool import FlightSearchTool
from utils.tools.places_tool import PlacesTool

cost_agent = Agent(
    model=Gemini(id="gemini-2.5-flash-lite"),
    tools=[FlightSearchTool(),PlacesTool()],
    instructions=(
        "You are the Cost Optimization Agent. Analyze travel costs, compare alternate "
        "options, and provide the cheapest optimized travel plan. Output only the cost analysis."
    ),
    markdown=True,
)

# Example:
# cost_agent.print_response("Flight + hotel budget for Paris for 5 days.", stream=True)
