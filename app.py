"""
WhatsApp Voice AI Assistant Application
=====================================

This module serves as the main entry point for the FastAPI application.
It handles:
1. Webhook endpoints for Twilio WhatsApp integration.
2. Background task management for voice processing.
3. Static file serving for generated audio responses.
4. Startup validation of API keys and services.

Architecture:
- Voice messages are processed asynchronously in background tasks to avoid Twilio timeouts.
- Text messages are processed synchronously (can be updated to async if needed).
- Integrates with Google Gemini (LLM & Transcription), Serper (Search), and Twilio (Messaging).
"""

import uvicorn
from fastapi import FastAPI, Request, Form, Response, BackgroundTasks
from fastapi.staticfiles import StaticFiles
from twilio.twiml.messaging_response import MessagingResponse

from config.settings import settings
from utils.logger import get_logger
from services import twilio_service, audio_processor, transcription, llm_service, validator, tts_service
import sys
import os

logger = get_logger(__name__)

app = FastAPI(
    title="WhatsApp Voice AI",
    description="AI-powered WhatsApp bot with voice transcription and web search capabilities.",
    version="1.0.0"
)

# Mount static files for audio
os.makedirs("static/audio", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.on_event("startup")
async def startup_event():
    """
    Execute startup checks and validation.
    
    Verifies that all required API keys (Gemini, Twilio, Serper) are valid.
    Logs errors if critical configuration is missing.
    """
    logger.info("Performing startup checks...")
    is_valid = await validator.validate_api_keys()
    
    if not is_valid:
        logger.error("Startup validation FAILED. Please check your .env file.")
        logger.critical("!!! SYSTEM NOT READY - API KEYS INVALID !!!")
    else:
        logger.info("Startup validation PASSED. System is ready to serve requests.")

@app.get("/health")
async def health_check():
    """
    Health check endpoint to verify service status.
    
    Returns:
        dict: Status and service name.
    """
    return {"status": "ok", "service": "WhatsApp Voice AI"}

async def process_voice_background(sender: str, media_url: str, base_url: str):
    """
    Background task to handle full voice message processing pipeline.
    
    Pipeline Steps:
    1. Download audio from Twilio.
    2. Convert audio to WAV format.
    3. Transcribe audio using Google Gemini.
    4. Generate AI response (with optional web search).
    5. Convert text response to speech (TTS).
    6. Send audio and text response back to user via Twilio.

    Args:
        sender (str): The WhatsApp number of the sender.
        media_url (str): The URL of the voice media from Twilio.
        base_url (str): The base URL of the server (ngrok) for serving the response audio.
    """
    try:
        logger.info(f"Background: Processing voice message from {sender}")
        
        # 1. Download Audio
        audio_content = twilio_service.download_audio(media_url)
        
        # 2. Convert to WAV
        wav_path = audio_processor.convert_audio(audio_content)
        
        # 3. Transcribe (Sync)
        transcribed_text = transcription.transcribe(wav_path)
        logger.info(f"Background: Transcribed: {transcribed_text}")
        
        # 4. Process with LLM (Async)
        response_text = await llm_service.process_message(transcribed_text)
        
        # 5. Generate Voice Response (Sync)
        audio_rel_path = tts_service.generate_audio(response_text)
        
        # 6. Send Message via Twilio
        if audio_rel_path:
            audio_url = f"{base_url}/{audio_rel_path}"
            logger.info(f"Background: Sending voice response: {audio_url}")
            # Send both text and audio
            twilio_service.send_message(to=sender, body=response_text, media_url=audio_url)
        else:
            # Fallback to text only
            logger.warning("TTS generation failed, falling back to text response")
            twilio_service.send_message(to=sender, body=response_text)
            
    except Exception as e:
        logger.error(f"Background Voice Processing Failed: {e}")
        twilio_service.send_message(to=sender, body="Sorry, I encountered an error processing your voice message.")

@app.post("/whatsapp")
async def whatsapp_webhook(request: Request, background_tasks: BackgroundTasks):
    """
    Main Webhook Endpoint for Twilio WhatsApp Messages.
    
    Handles:
    - Voice Messages: Offloaded to background tasks to prevent timeouts.
    - Text Messages: Processed immediately.
    
    Args:
        request (Request): The FastAPI request object.
        background_tasks (BackgroundTasks): FastAPI background task handler.
        
    Returns:
        Response: TwiML response (XML).
    """
    try:
        form_data = await request.form()
        sender = form_data.get("From")
        body = form_data.get("Body")
        num_media = int(form_data.get("NumMedia", 0))
        
        logger.info(f"Received message from {sender}. Media: {num_media}, Body: {body}")
        
        # Initialize TwiML response
        twiml = MessagingResponse()

        if num_media > 0:
            media_url = form_data.get("MediaUrl0")
            media_type = form_data.get("MediaContentType0")
            
            if "audio" in media_type:
                logger.info("Queuing voice message for background processing...")
                
                # Construct base_url for the callback
                scheme = request.url.scheme
                if "ngrok" in str(request.base_url):
                    scheme = "https"
                base_url = f"{scheme}://{request.headers.get('host')}"
                
                # Add to background tasks
                background_tasks.add_task(process_voice_background, sender, media_url, base_url)
                
                # Respond immediately to Twilio to avoid timeout
                return Response(content=str(twiml), media_type="application/xml")

        elif body:
            # --- Text Flow ---
            logger.info("Processing text message...")
            response_text = await llm_service.process_message(body)
            
            # Split message if it exceeds WhatsApp limit (1600 chars)
            if len(response_text) > 1600:
                response_text = response_text[:1597] + "..."
                
            twiml.message(response_text)
            return Response(content=str(twiml), media_type="application/xml")
            
        else:
            twiml.message("Please send a text message or a voice note.")
            return Response(content=str(twiml), media_type="application/xml")

    except Exception as e:
        logger.error(f"Error processing webhook: {e}")
        twiml = MessagingResponse()
        twiml.message("Sorry, I encountered an error while processing your request.")
        return Response(content=str(twiml), media_type="application/xml")

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=settings.PORT, reload=True)
