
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

    def test_paginated_read(self):
        self.shelter.collection = MagicMock()

        cursor = self.shelter.collection.find.return_value
        cursor.sort.return_value = cursor
        cursor.skip.return_value = cursor
        cursor.limit.return_value = [{"animal_type": "Dog"}]

        result = self.shelter.read_paginated({}, page=1, page_size=10)

        cursor.skip.assert_called_once_with(10)
        cursor.limit.assert_called_once_with(10)

        self.assertEqual(result, [{"animal_type": "Dog"}])

    def test_count_records(self):
        self.shelter.collection = MagicMock()
        self.shelter.collection.count_documents.return_value = 25

        result = self.shelter.count_records({"animal_type": "Dog"})

        self.assertEqual(result, 25)

    def test_create_indexes(self):
        self.shelter.collection = MagicMock()
        self.shelter.collection.create_index.return_value = "rescue_filter_index"

        result = self.shelter.create_indexes()

        self.assertEqual(result, "rescue_filter_index")
        self.shelter.collection.create_index.assert_called_once()

    def test_aggregate_breeds(self):
        self.shelter.collection = MagicMock()
        self.shelter.collection.aggregate.return_value = [
            {"_id": "Labrador Retriever Mix", "count": 15}
        ]

        result = self.shelter.aggregate_breeds({"animal_type": "Dog"})

        self.assertEqual(
            result,
            [{"_id": "Labrador Retriever Mix", "count": 15}]
        )

        self.shelter.collection.aggregate.assert_called_once()

    def test_invalid_pagination_query(self):
        with self.assertRaises(ValueError):
            self.shelter.read_paginated("invalid")

    def test_invalid_aggregation_query(self):
        with self.assertRaises(ValueError):
            self.shelter.aggregate_breeds("invalid")


if __name__ == "__main__":
    unittest.main()
