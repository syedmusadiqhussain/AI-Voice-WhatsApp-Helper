"""
Text-to-Speech Service
====================
This module handles audio generation using gTTS (Google Text-to-Speech).
It provides:
1. Conversion of text responses into MP3 audio files.
2. Storage management for generated audio.
3. Path resolution for serving audio via static files.
"""

from gtts import gTTS
import os
import uuid
from utils.logger import get_logger

logger = get_logger(__name__)

# Directory to save generated audio
AUDIO_DIR = "static/audio"
os.makedirs(AUDIO_DIR, exist_ok=True)

def generate_audio(text: str) -> str:
    """
    Convert text to speech using gTTS.
    
    This function:
    1. Generates a unique filename for the audio.
    2. Converts the text to speech using Google's TTS engine.
    3. Saves the file to the static/audio directory.
    
    Args:
        text (str): The text content to convert to speech.
        
    Returns:
        str: The relative path to the generated audio file (e.g., 'static/audio/xyz.mp3').
             Returns None if generation fails.
    """
    try:
        # Generate unique filename
        filename = f"response_{uuid.uuid4()}.mp3"
        filepath = os.path.join(AUDIO_DIR, filename)
        
        logger.info(f"Generating audio for text: {text[:50]}...")
        
        # Create TTS object
        tts = gTTS(text=text, lang='en')
        
        # Save to file
        tts.save(filepath)
        
        logger.info(f"Audio saved to: {filepath}")
        
        # Return path relative to static mount
        return f"static/audio/{filename}"
        
    except Exception as e:
        logger.error(f"TTS generation failed: {e}")
        return None
