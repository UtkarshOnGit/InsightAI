from pydantic import BaseModel


class UsageResponse(BaseModel):
    tenant_id: str
    total_tokens: int
    total_cost: float   # ✅ NEW


class SessionResponse(BaseModel):
    session_id: str
    user_id: str