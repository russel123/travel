"""Configuration settings for the travel agent."""

import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
API_TIMEOUT = 30
MAX_RETRIES = 3

# Travel Agent Settings
DEFAULT_CURRENCY = "USD"
DEFAULT_LANGUAGE = "en"

# API Keys (load from environment variables)
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
GEOCODING_API_KEY = os.getenv("GEOCODING_API_KEY")

# Database Settings
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///travel_agent.db")

# Logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
