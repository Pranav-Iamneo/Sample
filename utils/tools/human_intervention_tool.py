from agno.tools import tool
import streamlit as st
from typing import Dict, Any, Optional
import json
from datetime import datetime

class HumanInterventionTool(tool):
    """
    Tool that pauses agent execution and requests human input/approval
    for critical decisions in the travel planning process.
    """
    name = "request_human_intervention"
    description = """
    Request human input or approval during the travel planning process.
    Use this when:
    - Budget constraints need confirmation
    - Itinerary requires user preference
    - Safety concerns need acknowledgment
    - Alternative options need human selection
    """

    def run(self,
            decision_point: str,
            context: Dict[str, Any],
            options: Optional[list] = None,
            severity: str = "medium") -> Dict[str, Any]:
        """
        Pause execution and request human intervention.

        Args:
            decision_point: Description of what needs human input
            context: Relevant information for the decision
            options: List of available options (if applicable)
            severity: low, medium, high, critical

        Returns:
            Dict with human decision and feedback
        """
        intervention_data = {
            "decision_point": decision_point,
            "context": context,
            "options": options or [],
            "severity": severity,
            "timestamp": datetime.now().isoformat(),
            "status": "pending"
        }

        # Store in session state for UI pickup
        if 'interventions' not in st.session_state:
            st.session_state.interventions = []

        st.session_state.interventions.append(intervention_data)
        st.session_state.awaiting_intervention = True

        return {
            "status": "intervention_requested",
            "message": f"Human input needed: {decision_point}",
            "intervention_id": len(st.session_state.interventions) - 1
        }


class HumanApprovalTool(tool):
    """Tool for requesting explicit human approval before proceeding."""

    name = "request_approval"
    description = "Request explicit human approval before proceeding with an action or plan."

    def run(self,
            action: str,
            details: Dict[str, Any],
            risks: Optional[list] = None) -> Dict[str, Any]:
        """
        Request approval for a specific action.

        Args:
            action: The action requiring approval
            details: Detailed information about the action
            risks: Potential risks or concerns

        Returns:
            Dict with approval status
        """
        approval_request = {
            "action": action,
            "details": details,
            "risks": risks or [],
            "timestamp": datetime.now().isoformat(),
            "status": "pending_approval"
        }

        if 'approval_requests' not in st.session_state:
            st.session_state.approval_requests = []

        st.session_state.approval_requests.append(approval_request)

        return {
            "status": "approval_requested",
            "message": f"Approval needed for: {action}",
            "request_id": len(st.session_state.approval_requests) - 1
        }


class HumanFeedbackTool(tool):
    """Tool for collecting human feedback during the planning process."""

    name = "collect_feedback"
    description = "Collect human feedback on generated plans or recommendations."

    def run(self,
            item_type: str,
            item_content: Dict[str, Any],
            feedback_questions: list) -> Dict[str, Any]:
        """
        Collect structured feedback from human.

        Args:
            item_type: Type of item (itinerary, recommendation, etc.)
            item_content: The content to get feedback on
            feedback_questions: List of questions to ask

        Returns:
            Dict with feedback collection status
        """
        feedback_request = {
            "item_type": item_type,
            "content": item_content,
            "questions": feedback_questions,
            "timestamp": datetime.now().isoformat(),
            "status": "awaiting_feedback"
        }

        if 'feedback_requests' not in st.session_state:
            st.session_state.feedback_requests = []

        st.session_state.feedback_requests.append(feedback_request)

        return {
            "status": "feedback_requested",
            "message": f"Feedback needed on {item_type}",
            "request_id": len(st.session_state.feedback_requests) - 1
        }
