import streamlit as st
from agents.profile_agent import profile_agent
from agents.itinerary_agent import itinerary_agent
from agents.cost_agent import cost_agent
from agents.risk_agent import risk_agent
from agents.recommendation_agent import recommendation_agent
from agents.trend_agent import trend_agent
from agents.orchestrator_agent import orchestrator_agent
from agents.human_intervention_agent import human_intervention_agent
from datetime import datetime, timedelta
import json

# Page configuration
st.set_page_config(
    page_title="Travel Intelligence System with Human Intervention",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'plan_history' not in st.session_state:
    st.session_state.plan_history = []
if 'current_plan' not in st.session_state:
    st.session_state.current_plan = None
if 'interventions' not in st.session_state:
    st.session_state.interventions = []
if 'approval_requests' not in st.session_state:
    st.session_state.approval_requests = []
if 'feedback_requests' not in st.session_state:
    st.session_state.feedback_requests = []
if 'user_preferences' not in st.session_state:
    st.session_state.user_preferences = {}
if 'plan_approved' not in st.session_state:
    st.session_state.plan_approved = False

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        background: linear-gradient(120deg, #2196F3, #4CAF50);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
    }
    .intervention-box {
        background-color: #fff3cd;
        border-left: 5px solid #ffc107;
        padding: 15px;
        margin: 10px 0;
        border-radius: 5px;
    }
    .approval-box {
        background-color: #d1ecf1;
        border-left: 5px solid #0c5460;
        padding: 15px;
        margin: 10px 0;
        border-radius: 5px;
    }
    .success-box {
        background-color: #d4edda;
        border-left: 5px solid #28a745;
        padding: 15px;
        margin: 10px 0;
        border-radius: 5px;
    }
    .warning-box {
        background-color: #f8d7da;
        border-left: 5px solid #dc3545;
        padding: 15px;
        margin: 10px 0;
        border-radius: 5px;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">✈️ Intelligent Travel Planner</div>', unsafe_allow_html=True)
st.markdown("### Powered by Agno Framework + Gemini AI with Human-in-the-Loop")

# Sidebar for user preferences and settings
with st.sidebar:
    st.header("🎯 Travel Preferences")

    st.subheader("Trip Details")
    destination = st.text_input("Destination", placeholder="e.g., Paris, Tokyo, Bali")
    days = st.number_input("Number of Days", min_value=1, max_value=30, value=7)

    col1, col2 = st.columns(2)
    with col1:
        departure_date = st.date_input(
            "Departure Date",
            value=datetime.now() + timedelta(days=30)
        )
    with col2:
        passengers = st.number_input("Passengers", min_value=1, max_value=10, value=1)

    st.subheader("Budget & Preferences")
    budget = st.slider("Budget per Person (USD)", 500, 10000, 3000, step=100)
    travel_class = st.selectbox("Flight Class", ["economy", "business", "first"])

    st.subheader("Travel Style")
    preferences = st.text_area(
        "Your Preferences",
        placeholder="E.g., love museums, food enthusiast, outdoor activities, luxury hotels...",
        height=100
    )

    interests = st.multiselect(
        "Interests",
        ["Culture & Museums", "Food & Dining", "Nature & Outdoors",
         "Shopping", "Nightlife", "Adventure", "Relaxation", "History"]
    )

    st.subheader("Special Requirements")
    dietary_restrictions = st.text_input("Dietary Restrictions")
    accessibility_needs = st.checkbox("Accessibility Requirements")

    # Human Intervention Settings
    st.divider()
    st.subheader("⚙️ Intervention Settings")
    intervention_level = st.radio(
        "Intervention Level",
        ["Minimal - Only critical decisions",
         "Moderate - Budget & safety",
         "Maximum - All major decisions"],
        index=1
    )

    auto_approve_budget = st.checkbox("Auto-approve if within budget", value=True)

# Main content area
tab1, tab2, tab3, tab4 = st.tabs(["🗺️ Plan Trip", "✅ Approvals", "📊 Summary", "📜 History"])

with tab1:
    st.header("Plan Your Trip")

    if st.button("🚀 Generate Smart Travel Plan", type="primary", use_container_width=True):
        if not destination:
            st.error("Please enter a destination!")
        else:
            # Reset intervention states
            st.session_state.interventions = []
            st.session_state.approval_requests = []
            st.session_state.plan_approved = False

            # Progress tracking
            progress_bar = st.progress(0)
            status_text = st.empty()

            # Step 1: Build Profile
            status_text.text("🔍 Building traveler profile...")
            progress_bar.progress(10)

            profile_input = f"""
            Preferences: {preferences}
            Interests: {', '.join(interests)}
            Budget: ${budget} per person
            Dietary: {dietary_restrictions if dietary_restrictions else 'None'}
            Accessibility: {'Required' if accessibility_needs else 'Not required'}
            """

            with st.spinner("Analyzing your preferences..."):
                profile = profile_agent.run_sync(profile_input)
                st.session_state.user_preferences = {
                    "profile": profile.output,
                    "budget": budget,
                    "travel_class": travel_class
                }

            progress_bar.progress(20)

            # Step 2: Itinerary
            status_text.text("📅 Optimizing itinerary...")

            with st.spinner("Creating day-by-day itinerary..."):
                itinerary_input = f"{destination} for {days} days"
                itinerary = itinerary_agent.run_sync(itinerary_input)

            progress_bar.progress(40)

            # Step 3: Cost Analysis
            status_text.text("💰 Analyzing costs...")

            with st.spinner("Calculating trip costs..."):
                cost = cost_agent.run_sync(f"{destination} for {passengers} passengers, {days} days, {travel_class} class")

            progress_bar.progress(60)

            # HUMAN INTERVENTION POINT 1: Budget Check
            if "total cost" in cost.output.lower() or "budget" in cost.output.lower():
                st.markdown('<div class="intervention-box">', unsafe_allow_html=True)
                st.warning("⚠️ HUMAN INTERVENTION: Budget Review Required")
                st.write("**Estimated Cost Analysis:**")
                st.write(cost.output[:500])

                col1, col2, col3 = st.columns(3)
                with col1:
                    if st.button("✅ Approve Budget"):
                        st.success("Budget approved! Continuing...")
                        st.session_state.approval_requests.append({
                            "type": "budget",
                            "status": "approved",
                            "timestamp": datetime.now()
                        })
                with col2:
                    if st.button("🔄 Adjust Budget"):
                        st.info("Please adjust budget in sidebar and regenerate plan")
                with col3:
                    if st.button("❌ Cancel Plan"):
                        st.error("Plan cancelled")
                        st.stop()
                st.markdown('</div>', unsafe_allow_html=True)

            # Step 4: Risk Assessment
            status_text.text("⚠️ Assessing risks...")

            with st.spinner("Evaluating safety and risks..."):
                risk = risk_agent.run_sync(f"{destination} in {departure_date.strftime('%B %Y')}")

            progress_bar.progress(75)

            # HUMAN INTERVENTION POINT 2: Risk Review
            if any(keyword in risk.output.lower() for keyword in
                   ["high risk", "warning", "caution", "moderate risk"]):
                st.markdown('<div class="warning-box">', unsafe_allow_html=True)
                st.error("🚨 HUMAN INTERVENTION: Safety Review Required")
                st.write("**Risk Assessment:**")
                st.write(risk.output[:500])

                col1, col2 = st.columns(2)
                with col1:
                    if st.button("✅ Acknowledge Risks & Proceed"):
                        st.success("Risks acknowledged! Continuing...")
                        st.session_state.approval_requests.append({
                            "type": "safety",
                            "status": "acknowledged",
                            "timestamp": datetime.now()
                        })
                with col2:
                    if st.button("❌ Choose Different Destination"):
                        st.error("Please select a different destination")
                        st.stop()
                st.markdown('</div>', unsafe_allow_html=True)

            # Step 5: Recommendations
            status_text.text("💡 Getting recommendations...")

            with st.spinner("Finding best options for you..."):
                recs = recommendation_agent.run_sync(profile.output)

            progress_bar.progress(90)

            # Step 6: Trends
            status_text.text("📈 Checking travel trends...")

            with st.spinner("Analyzing current trends..."):
                trends = trend_agent.run_sync(destination)

            progress_bar.progress(95)

            # Step 7: Final Orchestration
            status_text.text("🎯 Finalizing your personalized plan...")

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

            Please create a comprehensive, well-structured travel plan that includes:
            1. Executive Summary
            2. Day-by-day Itinerary
            3. Budget Breakdown
            4. Safety Considerations
            5. Recommendations
            6. Booking Next Steps
            """

            with st.spinner("Orchestrating final plan..."):
                final = orchestrator_agent.run_sync(final_input)
                st.session_state.current_plan = {
                    "destination": destination,
                    "days": days,
                    "passengers": passengers,
                    "budget": budget,
                    "departure_date": departure_date.strftime("%Y-%m-%d"),
                    "plan": final.output,
                    "created_at": datetime.now().isoformat()
                }

            progress_bar.progress(100)
            status_text.text("✅ Plan generation complete!")

            # Display final plan
            st.success("🎉 Your personalized travel plan is ready!")

            st.markdown('<div class="success-box">', unsafe_allow_html=True)
            st.markdown("### 📋 Final Travel Plan")
            st.markdown(final.output)
            st.markdown('</div>', unsafe_allow_html=True)

            # FINAL HUMAN INTERVENTION: Plan Approval
            st.divider()
            st.markdown('<div class="approval-box">', unsafe_allow_html=True)
            st.subheader("🎯 Final Plan Approval")
            st.write("Please review the complete plan above and provide your approval:")

            col1, col2, col3, col4 = st.columns(4)

            with col1:
                if st.button("✅ Approve Plan", use_container_width=True):
                    st.session_state.plan_approved = True
                    st.session_state.plan_history.append(st.session_state.current_plan)
                    st.success("✅ Plan approved! Proceed to booking.")

            with col2:
                if st.button("🔄 Request Modifications", use_container_width=True):
                    st.info("Please specify modifications in the text area below and regenerate.")

            with col3:
                if st.button("💾 Save for Later", use_container_width=True):
                    st.session_state.plan_history.append(st.session_state.current_plan)
                    st.success("💾 Plan saved!")

            with col4:
                if st.button("🗑️ Discard Plan", use_container_width=True):
                    st.session_state.current_plan = None
                    st.warning("Plan discarded")

            st.markdown('</div>', unsafe_allow_html=True)

            # Modification requests
            modification_request = st.text_area(
                "Modification Requests (optional)",
                placeholder="E.g., Add more restaurant options, reduce daily budget, add specific attractions...",
                height=100
            )

            if modification_request:
                st.info("💡 Tip: Make your modifications and click 'Generate Smart Travel Plan' again")

with tab2:
    st.header("✅ Approval & Intervention Dashboard")

    if len(st.session_state.approval_requests) == 0:
        st.info("No pending approvals. Generate a travel plan to see approval requests here.")
    else:
        st.success(f"Total Approvals Processed: {len(st.session_state.approval_requests)}")

        for idx, approval in enumerate(st.session_state.approval_requests):
            with st.expander(f"Approval {idx + 1}: {approval['type'].title()} - {approval['status'].title()}"):
                st.write(f"**Type:** {approval['type']}")
                st.write(f"**Status:** {approval['status']}")
                st.write(f"**Timestamp:** {approval['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}")

    # Show intervention statistics
    if len(st.session_state.approval_requests) > 0:
        st.divider()
        st.subheader("📊 Intervention Statistics")

        col1, col2, col3 = st.columns(3)
        with col1:
            approved_count = len([a for a in st.session_state.approval_requests if a['status'] == 'approved'])
            st.metric("Approved", approved_count)
        with col2:
            acknowledged_count = len([a for a in st.session_state.approval_requests if a['status'] == 'acknowledged'])
            st.metric("Acknowledged", acknowledged_count)
        with col3:
            st.metric("Total Interventions", len(st.session_state.approval_requests))

with tab3:
    st.header("📊 Plan Summary")

    if st.session_state.current_plan:
        plan = st.session_state.current_plan

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Destination", plan['destination'])
        with col2:
            st.metric("Duration", f"{plan['days']} days")
        with col3:
            st.metric("Passengers", plan['passengers'])
        with col4:
            st.metric("Budget", f"${plan['budget']}")

        st.divider()

        st.write("**Departure Date:**", plan['departure_date'])
        st.write("**Plan Created:**", datetime.fromisoformat(plan['created_at']).strftime('%Y-%m-%d %H:%M:%S'))
        st.write("**Approval Status:**", "✅ Approved" if st.session_state.plan_approved else "⏳ Pending Approval")

        # Export options
        st.divider()
        st.subheader("📤 Export Plan")

        col1, col2, col3 = st.columns(3)

        with col1:
            # Export as JSON
            plan_json = json.dumps(plan, indent=2)
            st.download_button(
                label="📥 Download JSON",
                data=plan_json,
                file_name=f"travel_plan_{plan['destination']}_{plan['departure_date']}.json",
                mime="application/json"
            )

        with col2:
            # Export as text
            plan_text = f"""
Travel Plan Summary
==================
Destination: {plan['destination']}
Duration: {plan['days']} days
Passengers: {plan['passengers']}
Budget: ${plan['budget']} per person
Departure: {plan['departure_date']}

{plan['plan']}
            """
            st.download_button(
                label="📥 Download TXT",
                data=plan_text,
                file_name=f"travel_plan_{plan['destination']}_{plan['departure_date']}.txt",
                mime="text/plain"
            )

        with col3:
            if st.button("📧 Email Plan"):
                st.info("Email functionality would be implemented here")

    else:
        st.info("No current plan. Generate a travel plan to see summary here.")

with tab4:
    st.header("📜 Plan History")

    if len(st.session_state.plan_history) == 0:
        st.info("No saved plans yet. Save plans from the main tab to see them here.")
    else:
        st.success(f"You have {len(st.session_state.plan_history)} saved plan(s)")

        for idx, plan in enumerate(reversed(st.session_state.plan_history)):
            with st.expander(
                f"Plan {len(st.session_state.plan_history) - idx}: {plan['destination']} - {plan['departure_date']}"
            ):
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.write(f"**Duration:** {plan['days']} days")
                with col2:
                    st.write(f"**Passengers:** {plan['passengers']}")
                with col3:
                    st.write(f"**Budget:** ${plan['budget']}")

                st.divider()
                st.markdown(plan['plan'])

                col1, col2 = st.columns(2)
                with col1:
                    if st.button(f"🔄 Reuse Plan {len(st.session_state.plan_history) - idx}"):
                        st.session_state.current_plan = plan
                        st.success("Plan loaded! Go to Summary tab.")

                with col2:
                    plan_json = json.dumps(plan, indent=2)
                    st.download_button(
                        label=f"📥 Download",
                        data=plan_json,
                        file_name=f"plan_{idx}.json",
                        mime="application/json"
                    )

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: #666; padding: 20px;'>
    <p><strong>Intelligent Travel Planning System</strong></p>
    <p>Powered by Agno Framework + Google Gemini AI | Built with Human-in-the-Loop Intelligence</p>
    <p>© 2025 | Version 2.0 with Enhanced Human Intervention</p>
</div>
""", unsafe_allow_html=True)
