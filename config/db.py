from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")  # or Atlas URI
db = client["nyayabot_db"]

users_col = db["users"]
history_col = db["history"]
