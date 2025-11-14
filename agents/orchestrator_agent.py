from agno.agent import Agent
from agno.models.google import Gemini

orchestrator_agent = Agent(
    model=Gemini(id="gemini-2.5-flash-lite"),
    instructions=(
        "You are the Orchestrator Agent. You will receive outputs from 6 specialized agents "
        "and merge them into a final unified travel plan including: itinerary, risks, costs, "
        "recommendations, and trends. Output only the final combined travel intelligence report."
    ),
    markdown=True,
)

# Example:
# orchestrator_agent.print_response("Combine agent outputs into final report.", stream=True)
