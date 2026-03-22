from pydantic import BaseModel
from datetime import datetime


class SessionCreate(BaseModel):

    tenant_id: str
    user_id: str


class SessionResponse(BaseModel):

    session_id: str