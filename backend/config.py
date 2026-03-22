import os
from dotenv import load_dotenv
from pathlib import Path

# Load .env from project root
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

class Settings:
    # MongoDB
    MONGO_URI: str = os.getenv("MONGO_URI")
    DATABASE_NAME: str = os.getenv("DATABASE_NAME")

    # Qdrant
    QDRANT_HOST: str = os.getenv("QDRANT_HOST", "localhost")
    QDRANT_PORT: int = int(os.getenv("QDRANT_PORT", 6333))

    # NVIDIA LLM
    LLM_MODEL: str = os.getenv("LLM_MODEL")
    LLM_BASE_URL: str = os.getenv("LLM_BASE_URL")
    NVIDIA_API_KEY: str = os.getenv("NVIDIA_API_KEY")

    # JWT
    JWT_SECRET: str = os.getenv("JWT_SECRET")

    # Stripe
    STRIPE_SECRET_KEY: str = os.getenv("STRIPE_SECRET_KEY")

    # Email
    SMTP_EMAIL: str = os.getenv("SMTP_EMAIL")
    SMTP_PASSWORD: str = os.getenv("SMTP_PASSWORD")

settings = Settings()