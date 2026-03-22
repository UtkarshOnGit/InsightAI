from datetime import datetime

from database.mongo import messages_collection


async def store_message(
    session_id,
    tenant_id,
    user_id,
    role,
    content,
    tokens
):

    message = {
        "session_id": session_id,
        "tenant_id": tenant_id,
        "user_id": user_id,
        "role": role,
        "content": content,
        "tokens": tokens,
        "timestamp": datetime.utcnow()
    }

    messages_collection.insert_one(message)


from database.mongo import messages_collection


async def get_conversation_history(session_id):

    cursor = messages_collection.find(
        {"session_id": session_id}
    ).sort("timestamp", 1)

    messages = []

    for msg in cursor:
        messages.append(msg)

    return messages