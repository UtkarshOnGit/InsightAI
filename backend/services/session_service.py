import uuid
from datetime import datetime

from database.mongo import chat_sessions_collection


async def create_session(tenant_id: str, user_id: str):

    session_id = str(uuid.uuid4())

    session = {
        "_id": session_id,
        "tenant_id": tenant_id,
        "user_id": user_id,
        "created_at": datetime.utcnow()
    }

    chat_sessions_collection.insert_one(session)

    return session_id