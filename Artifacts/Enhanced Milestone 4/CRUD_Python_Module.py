# Example Python Code to Insert a Document

import os
from pymongo import MongoClient, ASCENDING
from pymongo.errors import PyMongoError



class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    def __init__(self, username=None, password=None):
        """Initialize a configurable MongoDB connection."""

        uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017/")
        database_name = os.getenv("MONGODB_DATABASE", "aac")
        collection_name = os.getenv("MONGODB_COLLECTION", "animals")

        self.client = None
        self.database = None
        self.collection = None

        try:
            self.client = MongoClient(
                uri,
                serverSelectionTimeoutMS=5000
            )

            self.client.admin.command("ping")
            self.database = self.client[database_name]
            self.collection = self.database[collection_name]

        except PyMongoError:
            if self.client is not None:
                self.client.close()

            self.client = None
            self.database = None
            self.collection = None

            print("Unable to connect to MongoDB.")


    # Create a method to return the next available record number for use in the create method

    # Create records
    def create(self, data):
        if self.collection is None:
            return False

        if data is not None:
            try:
                self.collection.insert_one(data)  # data should be dictionary
                return True
            except PyMongoError:
                return False
        else:
            raise Exception("Nothing to save, because data parameter is empty")


    # Read records from MongoDB.
    def read(self, query):
        """Retrieve matching animal records from MongoDB."""
        if not isinstance(query, dict):
            raise ValueError("MongoDB query must be a dictionary.")

        if self.collection is None:
            raise RuntimeError("Database connection is unavailable.")

        try:
            return list(self.collection.find(query))
        except PyMongoError as error:
            raise RuntimeError(
                "Unable to retrieve animal records from MongoDB."
            ) from error

    def read_paginated(self, query, page=0, page_size=10):
        """Retrieve a specific page of matching animal records."""

        if not isinstance(query, dict):
            raise ValueError("Query must be a dictionary.")

        if type(page) is not int or page < 0:
            raise ValueError("Page must be a non-negative integer.")

        if type(page_size) is not int or not 1 <= page_size <= 500:
            raise ValueError("Page size must be between 1 and 500.")

        if self.collection is None:
            raise RuntimeError("Database connection is unavailable.")

        try:
            cursor = (
                self.collection.find(query)
                .sort("_id", ASCENDING)
                .skip(page * page_size)
                .limit(page_size)
            )

            return list(cursor)

        except PyMongoError as error:
            raise RuntimeError(
                "Unable to retrieve paginated records."
            ) from error
        
    def count_records(self, query):
        """Count records matching the supplied query."""

        if not isinstance(query, dict):
            raise ValueError("Query must be a dictionary.")

        if self.collection is None:
            raise RuntimeError("Database connection is unavailable.")

        try:
            return self.collection.count_documents(query)

        except PyMongoError as error:
            raise RuntimeError(
                "Unable to count matching records."
            ) from error

    def create_indexes(self):
        """Create indexes supporting rescue category queries."""

        if self.collection is None:
            raise RuntimeError("Database connection is unavailable.")

        try:
            index_name = self.collection.create_index(
                [
                    ("animal_type", ASCENDING),
                    ("sex_upon_outcome", ASCENDING),
                    ("breed", ASCENDING),
                    ("age_upon_outcome_in_weeks", ASCENDING)
                ],
                name="rescue_filter_index"
            )

            return index_name

        except PyMongoError as error:
            raise RuntimeError(
                "Unable to create database indexes."
            ) from error

    def aggregate_breeds(self, query):
        """Summarize matching animal records by breed."""

        if not isinstance(query, dict):
            raise ValueError("Query must be a dictionary.")

        if self.collection is None:
            raise RuntimeError("Database connection is unavailable.")

        pipeline = [
            {"$match": query},
            {
                "$group": {
                    "_id": "$breed",
                    "count": {"$sum": 1}
                }
            },
            {"$sort": {"count": -1, "_id": 1}},
            {
                "$project": {
                    "_id": 0,
                    "breed": {
                        "$ifNull": ["$_id", "Unknown"]
                    },
                    "count": 1
                }
            }
        ]

        try:
            return list(self.collection.aggregate(pipeline))

        except PyMongoError as error:
            raise RuntimeError(
                "Unable to aggregate animal records."
            ) from error


    # Update matching records in MongoDB.
    def update(self, query, new_values):
        if self.collection is None:
            return 0

        if query is not None and new_values is not None:
            try:
                result = self.collection.update_many(query, new_values)
                return result.modified_count
            except PyMongoError:
                return 0
        else:
            raise ValueError("Update parameters cannot be empty")

    # Delete matching records from MongoDB.
    def delete(self, query):
        if self.collection is None:
            return 0

        if query is not None:
            try:
                result = self.collection.delete_many(query)
                return result.deleted_count
            except PyMongoError:
                return 0
        else:
            raise ValueError("Delete query cannot be empty")
