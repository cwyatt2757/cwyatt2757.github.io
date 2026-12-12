
import unittest
from rescue_filters import get_rescue_query


class TestRescueFilters(unittest.TestCase):

    def test_water_filter(self):
        query = get_rescue_query("WATER")
        self.assertEqual(query["animal_type"], "Dog")
        self.assertEqual(
            query["sex_upon_outcome"], "Intact Female"
        )

    def test_mountain_filter(self):
        query = get_rescue_query("MOUNTAIN")
        self.assertIn(
            "German Shepherd",
            query["breed"]["$in"]
        )

    def test_disaster_filter(self):
        query = get_rescue_query("DISASTER")
        self.assertEqual(
            query["age_upon_outcome_in_weeks"]["$lte"],
            300
        )

    def test_reset_filter(self):
        self.assertEqual(get_rescue_query("RESET"), {})

    def test_invalid_filter(self):
        with self.assertRaises(ValueError):
            get_rescue_query("INVALID")

    
    def test_missing_category(self):
        with self.assertRaises(ValueError):
            get_rescue_query("UNKNOWN")

    def test_reset_returns_empty_query(self):
        query = get_rescue_query("RESET")
        self.assertEqual(query, {})



if __name__ == "__main__":
    unittest.main()
