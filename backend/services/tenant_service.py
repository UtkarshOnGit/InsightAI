import uuid
from datetime import datetime

from database.mongo import tenants_collection


async def create_tenant(data):

    tenant_id = str(uuid.uuid4())

    tenant = {
        "_id": tenant_id,
        "company_name": data.company_name,
        "email": data.email,
        "created_at": datetime.utcnow(),
        "billing_status": "inactive",
        "chatbot_active": False
    }

    await tenants_collection.insert_one(tenant)

    return tenant