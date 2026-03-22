from database.mongo import db

usage_collection = db["usage_logs"]
# FIXED: Changed from "sessions" to "chat_sessions" to match session_service.py
session_collection = db["chat_sessions"] 
message_collection = db["messages"]
tenants_collection = db["tenants"]

# --- UPDATE THIS IN dashboard_service.py ---

def get_tenant_usage(tenant_id):
    # 1. Get the lifetime total from logs
    pipeline = [
        {"$match": {"tenant_id": tenant_id}},
        {
            "$group": {
                "_id": "$tenant_id", 
                "total_tokens": {"$sum": "$tokens"} # Match the field name in billing_service
            }
        }
    ] 
    result = list(usage_collection.aggregate(pipeline))
    lifetime_tokens = result[0]["total_tokens"] if result else 0

    # 2. Get the 'Current Billable' tokens
    tenant = tenants_collection.find_one({"tenant_id": tenant_id}, {"tokens_since_last_pay": 1})
    billable_tokens = tenant.get("tokens_since_last_pay", 0) if tenant else 0

    return {
        "tenant_id": tenant_id,
        "total_tokens": lifetime_tokens,
        "billable_tokens": billable_tokens,
        "current_cost": round(billable_tokens * 1.0, 2) 
    }

def get_tenant_sessions(tenant_id):
    # Added sorting so the newest chats appear at the top of the list
    sessions_cursor = session_collection.find({"tenant_id": tenant_id}).sort("created_at", -1)

    sessions = []
    for s in sessions_cursor:
        sessions.append({
            # FIXED: Mapped "_id" to "session_id" so React can read it properly
            "session_id": str(s["_id"]),
            "user_id": s.get("user_id", "Unknown User"),
            "created_at": str(s.get("created_at"))
        })

    return sessions


def get_tenant_chats(tenant_id, session_id):
    # FIXED: Added tenant_id to the query so companies can only see their own chats
    chats_cursor = message_collection.find({
        "tenant_id": tenant_id,
        "session_id": session_id
    }).sort("timestamp", 1) # 1 ensures messages are in chronological order

    chats = []
    for chat in chats_cursor:
        chats.append({
            "role": chat.get("role"),
            "content": chat.get("content"),
            "timestamp": str(chat.get("timestamp"))
        })

    return chats