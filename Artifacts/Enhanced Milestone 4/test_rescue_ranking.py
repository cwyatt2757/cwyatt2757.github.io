
import unittest

from rescue_ranking import score_animal, rank_animals


class TestRescueRanking(unittest.TestCase):

    def setUp(self):
        self.animals = [
            {
                "animal_id": "A1",
                "animal_type": "Dog",
                "breed": "Labrador Retriever Mix",
                "age_upon_outcome_in_weeks": 52
            },
            {
                "animal_id": "A2",
                "animal_type": "Cat",
                "breed": "Domestic Shorthair",
                "age_upon_outcome_in_weeks": 10
            },
            {
                "animal_id": "A3",
                "animal_type": "Dog",
                "breed": "",
                "age_upon_outcome_in_weeks": 200
            },
            {
                "animal_id": "A4",
                "animal_type": "Dog",
                "breed": "German Shepherd",
                "age_upon_outcome_in_weeks": 80
            }
        ]

    def test_highest_score(self):
        self.assertEqual(
            score_animal(self.animals[0], "WATER"),
            100
        )

    def test_missing_age(self):
        animal = {
            "animal_type": "Dog",
            "breed": "Labrador Retriever Mix"
        }
        self.assertEqual(score_animal(animal, "WATER"), 60)

    def test_invalid_category(self):
        with self.assertRaises(ValueError):
            rank_animals(self.animals, "INVALID")

    def test_invalid_top_k(self):
        with self.assertRaises(ValueError):
            rank_animals(self.animals, "WATER", 0)

    def test_top_two(self):
        results = rank_animals(self.animals, "WATER", 2)
        self.assertEqual(
            [animal["animal_id"] for animal in results],
            ["A1", "A4"]
        )

    def test_tie_preserves_order(self):
        results = rank_animals(self.animals, "WATER", 2)
        self.assertEqual(results[0]["animal_id"], "A1")
        self.assertEqual(results[1]["animal_id"], "A4")

    def test_empty_list(self):
        self.assertEqual(rank_animals([], "WATER"), [])

    def test_original_data_unchanged(self):
        rank_animals(self.animals, "WATER", 2)
        self.assertNotIn("rescue_score", self.animals[0])


if __name__ == "__main__":
    unittest.main()
