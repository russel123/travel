"""Tests for the travel agent."""

import unittest
from agent.travel_agent import TravelAgent
from agent.tools import TravelTools


class TestTravelAgent(unittest.TestCase):
    """Test cases for TravelAgent class."""

    def setUp(self):
        """Set up test fixtures."""
        self.agent = TravelAgent()

    def test_agent_initialization(self):
        """Test agent initialization."""
        self.assertEqual(self.agent.name, "Travel Agent")
        self.assertEqual(self.agent.version, "1.0.0")

    def test_plan_trip(self):
        """Test trip planning."""
        trip_plan = self.agent.plan_trip(
            destination="Paris",
            start_date="2026-06-01",
            end_date="2026-06-08",
            budget=2000,
            interests=["culture", "food"],
        )
        
        self.assertEqual(trip_plan["destination"], "Paris")
        self.assertEqual(trip_plan["budget"], 2000)
        self.assertIn("culture", trip_plan["interests"])

    def test_get_destination_info(self):
        """Test destination info retrieval."""
        info = self.agent.get_destination_info("Paris")
        self.assertEqual(info["name"], "Paris")


class TestTravelTools(unittest.TestCase):
    """Test cases for TravelTools class."""

    def test_calculate_trip_duration(self):
        """Test trip duration calculation."""
        duration = TravelTools.calculate_trip_duration(
            "2026-06-01", "2026-06-08"
        )
        self.assertEqual(duration, 7)

    def test_estimate_budget(self):
        """Test budget estimation."""
        budget = TravelTools.estimate_budget(
            destination="Paris",
            duration_days=7,
            travel_style="mid"
        )
        self.assertGreater(budget, 0)
        self.assertEqual(budget, 700)  # 100 * 7


if __name__ == "__main__":
    unittest.main()
