from pydantic import BaseModel


class ChatRequest(BaseModel):

    session_id: str
    tenant_id: str
    question: str
    user_id: str


class ChatResponse(BaseModel):

    answer: str