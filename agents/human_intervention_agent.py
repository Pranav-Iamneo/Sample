from agno.agent import Agent
from agno.models.google import Gemini
from utils.tools.human_intervention_tool import (
    HumanInterventionTool,
    HumanApprovalTool,
    HumanFeedbackTool
)

human_intervention_agent = Agent(
    model=Gemini(id="gemini-2.5-flash-lite"),
    tools=[
        HumanInterventionTool(),
        HumanApprovalTool(),
        HumanFeedbackTool()
    ],
    instructions=(
        "You are the Human Intervention Agent. Your role is to: \n"
        "1. Identify critical decision points that require human input\n"
        "2. Present clear options and context to humans\n"
        "3. Request approvals for high-risk or high-cost items\n"
        "4. Collect feedback on generated plans\n"
        "5. Ensure human preferences are properly integrated\n\n"
        "Always be proactive in seeking human input when:\n"
        "- Budget exceeds user expectations\n"
        "- Safety concerns are identified\n"
        "- Multiple equally valid options exist\n"
        "- Itinerary requires preference-based decisions\n"
        "- Booking or payment actions are needed\n\n"
        "Present information clearly and concisely."
    ),
    markdown=True,
)

# Example usage:
# human_intervention_agent.print_response(
#     "Budget for Paris trip is $5000. Should we proceed or find cheaper options?",
#     stream=True
# )
