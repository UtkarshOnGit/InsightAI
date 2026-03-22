import jwt
from datetime import datetime, timedelta
import os

SECRET_KEY = os.getenv("JWT_SECRET", "secret")

def create_token(data: dict):
    payload = data.copy()
    payload["exp"] = datetime.utcnow() + timedelta(hours=24)

    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")


def verify_token(token: str):
    return jwt.decode(token, SECRET_KEY, algorithms=["HS256"])