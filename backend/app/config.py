"""
Configuration settings for AgriMarket backend.
"""
import os
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application configuration."""
    
    model_config = SettingsConfigDict(env_file=".env", extra="allow")
    
    # Application
    APP_NAME: str = "AgriMarket API"
    APP_VERSION: str = "1.0.0"
    
    # Database
    DATABASE_URL: str = "sqlite:///./agrimarket.db"
    
    # CORS - supports both environment variable and defaults
    FRONTEND_URL: str = "http://localhost:5173"
    
    # Business Logic
    GST_PERCENTAGE: int = 18
    
    @property
    def CORS_ORIGINS(self) -> list[str]:
        """
        Get CORS origins from FRONTEND_URL environment variable.
        Supports comma-separated list for multiple origins.
        """
        frontend_urls = self.FRONTEND_URL.split(",")
        # Clean up whitespace and add localhost for development
        origins = [url.strip() for url in frontend_urls]
        
        # Always allow localhost for development
        dev_origins = [
            "http://localhost:5173",
            "http://localhost:3000",
        ]
        
        return list(set(origins + dev_origins))


settings = Settings()
