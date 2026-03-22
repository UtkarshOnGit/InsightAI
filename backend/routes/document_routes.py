from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import shutil
import os
import jwt

from services.ingestion_service import process_document
from utils.jwt_handler import verify_token
from database.mongo import documents_collection # <--- ADD THIS IMPORT

router = APIRouter()
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)
security = HTTPBearer()

@router.post("/upload-document")
async def upload_document(
    file: UploadFile = File(...), 
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials
    try:
        payload = verify_token(token)
        tenant_id = payload.get("tenant_id")
        if not tenant_id:
            raise HTTPException(status_code=401, detail="Invalid token: missing tenant_id")
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    file_path = f"{UPLOAD_DIR}/{file.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    document_id = await process_document(file_path, tenant_id)

    return {
        "message": "Document processed successfully",
        "document_id": document_id
    }

# --- NEW ROUTE TO FETCH DOCUMENTS ---
@router.get("/")
async def get_documents(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    try:
        payload = verify_token(token)
        tenant_id = payload.get("tenant_id")
        if not tenant_id:
            raise HTTPException(status_code=401, detail="Invalid token: missing tenant_id")
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    # Fetch all documents belonging to this tenant
    docs_cursor = documents_collection.find({"tenant_id": tenant_id})
    
    # Convert MongoDB cursor to a list of dicts
    documents = []
    for doc in docs_cursor:
        documents.append({
            "id": str(doc["_id"]),
            "filename": doc.get("filename", "Unknown File"),
            "tenant_id": doc.get("tenant_id")
        })

    return documents