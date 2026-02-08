"""
Twilio Integration Service
========================

This module handles all interactions with the Twilio API, including:
1. Downloading voice media from WhatsApp messages.
2. Sending text and media messages back to users.
3. Validating webhook signatures for security.
"""

import requests
from twilio.rest import Client
from twilio.request_validator import RequestValidator
from twilio.base.exceptions import TwilioRestException
from config.settings import settings
from utils.logger import get_logger

logger = get_logger(__name__)

# Initialize Twilio Client
client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)

def download_audio(media_url: str) -> bytes:
    """
    Download audio content from a Twilio Media URL.
    
    Twilio media URLs are protected and require Basic Authentication using
    the Account SID and Auth Token.

    Args:
        media_url (str): The URL provided by Twilio in the webhook.

    Returns:
        bytes: The binary content of the audio file.

    Raises:
        ConnectionError: If authentication fails (401).
        Exception: For other download failures.
    """
    try:
        # Twilio media URLs usually require auth
        response = requests.get(
            media_url, 
            auth=(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
        )
        if response.status_code == 401:
            logger.error("Twilio Download Failed: 401 Unauthorized. Check your SID/Token.")
            raise ConnectionError("Twilio Authentication Failed")
            
        response.raise_for_status()
        return response.content
    except Exception as e:
        logger.error(f"Failed to download audio: {e}")
        raise

def send_message(to: str, body: str, media_url: str = None) -> str:
    """
    Send a WhatsApp message to a user.
    
    Supports sending text-only messages or messages with media attachments (audio/images).

    Args:
        to (str): The recipient's WhatsApp number (e.g., 'whatsapp:+1234567890').
        body (str): The text content of the message.
        media_url (str, optional): URL of the media to attach. Defaults to None.

    Returns:
        str: The SID of the sent message.

    Raises:
        TwilioRestException: If the Twilio API returns an error.
    """
    try:
        message_args = {
            "from_": settings.TWILIO_WHATSAPP_NUMBER,
            "to": to,
            "body": body
        }
        if media_url:
            message_args["media_url"] = [media_url]

        msg = client.messages.create(**message_args)
        logger.info(f"Message sent to {to}: {msg.sid}")
        return msg.sid
    except TwilioRestException as e:
        if e.status == 401:
            logger.critical("Twilio Send Failed: 401 Unauthorized. Check your credentials.")
        logger.error(f"Twilio Error: {e}")
        raise
    except Exception as e:
        logger.error(f"Failed to send message: {e}")
        raise

def validate_signature(url: str, params: dict, signature: str) -> bool:
    """
    Validate that the incoming webhook request is genuinely from Twilio.
    
    Args:
        url (str): The full URL of the webhook endpoint.
        params (dict): The form parameters included in the request.
        signature (str): The 'X-Twilio-Signature' header value.

    Returns:
        bool: True if signature is valid, False otherwise.
    """
    try:
        validator = RequestValidator(settings.TWILIO_AUTH_TOKEN)
        return validator.validate(url, params, signature)
    except Exception as e:
        logger.error(f"Signature validation error: {e}")
        return False
