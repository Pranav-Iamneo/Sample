import streamlit as st
from Agents.profile_agent import profile_agent
from Agents.itinerary_agent import itinerary_agent
from Agents.cost_agent import cost_agent
from Agents.risk_agent import risk_agent
from Agents.recommendation_agent import recommendation_agent
from Agents.trend_agent import trend_agent
from Agents.orchestrator_agent import orchestrator_agent

st.set_page_config(page_title="Travel Intelligence System", layout="wide")

st.title("✈️ Travel Intelligence System (Agno + Gemini)")

st.subheader("Tell us about your travel plan")

destination = st.text_input("Where do you want to go?")
days = st.number_input("How many days?", min_value=1, max_value=30)
preferences = st.text_area("Your travel preferences (food, museums, budget, etc.)")

if st.button("Generate Smart Travel Plan"):
    with st.spinner("Building Traveler Profile..."):
        profile = profile_agent.run_sync(preferences)
        st.success("Profile generated!")

    with st.spinner("Optimizing Itinerary..."):
        itinerary = itinerary_agent.run_sync(f"{destination} for {days} days")
    
    with st.spinner("Analyzing Cost..."):
        cost = cost_agent.run_sync(destination)

    with st.spinner("Assessing Risks..."):
        risk = risk_agent.run_sync(destination)

    with st.spinner("Getting Recommendations..."):
        recs = recommendation_agent.run_sync(profile.output)

    with st.spinner("Checking Travel Trends..."):
        trends = trend_agent.run_sync(destination)

    # Combine everything
    final_input = f"""
    PROFILE: {profile.output}
    ITINERARY: {itinerary.output}
    COST: {cost.output}
    RISK: {risk.output}
    RECOMMENDATIONS: {recs.output}
    TRENDS: {trends.output}
    """

    st.subheader("🧾 Final Travel Plan")
    final = orchestrator_agent.run_sync(final_input)
    st.markdown(final.output)
