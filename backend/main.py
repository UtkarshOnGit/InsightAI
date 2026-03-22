from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from routes import dashboard_routes
from routes import tenant_routes, document_routes, chat_routes
from vector_store.qdrant_service import create_collection_if_not_exists
from routes import auth_routes
from routes import billing_routes


app = FastAPI(
    title="InsightAI Backend"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    create_collection_if_not_exists()

app.include_router(tenant_routes.router, prefix="/tenant", tags=["Tenant"])
app.include_router(document_routes.router, prefix="/documents", tags=["Documents"])
app.include_router(chat_routes.router, prefix="/chat", tags=["Chat"])
app.include_router(dashboard_routes.router)   # ✅ fixed
app.include_router(auth_routes.router)
app.include_router(billing_routes.router)
# app.include_router(auth_routes.router, prefix="/auth", tags=["Auth"])

@app.get("/")
async def root():
    return {"message": "InsightAI backend running"}

app.mount("/static", StaticFiles(directory="static"), name="static")