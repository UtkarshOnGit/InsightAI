from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class Tenant(BaseModel):

    company_name: str
    email: EmailStr

    created_at: datetime = datetime.utcnow()

    billing_status: str = "inactive"

    chatbot_active: bool = False