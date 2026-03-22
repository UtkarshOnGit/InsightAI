from database.mongo import db
from datetime import datetime

usage_collection = db["usage_logs"]

async def log_usage(tenant_id, session_id, user_id, input_tokens, output_tokens):

    total_tokens = input_tokens + output_tokens

    usage_collection.insert_one({
        "tenant_id": tenant_id,
        "session_id": session_id,
        "user_id": user_id,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": total_tokens,
        "timestamp": datetime.utcnow()
    })