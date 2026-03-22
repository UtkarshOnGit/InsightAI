from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")

client = MongoClient(MONGO_URI)

# Database
db = client["insight_ai"]

# Collections
tenants_collection = db["tenants"]
documents_collection = db["documents"]
sessions_collection = db["sessions"]
messages_collection = db["messages"]
usage_collection = db["usage_logs"]
chat_sessions_collection = db["chat_sessions"]