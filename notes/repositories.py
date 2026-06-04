from pymongo import MongoClient
from bson import ObjectId

client = MongoClient("mongodb://localhost:27017/")
db = client["sticky_notes_db"]
collection = db["notes"]

class NoteRepository:

    def get_all(self):
        notes = list(collection.find())
        for note in notes:
            note["_id"] = str(note["_id"])
        return notes

    def get_by_id(self, note_id):
        note = collection.find_one({"_id": ObjectId(note_id)})
        note["_id"] = str(note["_id"])
        return note

    def create(self, data):
        note = {
            "title": data.get("title"),
            "content": data.get("content")
        }
        result = collection.insert_one(note)
        note["_id"] = str(result.inserted_id)
        return note

    def update(self, note_id, data):
        collection.update_one(
            {"_id": ObjectId(note_id)},
            {"$set": data}
        )
        return self.get_by_id(note_id)

    def delete(self, note_id):
        collection.delete_one({"_id": ObjectId(note_id)})
