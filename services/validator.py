"""
System Validator
==============
This module performs health checks and validation of external services.
It is used at startup to ensure all required APIs (Gemini, Serper, Twilio) are accessible.
"""

import requests
import google.generativeai as genai
from twilio.rest import Client
from config.settings import settings
from utils.logger import get_logger

logger = get_logger(__name__)

async def validate_api_keys():
    """
    Validate all API keys by making minimal test requests.
    
    Checks:
    1. Google Gemini API
    2. Serper (Google Search) API
    3. Twilio API
    
    Returns:
        bool: True if ALL keys are valid, False otherwise.
    """
    all_valid = True
    
    logger.info("Starting API key validation...")

    # 1. Validate Gemini
    try:
        genai.configure(api_key=settings.GOOGLE_API_KEY)
        model = genai.GenerativeModel('gemini-flash-latest')
        # Just checking if we can configure without error, 
        # listing models is better but requires simple auth check
        genai.list_models()
        logger.info("✅ Google Gemini API key is valid.")
    except Exception as e:
        logger.error(f"❌ Google Gemini API key validation failed: {e}")
        all_valid = False

    # 3. Validate Serper
    try:
        response = requests.post(
            "https://google.serper.dev/search",
            headers={"X-API-KEY": settings.SERPER_API_KEY, "Content-Type": "application/json"},
            json={"q": "test", "num": 1}
        )
        if response.status_code == 200:
            logger.info("✅ Serper API key is valid.")
        else:
            logger.error(f"❌ Serper API key validation failed: {response.status_code} - {response.text}")
            all_valid = False
    except Exception as e:
        logger.error(f"❌ Serper API key validation failed: {e}")
        all_valid = False

    # 4. Validate Twilio
    try:
        client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
        client.api.v2010.accounts(settings.TWILIO_ACCOUNT_SID).fetch()
        logger.info("✅ Twilio credentials are valid.")
    except Exception as e:
        logger.error(f"❌ Twilio credential validation failed: {e}")
        all_valid = False

    if all_valid:
        logger.info("🎉 All API keys verified successfully! System is ready.")
    else:
        logger.error("⚠️  Some API keys are invalid. The system may not function correctly.")

    return all_valid
