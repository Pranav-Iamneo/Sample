"""
Example Usage Script - Travel Agency Intelligence System

This script demonstrates how to use the Travel Agency Intelligence system
programmatically without the Streamlit UI.
"""

from agents.profile_agent import profile_agent
from agents.itinerary_agent import itinerary_agent
from agents.cost_agent import cost_agent
from agents.risk_agent import risk_agent
from agents.recommendation_agent import recommendation_agent
from agents.trend_agent import trend_agent
from agents.orchestrator_agent import orchestrator_agent
from utils.state_manager import StateManager
from datetime import datetime, timedelta


def generate_travel_plan(
    destination: str,
    days: int,
    budget: int,
    preferences: str,
    departure_date: str = None,
    passengers: int = 1
):
    """
    Generate a complete travel plan using the multi-agent system.

    Args:
        destination: Travel destination (e.g., "Paris", "Tokyo")
        days: Number of days for the trip
        budget: Budget per person in USD
        preferences: User preferences and interests
        departure_date: Departure date (defaults to 30 days from now)
        passengers: Number of passengers

    Returns:
        Dictionary containing the complete travel plan
    """
    print("=" * 70)
    print("TRAVEL AGENCY INTELLIGENCE SYSTEM")
    print("=" * 70)
    print()

    # Set default departure date if not provided
    if departure_date is None:
        departure_date = (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")

    # Step 1: Build User Profile
    print("[1/7] Building traveler profile...")
    profile_input = f"""
    Destination: {destination}
    Duration: {days} days
    Budget: ${budget} per person
    Passengers: {passengers}
    Preferences: {preferences}
    """

    profile = profile_agent.run_sync(profile_input)
    print("✓ Profile created")
    print()

    # Step 2: Generate Itinerary
    print("[2/7] Generating optimized itinerary...")
    itinerary_input = f"{destination} for {days} days"
    itinerary = itinerary_agent.run_sync(itinerary_input)
    print("✓ Itinerary generated")
    print()

    # Step 3: Calculate Costs
    print("[3/7] Analyzing costs...")
    cost_input = f"{destination} for {passengers} passengers, {days} days"
    cost = cost_agent.run_sync(cost_input)
    print("✓ Cost analysis complete")
    print()

    # Step 4: Assess Risks
    print("[4/7] Assessing risks and safety...")
    risk_input = f"{destination} in {departure_date}"
    risk = risk_agent.run_sync(risk_input)
    print("✓ Risk assessment complete")
    print()

    # Step 5: Get Recommendations
    print("[5/7] Generating personalized recommendations...")
    recs = recommendation_agent.run_sync(profile.output)
    print("✓ Recommendations ready")
    print()

    # Step 6: Check Trends
    print("[6/7] Analyzing travel trends...")
    trends = trend_agent.run_sync(destination)
    print("✓ Trends analyzed")
    print()

    # Step 7: Orchestrate Final Plan
    print("[7/7] Finalizing comprehensive plan...")
    final_input = f"""
    DESTINATION: {destination}
    DURATION: {days} days
    PASSENGERS: {passengers}
    BUDGET: ${budget} per person
    DEPARTURE: {departure_date}

    PROFILE: {profile.output}
    ITINERARY: {itinerary.output}
    COST ANALYSIS: {cost.output}
    RISK ASSESSMENT: {risk.output}
    RECOMMENDATIONS: {recs.output}
    TRENDS: {trends.output}

    Create a comprehensive travel plan with all details.
    """

    final = orchestrator_agent.run_sync(final_input)
    print("✓ Plan complete!")
    print()

    # Prepare final output
    plan_data = {
        "destination": destination,
        "days": days,
        "passengers": passengers,
        "budget": budget,
        "departure_date": departure_date,
        "preferences": preferences,
        "plan": final.output,
        "created_at": datetime.now().isoformat(),
        "components": {
            "profile": profile.output,
            "itinerary": itinerary.output,
            "cost": cost.output,
            "risk": risk.output,
            "recommendations": recs.output,
            "trends": trends.output
        }
    }

    return plan_data


def save_plan_to_file(plan_data: dict, format: str = "text"):
    """
    Save plan to file.

    Args:
        plan_data: Plan data dictionary
        format: 'text' or 'json'
    """
    state_manager = StateManager()

    if format == "json":
        plan_id = state_manager.save_plan(plan_data)
        print(f"\n✓ Plan saved as JSON: data/{plan_id}.json")
    else:
        filename = f"travel_plan_{plan_data['destination']}_{plan_data['departure_date']}.txt"
        text_content = state_manager.export_plan_to_text(plan_data)
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(text_content)
        print(f"\n✓ Plan saved as TXT: {filename}")


def main():
    """Main example demonstrating system usage."""

    # Example 1: Paris Trip
    print("\n" + "="*70)
    print("EXAMPLE 1: 7-Day Paris Adventure")
    print("="*70 + "\n")

    paris_plan = generate_travel_plan(
        destination="Paris",
        days=7,
        budget=3000,
        preferences="Love art museums, French cuisine, romantic atmosphere, photography",
        passengers=2
    )

    print("\n" + "="*70)
    print("FINAL TRAVEL PLAN - PARIS")
    print("="*70)
    print(paris_plan["plan"])
    print()

    # Save the plan
    save_plan_to_file(paris_plan, format="text")
    save_plan_to_file(paris_plan, format="json")

    print("\n" + "="*70)
    print("Example completed successfully!")
    print("="*70)


def example_with_human_intervention():
    """
    Example demonstrating human intervention workflow.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Trip with Human Intervention Checkpoints")
    print("="*70 + "\n")

    # Import human intervention agent
    from agents.human_intervention_agent import human_intervention_agent

    # Generate plan
    plan = generate_travel_plan(
        destination="Tokyo",
        days=10,
        budget=4000,
        preferences="Technology enthusiast, anime fan, food lover, nightlife"
    )

    # Simulate budget check intervention
    print("\n" + "-"*70)
    print("HUMAN INTERVENTION CHECKPOINT: Budget Review")
    print("-"*70)
    print(f"Estimated Total Cost: ${plan['budget'] * 2}")
    print("\nOptions:")
    print("  1. ✅ Approve budget")
    print("  2. 🔄 Reduce budget")
    print("  3. ❌ Cancel planning")

    # In a real application, you would get user input here
    user_choice = "1"  # Simulated approval

    if user_choice == "1":
        print("\n✓ Budget approved by user")
        print("\n✓ Trip planning completed successfully!")
    elif user_choice == "2":
        print("\n○ User requested budget reduction - regenerating plan...")
    else:
        print("\n✗ Planning cancelled by user")


if __name__ == "__main__":
    # Run main example
    main()

    # Uncomment to run human intervention example
    # example_with_human_intervention()

    print("\n" + "="*70)
    print("For interactive UI, run: streamlit run main_enhanced.py")
    print("="*70 + "\n")
