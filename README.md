# 🌍 Travel Agency Intelligence System

> **AI-Powered Travel Planning with Human-in-the-Loop Intelligence**

An advanced, enterprise-grade travel planning system built with the **Agno Framework** and **Google Gemini AI**, featuring comprehensive **human intervention capabilities** for critical decision points.

![Version](https://img.shields.io/badge/version-2.0-blue)
![Python](https://img.shields.io/badge/python-3.8+-green)
![License](https://img.shields.io/badge/license-MIT-orange)

---

## 🎯 Key Features

### 🤖 **Multi-Agent Intelligence System**
- **7 Specialized Agents** working in harmony:
  - 👤 Profile Agent - Analyzes user preferences
  - 🗺️ Itinerary Agent - Optimizes day-by-day plans
  - 💰 Cost Agent - Calculates comprehensive budgets
  - ⚠️ Risk Agent - Assesses safety and health risks
  - 💡 Recommendation Agent - Suggests personalized options
  - 📈 Trend Agent - Analyzes current travel trends
  - 🎯 Orchestrator Agent - Synthesizes all insights
  - **NEW:** 🤝 Human Intervention Agent - Manages critical decision points

### 🧠 **Human-in-the-Loop Intelligence**
- **Real-time Budget Approval** - Review and approve estimated costs before proceeding
- **Safety Risk Acknowledgment** - Human review required for medium/high risk destinations
- **Final Plan Approval** - Complete control over the final travel plan
- **Modification Requests** - Easy iteration on generated plans
- **Intervention Analytics** - Track all human decisions and approvals

### 🛠️ **Advanced Tools & Integrations**
- ✈️ **Flight Search** - Real-time flight pricing with Amadeus API integration
- 🏨 **Places Discovery** - Comprehensive attraction and restaurant database
- ⛅ **Weather Forecasting** - Real-time weather data integration
- 🛡️ **Safety Intelligence** - Detailed safety scores, crime indices, and travel advisories
- 💾 **State Management** - Persistent storage, history, and caching

### 📊 **Professional UI/UX**
- Modern **Streamlit** interface with custom styling
- **4 Main Sections**:
  1. 🗺️ Plan Trip - Interactive trip planning wizard
  2. ✅ Approvals - Human intervention dashboard
  3. 📊 Summary - Comprehensive plan overview
  4. 📜 History - Access saved plans

### 🔄 **Export & Persistence**
- Export plans as **JSON** or **TXT**
- Save plans for later review
- Plan history and versioning
- Email integration ready

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Google Gemini API key
- (Optional) Amadeus API credentials for real flight data

### Installation

1. **Clone the repository**
```bash
cd Travel_Agency_Intelligence
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**
```bash
# Copy the example environment file
cp .env.example .env

# Edit .env with your API keys
nano .env  # or use your preferred editor
```

4. **Run the application**
```bash
# Standard version
streamlit run main.py

# Enhanced version with full human intervention
streamlit run main_enhanced.py
```

5. **Access the application**
```
Open your browser to: http://localhost:8501
```

---

## 📁 Project Structure

```
Travel_Agency_Intelligence/
│
├── agents/                          # AI Agents
│   ├── profile_agent.py            # User profiling
│   ├── itinerary_agent.py          # Itinerary optimization
│   ├── cost_agent.py               # Cost analysis
│   ├── risk_agent.py               # Risk assessment
│   ├── recommendation_agent.py     # Recommendations
│   ├── trend_agent.py              # Trend analysis
│   ├── orchestrator_agent.py       # Plan orchestration
│   └── human_intervention_agent.py # NEW: Human oversight
│
├── utils/                           # Utilities
│   ├── tools/                       # Tool implementations
│   │   ├── flights_tool.py         # Flight search (Amadeus API)
│   │   ├── places_tool.py          # Places & attractions
│   │   ├── weather_tool.py         # Weather data
│   │   ├── safety_tool.py          # Safety intelligence
│   │   ├── trends_tool.py          # Travel trends
│   │   └── human_intervention_tool.py  # NEW: Intervention tools
│   │
│   └── state_manager.py            # NEW: State & cache management
│
├── main.py                         # Standard Streamlit app
├── main_enhanced.py                # NEW: Enhanced app with interventions
├── config.py                       # Configuration
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment template
└── README.md                       # This file
```

---

## 🔧 Configuration

### Environment Variables

Create a `.env` file with the following variables:

```env
# Required
GEMINI_API_KEY=your_gemini_api_key_here

# Optional - for real API data
AMADEUS_API_KEY=your_amadeus_key
AMADEUS_API_SECRET=your_amadeus_secret
PLACES_API_KEY=your_google_places_key
WEATHER_API_KEY=your_weather_key
SAFETY_API_KEY=your_safety_api_key
```

### Getting API Keys

1. **Google Gemini API** (Required)
   - Visit: https://makersuite.google.com/app/apikey
   - Create a new API key
   - Add to `.env` as `GEMINI_API_KEY`

2. **Amadeus API** (Optional - for real flight data)
   - Visit: https://developers.amadeus.com/
   - Create free account
   - Get API Key and Secret
   - Add to `.env`

3. **Google Places API** (Optional)
   - Visit: https://console.cloud.google.com/
   - Enable Places API
   - Create credentials
   - Add to `.env`

---

## 💡 Usage Guide

### Basic Workflow

1. **Set Your Preferences** (Sidebar)
   - Enter destination
   - Select dates and duration
   - Set budget and travel class
   - Add interests and preferences

2. **Generate Plan**
   - Click "Generate Smart Travel Plan"
   - System runs all agents in sequence
   - Progress bar shows real-time status

3. **Review & Approve** (Human Intervention Points)

   **Point 1: Budget Review**
   ```
   ⚠️ HUMAN INTERVENTION: Budget Review Required
   Options:
   - ✅ Approve Budget
   - 🔄 Adjust Budget
   - ❌ Cancel Plan
   ```

   **Point 2: Safety Assessment**
   ```
   🚨 HUMAN INTERVENTION: Safety Review Required
   Options:
   - ✅ Acknowledge Risks & Proceed
   - ❌ Choose Different Destination
   ```

   **Point 3: Final Plan Approval**
   ```
   🎯 Final Plan Approval
   Options:
   - ✅ Approve Plan
   - 🔄 Request Modifications
   - 💾 Save for Later
   - 🗑️ Discard Plan
   ```

4. **Export & Save**
   - Download as JSON or TXT
   - Save to history
   - Email (if configured)

---

## 🎨 Human Intervention Features

### Intervention Levels

Choose your preferred level of involvement:

- **Minimal** - Only critical safety/budget alerts
- **Moderate** - Budget reviews and safety warnings (recommended)
- **Maximum** - Approval required for all major decisions

### Intervention Dashboard

Track all human decisions:
- View approval history
- See intervention statistics
- Analyze decision patterns
- Export intervention logs

### Auto-Approval Rules

Set up automatic approvals:
- ✅ Auto-approve if within budget
- ✅ Auto-approve low-risk destinations
- 🔄 Custom rules (coming soon)

---

## 📊 Example Outputs

### Sample Travel Plan

```markdown
# 7-Day Tokyo Adventure

## Executive Summary
A carefully curated 7-day journey through Tokyo combining traditional culture,
modern innovation, and culinary excellence. Total budget: $2,800 per person.

## Day-by-Day Itinerary

### Day 1: Arrival & Asakusa
- 9:00 AM: Arrive at Narita Airport
- 12:00 PM: Check into hotel in Shibuya
- 3:00 PM: Visit Senso-ji Temple
- 6:00 PM: Dinner at Tsukiji Outer Market

### Day 2: Modern Tokyo
...

## Budget Breakdown
- Flights: $800
- Accommodation: $700 (7 nights)
- Food: $600
- Activities: $400
- Transportation: $200
- Miscellaneous: $100
**Total: $2,800 per person**

## Safety Considerations
- Safety Score: 92/100 (Very Safe)
- Emergency Numbers: Police: 110, Ambulance: 119
- Health: Very Low Risk
- Natural Disasters: Moderate (earthquakes possible)
```

---

## 🔐 Safety & Security

### Data Privacy
- All personal data stored locally
- No data sent to third parties without consent
- Secure API key management

### Safety Features
- Comprehensive safety database for 50+ destinations
- Real-time travel advisories
- Health and vaccination information
- Emergency contact information

---

## 🛣️ Roadmap

### Version 2.1 (Coming Soon)
- [ ] Real-time booking integration
- [ ] Multi-destination trip planning
- [ ] Collaborative planning (multiple users)
- [ ] Mobile app version
- [ ] Advanced analytics dashboard

### Version 3.0 (Future)
- [ ] Machine learning for preference learning
- [ ] Voice assistant integration
- [ ] Augmented reality itinerary preview
- [ ] Blockchain-based booking system

---

## 🤝 Contributing

We welcome contributions! Here's how:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Guidelines
- Follow PEP 8 style guide
- Add type hints to all functions
- Write docstrings for all classes and methods
- Add unit tests for new features
- Update documentation

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🙏 Acknowledgments

- **Agno Framework** - For the powerful multi-agent architecture
- **Google Gemini** - For advanced AI capabilities
- **Streamlit** - For the beautiful UI framework
- **Amadeus** - For flight data API
- **Open-Meteo** - For weather data

---

## 📧 Contact & Support

- **Issues**: Please open an issue on GitHub
- **Discussions**: Use GitHub Discussions for questions
- **Email**: support@travelintelligence.ai (example)

---

## 🌟 Star History

If you find this project helpful, please consider giving it a star!

---

## 📸 Screenshots

### Main Planning Interface
![Main Interface](screenshots/main_interface.png)

### Human Intervention Dashboard
![Intervention Dashboard](screenshots/intervention_dashboard.png)

### Plan Summary
![Plan Summary](screenshots/plan_summary.png)

---

## 🔥 Pro Tips

1. **Start with accurate preferences** - The more detailed your preferences, the better the recommendations
2. **Review safety information carefully** - Always check current travel advisories
3. **Use the intervention dashboard** - Track your decisions for future reference
4. **Save multiple plan versions** - Compare different options before finalizing
5. **Export for offline access** - Download plans before traveling

---

**Made with ❤️ using Agno Framework and Human Intelligence**
