
import unittest
from unittest.mock import MagicMock
from CRUD_Python_Module import AnimalShelter


class TestDatabase(unittest.TestCase):

    def setUp(self):
        # Create an instance without connecting to MongoDB.
        self.shelter = AnimalShelter.__new__(AnimalShelter)
        self.shelter.collection = None

    def test_invalid_query(self):
        with self.assertRaises(ValueError):
            self.shelter.read("invalid query")

    def test_missing_connection(self):
        with self.assertRaises(RuntimeError):
            self.shelter.read({})

    def test_successful_read(self):
        self.shelter.collection = MagicMock()
        self.shelter.collection.find.return_value = [
            {"animal_type": "Dog"}
        ]

        result = self.shelter.read({})

        self.assertEqual(
            result,
            [{"animal_type": "Dog"}]
        )


if __name__ == "__main__":
    unittest.main()
