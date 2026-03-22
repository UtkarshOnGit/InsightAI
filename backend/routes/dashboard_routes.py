from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from utils.jwt_handler import verify_token

# Importing the updated, secure functions we created in dashboard_service.py
from services.dashboard_service import (
    get_tenant_usage,
    get_tenant_sessions,
    get_tenant_chats
)

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])
security = HTTPBearer()

# Improved token extraction and validation
def get_current_tenant(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        token = credentials.credentials
        payload = verify_token(token)
        return payload["tenant_id"]
    except:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

@router.get("/usage")
def usage_summary(tenant_id: str = Depends(get_current_tenant)):
    # Automatically uses the tenant_id extracted from the token
    return get_tenant_usage(tenant_id)

@router.get("/sessions")
def list_sessions(tenant_id: str = Depends(get_current_tenant)):
    return get_tenant_sessions(tenant_id)

@router.get("/chats/{session_id}")
def chat_history(session_id: str, tenant_id: str = Depends(get_current_tenant)):
    # FIXED: Now passes BOTH tenant_id and session_id to ensure a tenant 
    # can only view their own chat histories.
    return get_tenant_chats(tenant_id, session_id)