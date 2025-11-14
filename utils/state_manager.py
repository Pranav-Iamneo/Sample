"""
State Management Utility for Travel Intelligence System
Handles session state, persistence, and data management
"""

import json
import os
from datetime import datetime
from typing import Dict, Any, List, Optional
import pickle


class StateManager:
    """
    Centralized state management for the travel planning system.
    Handles persistence, history, and session management.
    """

    def __init__(self, storage_path: str = "./data/"):
        """
        Initialize state manager.

        Args:
            storage_path: Directory path for storing persistent data
        """
        self.storage_path = storage_path
        self.ensure_storage_directory()

    def ensure_storage_directory(self):
        """Create storage directory if it doesn't exist."""
        if not os.path.exists(self.storage_path):
            os.makedirs(self.storage_path)

    def save_plan(self, plan_data: Dict[str, Any], plan_id: Optional[str] = None) -> str:
        """
        Save a travel plan to persistent storage.

        Args:
            plan_data: The plan data to save
            plan_id: Optional ID for the plan (generated if not provided)

        Returns:
            The plan ID
        """
        if plan_id is None:
            plan_id = f"plan_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

        plan_data['plan_id'] = plan_id
        plan_data['saved_at'] = datetime.now().isoformat()

        file_path = os.path.join(self.storage_path, f"{plan_id}.json")

        with open(file_path, 'w') as f:
            json.dump(plan_data, f, indent=2)

        return plan_id

    def load_plan(self, plan_id: str) -> Optional[Dict[str, Any]]:
        """
        Load a travel plan from persistent storage.

        Args:
            plan_id: The ID of the plan to load

        Returns:
            The plan data or None if not found
        """
        file_path = os.path.join(self.storage_path, f"{plan_id}.json")

        if not os.path.exists(file_path):
            return None

        with open(file_path, 'r') as f:
            return json.load(f)

    def list_plans(self) -> List[Dict[str, Any]]:
        """
        List all saved plans.

        Returns:
            List of plan summaries
        """
        plans = []

        if not os.path.exists(self.storage_path):
            return plans

        for filename in os.listdir(self.storage_path):
            if filename.endswith('.json'):
                file_path = os.path.join(self.storage_path, filename)
                try:
                    with open(file_path, 'r') as f:
                        plan = json.load(f)
                        # Extract summary information
                        plans.append({
                            'plan_id': plan.get('plan_id'),
                            'destination': plan.get('destination'),
                            'days': plan.get('days'),
                            'budget': plan.get('budget'),
                            'departure_date': plan.get('departure_date'),
                            'created_at': plan.get('created_at'),
                            'saved_at': plan.get('saved_at')
                        })
                except Exception as e:
                    print(f"Error loading plan {filename}: {e}")

        # Sort by creation date (newest first)
        plans.sort(key=lambda x: x.get('created_at', ''), reverse=True)

        return plans

    def delete_plan(self, plan_id: str) -> bool:
        """
        Delete a plan from storage.

        Args:
            plan_id: The ID of the plan to delete

        Returns:
            True if deleted successfully, False otherwise
        """
        file_path = os.path.join(self.storage_path, f"{plan_id}.json")

        if os.path.exists(file_path):
            os.remove(file_path)
            return True

        return False

    def save_user_preferences(self, preferences: Dict[str, Any], user_id: str = "default") -> None:
        """
        Save user preferences.

        Args:
            preferences: User preference data
            user_id: User identifier
        """
        file_path = os.path.join(self.storage_path, f"preferences_{user_id}.json")

        preferences['updated_at'] = datetime.now().isoformat()

        with open(file_path, 'w') as f:
            json.dump(preferences, f, indent=2)

    def load_user_preferences(self, user_id: str = "default") -> Optional[Dict[str, Any]]:
        """
        Load user preferences.

        Args:
            user_id: User identifier

        Returns:
            User preferences or None
        """
        file_path = os.path.join(self.storage_path, f"preferences_{user_id}.json")

        if not os.path.exists(file_path):
            return None

        with open(file_path, 'r') as f:
            return json.load(f)

    def save_intervention_log(self, intervention_data: Dict[str, Any]) -> None:
        """
        Log human intervention for analytics.

        Args:
            intervention_data: Intervention details
        """
        log_file = os.path.join(self.storage_path, "intervention_log.jsonl")

        intervention_data['timestamp'] = datetime.now().isoformat()

        with open(log_file, 'a') as f:
            f.write(json.dumps(intervention_data) + '\n')

    def get_intervention_stats(self) -> Dict[str, Any]:
        """
        Get statistics about human interventions.

        Returns:
            Dictionary with intervention statistics
        """
        log_file = os.path.join(self.storage_path, "intervention_log.jsonl")

        if not os.path.exists(log_file):
            return {
                "total_interventions": 0,
                "by_type": {},
                "by_status": {}
            }

        interventions = []
        with open(log_file, 'r') as f:
            for line in f:
                interventions.append(json.loads(line))

        # Calculate statistics
        total = len(interventions)
        by_type = {}
        by_status = {}

        for intervention in interventions:
            int_type = intervention.get('type', 'unknown')
            int_status = intervention.get('status', 'unknown')

            by_type[int_type] = by_type.get(int_type, 0) + 1
            by_status[int_status] = by_status.get(int_status, 0) + 1

        return {
            "total_interventions": total,
            "by_type": by_type,
            "by_status": by_status,
            "recent_interventions": interventions[-10:]  # Last 10
        }

    def export_plan_to_json(self, plan_data: Dict[str, Any]) -> str:
        """
        Export plan to JSON string.

        Args:
            plan_data: Plan to export

        Returns:
            JSON string
        """
        return json.dumps(plan_data, indent=2)

    def export_plan_to_text(self, plan_data: Dict[str, Any]) -> str:
        """
        Export plan to human-readable text format.

        Args:
            plan_data: Plan to export

        Returns:
            Formatted text string
        """
        text = f"""
╔══════════════════════════════════════════════════════════════╗
║          TRAVEL PLAN - {plan_data.get('destination', 'Unknown').upper()}
╚══════════════════════════════════════════════════════════════╝

TRIP DETAILS
────────────────────────────────────────────────────────────────
Destination:     {plan_data.get('destination', 'N/A')}
Duration:        {plan_data.get('days', 'N/A')} days
Passengers:      {plan_data.get('passengers', 'N/A')}
Budget:          ${plan_data.get('budget', 'N/A')} per person
Departure Date:  {plan_data.get('departure_date', 'N/A')}
Travel Class:    {plan_data.get('travel_class', 'economy').title()}

TRAVEL PLAN
────────────────────────────────────────────────────────────────
{plan_data.get('plan', 'No plan details available')}

────────────────────────────────────────────────────────────────
Generated:       {plan_data.get('created_at', 'N/A')}
Plan ID:         {plan_data.get('plan_id', 'N/A')}
────────────────────────────────────────────────────────────────
        """
        return text


class CacheManager:
    """Manages caching for API responses to reduce costs and latency."""

    def __init__(self, cache_path: str = "./cache/"):
        """Initialize cache manager."""
        self.cache_path = cache_path
        self.ensure_cache_directory()

    def ensure_cache_directory(self):
        """Create cache directory if it doesn't exist."""
        if not os.path.exists(self.cache_path):
            os.makedirs(self.cache_path)

    def get_cache_key(self, prefix: str, params: Dict[str, Any]) -> str:
        """Generate cache key from parameters."""
        param_str = json.dumps(params, sort_keys=True)
        return f"{prefix}_{hash(param_str)}"

    def get(self, key: str, max_age_hours: int = 24) -> Optional[Any]:
        """
        Get cached data if it exists and is fresh.

        Args:
            key: Cache key
            max_age_hours: Maximum age of cache in hours

        Returns:
            Cached data or None
        """
        file_path = os.path.join(self.cache_path, f"{key}.cache")

        if not os.path.exists(file_path):
            return None

        # Check if cache is expired
        file_age = datetime.now().timestamp() - os.path.getmtime(file_path)
        if file_age > (max_age_hours * 3600):
            return None

        try:
            with open(file_path, 'rb') as f:
                return pickle.load(f)
        except Exception as e:
            print(f"Error loading cache: {e}")
            return None

    def set(self, key: str, data: Any) -> None:
        """
        Store data in cache.

        Args:
            key: Cache key
            data: Data to cache
        """
        file_path = os.path.join(self.cache_path, f"{key}.cache")

        try:
            with open(file_path, 'wb') as f:
                pickle.dump(data, f)
        except Exception as e:
            print(f"Error saving cache: {e}")

    def clear(self) -> None:
        """Clear all cached data."""
        if os.path.exists(self.cache_path):
            for filename in os.listdir(self.cache_path):
                file_path = os.path.join(self.cache_path, filename)
                if filename.endswith('.cache'):
                    os.remove(file_path)
