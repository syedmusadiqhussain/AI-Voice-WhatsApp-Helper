"""
Configuration Settings
====================
This module handles loading and validating environment variables using Pydantic.
It ensures that all required API keys and configuration options are present.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    """
    Application settings model.
    Reads values from .env file or environment variables.
    """
    TWILIO_ACCOUNT_SID: str = Field(..., description="Twilio Account SID")
    TWILIO_AUTH_TOKEN: str = Field(..., description="Twilio Auth Token")
    TWILIO_WHATSAPP_NUMBER: str = Field(..., description="Twilio WhatsApp Number")
    
    OPENAI_API_KEY: str | None = Field(None, description="OpenAI API Key (Optional)")
    GOOGLE_API_KEY: str = Field(..., description="Google Gemini API Key")
    SERPER_API_KEY: str = Field(..., description="Serper API Key")
    
    PORT: int = Field(8000, description="Application Port")

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()
