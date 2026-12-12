# Example Python Code to Insert a Document

from pymongo import MongoClient
from pymongo.errors import PyMongoError
from bson.objectid import ObjectId


class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    def __init__(self, username=None, password=None):
        # Initializing the MongoClient. This helps to access the MongoDB
        # databases and collections. This is hard-wired to use the aac
        # database, the animals collection, and the aac user.
        #
        # You must edit the password below for your environment.
        #
        # Connection Variables
        #
        USER = username
        PASS = password
        HOST = 'localhost'
        PORT = 27017
        DB = 'aac'
        COL = 'animals'
        #
        # Initialize Connection
        #
        self.client = None
        self.database = None
        self.collection = None

        try:
            self.client = MongoClient("mongodb://localhost:27017/")
            self.database = self.client[DB]
            self.collection = self.database[COL]
            self.client.admin.command('ping')
        except PyMongoError:
            try:
                self.client = MongoClient('mongodb://%s:%d' % (HOST, PORT))
                self.database = self.client['%s' % (DB)]
                self.collection = self.database['%s' % (COL)]
                self.client.admin.command('ping')
            except PyMongoError as e:
                print(f"MongoDB connection error: {e}")
                self.client = None
                self.database = None
                self.collection = None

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
