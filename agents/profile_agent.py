from agno.agent import Agent
from agno.models.google import Gemini

profile_agent = Agent(
    model=Gemini(id="gemini-2.5-flash-lite"),
    instructions=(
        "You are the User Profile & Preference Agent. "
        "Your job is to analyze user inputs and create a detailed traveler profile. "
        "Output only the structured profile."
    ),
    markdown=True,
)

# Example:
# profile_agent.print_response("User likes beaches, low-budget trips, food exploration.", stream=True)
