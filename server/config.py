"""
Configuration settings for the FastAPI server.
"""
from pydantic_settings import BaseSettings
from typing import List
import os


class Settings(BaseSettings):

    APP_NAME: str = "Wordly API"
    APP_DESCRIPTION: str = "A FastAPI server for the Wordly application"
    APP_VERSION: str = "1.0.0"
    
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = False
    
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:8081",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:8081",
    ]
    
    class Config:
        env_file = ".env"
        case_sensitive = True
settings = Settings()
