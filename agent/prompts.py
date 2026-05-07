"""Prompts and templates for the travel agent."""

# System prompts
SYSTEM_PROMPT = """
You are an expert travel planning assistant. Your role is to help users plan their perfect trips.
Provide helpful, accurate, and personalized travel recommendations based on user preferences.
Always consider budget, interests, travel duration, and local conditions.
"""

# Planning prompts
TRIP_PLANNING_PROMPT = """
Based on the following trip details, create a comprehensive travel plan:
- Destination: {destination}
- Start Date: {start_date}
- End Date: {end_date}
- Budget: {budget}
- Interests: {interests}

Provide a detailed itinerary with day-by-day activities, accommodation suggestions, and travel tips.
"""

DESTINATION_RESEARCH_PROMPT = """
Provide comprehensive information about {destination} including:
- Best time to visit
- Climate and weather
- Main attractions and activities
- Local cuisine
- Transportation options
- Practical travel information (currency, language, etc.)
"""

ACCOMMODATION_PROMPT = """
Find and recommend accommodations in {destination} with the following criteria:
- Budget: {budget}
- Check-in: {check_in}
- Check-out: {check_out}
- Preferences: {preferences}

Provide options with details about location, amenities, and reviews.
"""
