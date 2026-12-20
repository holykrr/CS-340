"""MongoDB CRUD interface for the Austin Animal Center database."""
from pymongo import MongoClient


class AnimalShelter:
    """Keep database operations separate from presentation logic."""

    def __init__(self, username, password, host='localhost', port=27017,
                 database='aac', collection='animals'):
        self.client = MongoClient(host, port, username=username,
                                  password=password, authSource=database,
                                  serverSelectionTimeoutMS=5000)
        self.collection = self.client[database][collection]

    def create(self, data):
        """Insert a nonempty document and report acknowledgement."""
        if not isinstance(data, dict) or not data:
            raise ValueError('A nonempty document is required.')
        return self.collection.insert_one(data).acknowledged

    def read(self, query):
        """Return every matching document; an empty query retrieves all."""
        return list(self.collection.find(query))

    def update(self, query, changes):
        """Return the number of modified documents."""
        if not query or not changes:
            raise ValueError('A query and changes are required.')
        return self.collection.update_many(query, {'$set': changes}).modified_count

    def delete(self, query):
        """Return the number of deleted documents; reject accidental wipes."""
        if not query:
            raise ValueError('A nonempty deletion query is required.')
        return self.collection.delete_many(query).deleted_count
