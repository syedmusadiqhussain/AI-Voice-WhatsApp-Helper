"""
Audio Transcription Service
=========================

This module handles the transcription of voice messages using Google's Gemini Flash model.
It uploads the audio file to Google AI Studio, generates the transcription, and cleans up.
"""

import google.generativeai as genai
import os
from config.settings import settings
from utils.logger import get_logger

logger = get_logger(__name__)

# Configure Gemini
genai.configure(api_key=settings.GOOGLE_API_KEY)

def transcribe(audio_path: str) -> str:
    """
    Transcribe audio file using Google Gemini 1.5/2.0 Flash.
    
    This function:
    1. Uploads the local audio file to Google's temporary storage.
    2. Prompts Gemini to transcribe the audio verbatim.
    3. Returns the text.
    4. Cleans up both the remote file and the local file.

    Args:
        audio_path (str): Path to the local WAV file.

    Returns:
        str: The transcribed text.

    Raises:
        FileNotFoundError: If audio file doesn't exist.
        Exception: If transcription fails.
    """
    try:
        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"Audio file not found: {audio_path}")

        logger.info(f"Uploading audio to Gemini: {audio_path}")
        
        # 1. Upload the file
        audio_file = genai.upload_file(audio_path)
        
        # 2. Transcribe
        model = genai.GenerativeModel("gemini-flash-latest") # Using Latest Flash for audio
        
        logger.info("Generating transcription...")
        response = model.generate_content(
            [
                "Please transcribe this audio file verbatim. Do not add any commentary or markdown formatting, just the text.",
                audio_file
            ]
        )
        
        text = response.text.strip()
        logger.info(f"Transcription result: {text[:50]}...")
        
        # 3. Cleanup remote file (optional but good practice)
        # Note: 'audio_file' is a File object, we can delete it using its name
        try:
            genai.delete_file(audio_file.name)
        except Exception as e:
            logger.warning(f"Failed to delete remote file {audio_file.name}: {e}")
            
        return text

    except Exception as e:
        logger.error(f"Transcription failed: {e}")
        raise
    finally:
        # Cleanup local WAV file
        if os.path.exists(audio_path):
            try:
                os.unlink(audio_path)
            except Exception as e:
                logger.warning(f"Failed to delete audio file {audio_path}: {e}")
