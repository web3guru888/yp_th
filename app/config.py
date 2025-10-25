"""
Configuration for Yellow Pages Thailand API wrapper
"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings"""

    # API Information
    APP_NAME: str = "Yellow Pages Thailand API Wrapper"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = "FastAPI wrapper for Yellow Pages Thailand endpoints"

    # Upstream service
    YELLOWPAGES_BASE_URL: str = "https://www.yellowpages.co.th"

    # Server configuration
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = False

    # CORS settings
    CORS_ORIGINS: list = [
        "http://localhost:3000",
        "http://localhost:8000",
        "http://localhost:8080",
    ]

    # Request timeout (seconds)
    REQUEST_TIMEOUT: int = 30

    # Rate limiting (requests per minute)
    RATE_LIMIT_PER_MINUTE: int = 60

    # Logging
    LOG_LEVEL: str = "INFO"

    # Optional API key for authentication
    API_KEY: Optional[str] = None

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
