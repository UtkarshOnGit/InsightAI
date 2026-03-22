from fastapi import APIRouter
from schemas.auth_schema import SignupRequest, LoginRequest
from services.auth_service import signup, login

router = APIRouter(prefix="/auth", tags=["Auth"])

# Removed "async" and "await"
@router.post("/signup")
def signup_user(data: SignupRequest):
    return signup(data.company_name, data.email, data.password)

# Removed "async" and "await"
@router.post("/login")
def login_user(data: LoginRequest):
    return login(data.email, data.password)