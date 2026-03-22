from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel

from schemas.chat_schema import ChatRequest
from schemas.session_schema import SessionCreate

from services.chat_service import process_chat
from services.session_service import create_session
from database.mongo import db

router = APIRouter()
tenants_collection = db["tenants"] # Needed to look up the API key

@router.post("/create-session")
async def create_chat_session(data: SessionCreate):
    session_id = await create_session(
        data.tenant_id,
        data.user_id
    )
    return {"session_id": session_id}

@router.post("/ask")
async def ask_question(data: ChatRequest):
    answer = await process_chat(
        data.session_id,
        data.tenant_id,
        data.user_id,
        data.question
    )
    return {"answer": answer}

# --- NEW SECURE WIDGET ROUTE ---
class WidgetChatRequest(BaseModel):
    session_id: str
    question: str

@router.post("/widget")
async def widget_chat(
    data: WidgetChatRequest, 
    x_api_key: str = Header(...)
):
    # 1. Securely identify the tenant using the API Key
    tenant = tenants_collection.find_one({"api_key": x_api_key})
    if not tenant:
        raise HTTPException(status_code=401, detail="Invalid API Key")
        
    tenant_id = tenant["tenant_id"]
    
    # 2. Create a standardized user_id for the widget visitor
    user_id = f"widget_user_{data.session_id[:8]}" 

    # 3. Process the chat
    answer = await process_chat(
        session_id=data.session_id,
        tenant_id=tenant_id,
        user_id=user_id,
        question=data.question
    )

    return {"answer": answer}