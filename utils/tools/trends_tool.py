from agno.tools import tool

class TravelTrendsTool(tool):
    name = "trends_insight"
    description = "Analyze travel trends based on keyword popularity."

    def run(self, keyword):
        # Mock — integrate Google Trends API if needed
        return {
            "keyword": keyword,
            "trend_score": 92,
            "observation": "High interest, trending destination."
        }
    