from motor.motor_asyncio import AsyncIOMotorClient
from qdrant_client import QdrantClient
from config import settings

# -------------------------
# MongoDB Connection
# -------------------------

mongo_client = AsyncIOMotorClient(settings.MONGO_URI)

database = mongo_client[settings.DATABASE_NAME]

# Collections

tenants_collection = database["tenants"]
users_collection = database["users"]
documents_collection = database["documents"]
chat_sessions_collection = database["chat_sessions"]
messages_collection = database["messages"]
usage_collection = database["usage"]


# -------------------------
# Qdrant Vector Database
# -------------------------

qdrant_client = QdrantClient(
    host=settings.QDRANT_HOST,
    port=settings.QDRANT_PORT
)

VECTOR_COLLECTION = "document_embeddings"