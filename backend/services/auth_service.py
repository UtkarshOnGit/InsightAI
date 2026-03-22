from database.mongo import tenants_collection
from utils.jwt_handler import create_token
from fastapi import HTTPException
import bcrypt
import uuid

def signup(company_name, email, password):
    existing = tenants_collection.find_one({"email": email})
    if existing:
        raise HTTPException(status_code=400, detail="User already exists")

    hashed_pw = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    tenant_id = str(uuid.uuid4())
    api_key = str(uuid.uuid4())

    # --- UPDATED MONGODB INSERT ---
    tenants_collection.insert_one({
        "tenant_id": tenant_id,
        "company_name": company_name,
        "email": email,
        "password": hashed_pw,
        "api_key": api_key,
        "account_status": "pending_payment", # <--- NEW: Locks the account
        "stripe_customer_id": None,          # <--- NEW: Placeholder for Stripe
        "created_at": str(uuid.uuid1())
    })

    token = create_token({"tenant_id": tenant_id})

    return {
        "token": token,
        "tenant_id": tenant_id,
        "api_key": api_key,
        "account_status": "pending_payment" # Send status to frontend
    }

def login(email, password):
    user = tenants_collection.find_one({"email": email})

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if not bcrypt.checkpw(password.encode(), user["password"]):
        raise HTTPException(status_code=401, detail="Invalid password")

    api_key = user.get("api_key")
    if not api_key:
        api_key = str(uuid.uuid4())
        tenants_collection.update_one(
            {"_id": user["_id"]}, 
            {"$set": {"api_key": api_key}}
        )

    # --- NEW: Get account status for older users ---
    # If they are an old user without a status, assume they are pending payment
    account_status = user.get("account_status", "pending_payment")
    
    # Optional self-healing for old accounts:
    if "account_status" not in user:
        tenants_collection.update_one(
            {"_id": user["_id"]}, 
            {"$set": {"account_status": "pending_payment", "stripe_customer_id": None}}
        )

    token = create_token({"tenant_id": user["tenant_id"]})

    return {
        "token": token,
        "tenant_id": user["tenant_id"],
        "api_key": api_key,
        "account_status": account_status # <--- NEW: Send status to frontend
    }