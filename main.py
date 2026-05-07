"""Main entry point for the travel agent."""

import logging
import sys
from agent.travel_agent import TravelAgent
from config import LOG_LEVEL

# Configure logging
logging.basicConfig(
    level=getattr(logging, LOG_LEVEL),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def main():
    """Main function to run the travel agent."""
    try:
        logger.info("Starting Travel Agent...")
        agent = TravelAgent()
        
        # Example usage
        print(f"Welcome to {agent.name} v{agent.version}!")
        print("\nExample: Plan a trip to Paris")
        
        trip_plan = agent.plan_trip(
            destination="Paris",
            start_date="2026-06-01",
            end_date="2026-06-08",
            budget=2000,
            interests=["culture", "food", "art"],
        )
        
        print(f"\nTrip Plan: {trip_plan}")
        
    except Exception as e:
        logger.error(f"Error in main: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
