from datetime import datetime
from database.mongo import db  # Need to import db to get tenants

usage_collection = db["usage_logs"]
tenants_collection = db["tenants"] # Added this

COST_PER_TOKEN = 1.0  # Adjust if you want $1 per 1k, but your dashboard says $1 per token

async def log_token_usage(tenant_id, tokens):
    cost = tokens * COST_PER_TOKEN 

    # 1. Log to the detailed history (as you were doing)
    usage_collection.insert_one({
        "tenant_id": tenant_id,
        "tokens": tokens,
        "cost": cost,
        "timestamp": datetime.utcnow()
    })

    # 2. CRITICAL: Increment the unbilled counter in the tenant record
    # This is what the Dashboard reads and what the Webhook resets
    tenants_collection.update_one(
        {"tenant_id": tenant_id},
        {"$inc": {"tokens_since_last_pay": tokens}}
    )