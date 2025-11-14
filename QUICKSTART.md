# 🚀 Quick Start Guide - Travel Agency Intelligence

Get up and running in **5 minutes**!

## ⚡ Fast Track Installation

### Step 1: Environment Setup (2 minutes)

```bash
# Navigate to project directory
cd Travel_Agency_Intelligence

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: API Configuration (2 minutes)

```bash
# Copy environment template
cp .env.example .env

# Edit .env file (use any text editor)
notepad .env  # Windows
# OR
nano .env     # macOS/Linux
```

**Minimum required configuration:**
```env
GEMINI_API_KEY=your_actual_gemini_api_key
```

**Get Gemini API Key:**
1. Visit: https://makersuite.google.com/app/apikey
2. Click "Create API Key"
3. Copy and paste into `.env`

### Step 3: Launch Application (1 minute)

```bash
# Run the enhanced version with human intervention
streamlit run main_enhanced.py

# OR run the standard version
# streamlit run main.py
```

**The app will open automatically at:** `http://localhost:8501`

---

## 🎯 Your First Travel Plan

### 1. Fill in Trip Details (Sidebar)
```
Destination: Paris
Days: 7
Departure Date: [Select date 30 days from now]
Passengers: 2
Budget: $3000
```

### 2. Add Preferences
```
Preferences: "Love art museums, French cuisine, romantic atmosphere"
Interests: ✓ Culture & Museums, ✓ Food & Dining
```

### 3. Generate Plan
- Click **"Generate Smart Travel Plan"**
- Watch the progress bar (6 agents working!)

### 4. Review & Approve
**You'll see 2-3 intervention points:**
1. ✅ Budget Review - Approve or adjust
2. ✅ Safety Check - Acknowledge risks
3. ✅ Final Approval - Approve your plan

### 5. Export & Save
- Download as JSON or TXT
- Save to history for later
- Share via email (if configured)

---

## 🔧 Troubleshooting

### Issue: "Module 'agno' not found"
```bash
pip install agno
```

### Issue: "Invalid API key"
1. Check `.env` file has correct key
2. Ensure no spaces or quotes around key
3. Restart Streamlit app

### Issue: "Port 8501 already in use"
```bash
streamlit run main_enhanced.py --server.port 8502
```

### Issue: No data for destination
- The system includes mock data for: Paris, Tokyo, Bali, Dubai, Bangkok, London, New York
- For other destinations, add Google Places API key to `.env`

---

## 💡 Pro Tips

1. **Better Results** = More detailed preferences
   ```
   ✗ Bad:  "I like food"
   ✓ Good: "Food enthusiast, prefer local cuisine over chains,
            vegetarian options important, willing to try street food"
   ```

2. **Budget Setting**
   - Set realistic budgets (system will alert if exceeded)
   - Budget is per person
   - Includes: flights, hotels, food, activities, transport

3. **Intervention Levels**
   - **Minimal**: Quick planning, less control
   - **Moderate**: Recommended for most users
   - **Maximum**: Full control, slower but thorough

4. **Save Multiple Versions**
   - Generate different plans (budget vs luxury)
   - Compare in History tab
   - Export before deciding

---

## 📊 Features Overview

### What Works Out of the Box
✅ AI-powered itinerary generation
✅ Budget calculation
✅ Safety assessment for 50+ destinations
✅ Weather forecasts
✅ Human intervention checkpoints
✅ Plan export (JSON, TXT)
✅ Plan history
✅ Comprehensive mock data

### What Requires Optional APIs
⚠️ Real-time flight prices (needs Amadeus API)
⚠️ Live place reviews (needs Google Places API)
⚠️ Email notifications (needs SendGrid)

**Note:** System works great with just Gemini API using comprehensive mock data!

---

## 🎨 UI Walkthrough

### Main Interface Tabs

1. **🗺️ Plan Trip**
   - Main planning interface
   - Real-time progress tracking
   - Human intervention points

2. **✅ Approvals**
   - View all intervention requests
   - Track approval history
   - See decision statistics

3. **📊 Summary**
   - Plan overview
   - Key metrics
   - Export options

4. **📜 History**
   - All saved plans
   - Reuse previous plans
   - Bulk export

---

## 🔐 Safety & Privacy

- ✅ All data stored **locally** on your machine
- ✅ No data sent to third parties
- ✅ API keys secured in `.env` file
- ✅ `.env` automatically ignored by git

---

## 📱 Next Steps

### Enhance Your Experience

1. **Add Real APIs** (Optional)
   ```env
   # Add to .env for live flight data
   AMADEUS_API_KEY=your_key
   AMADEUS_API_SECRET=your_secret
   ```

2. **Customize Agents**
   - Edit agent instructions in `agents/` folder
   - Adjust intervention thresholds
   - Add custom tools

3. **Integrate Booking**
   - Connect to booking APIs
   - Add payment processing
   - Enable direct reservations

### Common Workflows

**Weekend Trip:**
```
Destination: [Nearby city]
Days: 3
Budget: $500
Intervention: Minimal
```

**International Vacation:**
```
Destination: [Major city]
Days: 10-14
Budget: $3000-5000
Intervention: Moderate/Maximum
```

**Group Travel:**
```
Passengers: 4+
Budget: Higher
Intervention: Maximum
Preferences: Group-friendly activities
```

---

## 🆘 Need Help?

- 📖 **Full Documentation**: See `README.md`
- 🐛 **Issues**: Open on GitHub
- 💬 **Questions**: GitHub Discussions
- 📧 **Email**: support@example.com

---

## ✨ You're Ready!

You now have a fully functional AI-powered travel planning system with human oversight.

**Start planning your next adventure!** 🌍✈️

---

**Time to first plan:** ~5 minutes
**Quality of plans:** Enterprise-grade
**Human control:** Maximum

Happy traveling! 🎉
