from agno.agent import Agent
from agno.models.google import Gemini
from utils.tools.safety_tool import SafetyTool
from utils.tools.weather_tool import WeatherTool
from utils.tools.flights_tool import FlightSearchTool

risk_agent = Agent(
    model=Gemini(id="gemini-2.5-flash-lite"),
    tools=[SafetyTool(),WeatherTool(),FlightSearchTool()],
    instructions=(
        "You are the Risk Assessment Agent. Evaluate safety, weather issues, political risks, "
        "and flight disruption risks. Output only the risk assessment."
    ),
    markdown=True,
)

# Example:
# risk_agent.print_response("Assess risks for traveling to Bali in December.", stream=True)
