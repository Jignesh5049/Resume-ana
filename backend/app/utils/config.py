"""
Configuration Management
"""

import os
from typing import List
from pydantic import BaseSettings


class Settings(BaseSettings):
    """Application settings"""
    
    # App settings
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    DEBUG: bool = ENVIRONMENT == "development"
    API_VERSION: str = "1.0.0"
    
    # Server settings
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # Database
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "sqlite:///./test.db"
    )
    
    # File upload
    UPLOAD_DIR: str = os.getenv("UPLOAD_DIR", "./uploads")
    MAX_FILE_SIZE: int = 50 * 1024 * 1024  # 50MB
    ALLOWED_RESUME_TYPES: List[str] = ["pdf", "docx", "txt"]
    
    # CORS
    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
    ]
    
    # NLP & ML
    NLP_MODEL_NAME: str = "all-MiniLM-L6-v2"
    SKILL_SIMILARITY_THRESHOLD: float = 0.7
    SEMANTIC_SIMILARITY_THRESHOLD: float = 0.6
    
    # Scoring weights
    SKILL_OVERLAP_WEIGHT: float = 0.30
    EXPERIENCE_RELEVANCE_WEIGHT: float = 0.40
    SEMANTIC_SIMILARITY_WEIGHT: float = 0.20
    ATS_KEYWORD_WEIGHT: float = 0.10
    
    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
