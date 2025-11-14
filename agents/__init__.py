"""
Travel Agency Intelligence - Agents Package
Multi-agent system for comprehensive travel planning
"""

from .profile_agent import profile_agent
from .itinerary_agent import itinerary_agent
from .cost_agent import cost_agent
from .risk_agent import risk_agent
from .recommendation_agent import recommendation_agent
from .trend_agent import trend_agent
from .orchestrator_agent import orchestrator_agent
from .human_intervention_agent import human_intervention_agent

__all__ = [
    'profile_agent',
    'itinerary_agent',
    'cost_agent',
    'risk_agent',
    'recommendation_agent',
    'trend_agent',
    'orchestrator_agent',
    'human_intervention_agent'
]

# Agent descriptions for reference
AGENT_DESCRIPTIONS = {
    'profile_agent': 'Analyzes user preferences and creates traveler profiles',
    'itinerary_agent': 'Generates optimized day-by-day itineraries',
    'cost_agent': 'Calculates comprehensive budget and cost breakdowns',
    'risk_agent': 'Assesses safety, health, and travel risks',
    'recommendation_agent': 'Provides personalized recommendations',
    'trend_agent': 'Analyzes current travel trends and insights',
    'orchestrator_agent': 'Synthesizes all agent outputs into final plan',
    'human_intervention_agent': 'Manages critical decision points and approvals'
}
