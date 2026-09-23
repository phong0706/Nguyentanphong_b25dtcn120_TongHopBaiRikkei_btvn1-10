import os
from typing import List
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "FastAPI Course Final Project"
    API_V1_STR: str = "/api/v1"
    
    # JWT & Security
    SECRET_KEY: str = os.getenv("SECRET_KEY", "supersecretkeythatnoonewillguess1234567890!")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days
    
    # Database
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./sql_app.db")
    
    # CORS
    BACKEND_CORS_ORIGINS: List[str] = ["*"]
    
    # File Storage
    UPLOAD_DIR: str = "static/uploads"

    class Config:
        case_sensitive = True

settings = Settings()
