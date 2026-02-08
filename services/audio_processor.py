"""
Audio Processing Service
======================

This module handles audio format conversions required for compatibility between
Twilio (OGG/OPUS) and Google Gemini (WAV/MP3).
"""

import os
import tempfile
from pydub import AudioSegment
from utils.logger import get_logger

logger = get_logger(__name__)

def convert_audio(audio_bytes: bytes) -> str:
    """
    Convert raw audio bytes (typically OGG/OPUS from Twilio) to a WAV file.
    
    This is necessary because the transcription service often requires standard 
    WAV or MP3 formats, while WhatsApp sends OGG.

    Args:
        audio_bytes (bytes): The raw audio data.

    Returns:
        str: The absolute path to the temporary WAV file.

    Raises:
        Exception: If conversion fails (e.g., FFMPEG missing).
    """
    ogg_path = None
    try:
        # Create temp OGG file
        with tempfile.NamedTemporaryFile(suffix='.ogg', delete=False) as ogg:
            ogg.write(audio_bytes)
            ogg_path = ogg.name
        
        # Convert to WAV
        audio = AudioSegment.from_ogg(ogg_path)
        
        # Create temp WAV file path
        wav_fd, wav_path = tempfile.mkstemp(suffix='.wav')
        os.close(wav_fd) # Close file descriptor immediately
        
        audio.export(wav_path, format='wav')
        logger.info(f"Converted audio to WAV: {wav_path}")
        
        return wav_path
        
    except Exception as e:
        logger.error(f"Audio conversion failed: {e}")
        raise
    finally:
        # Cleanup temp OGG file
        if ogg_path and os.path.exists(ogg_path):
            try:
                os.unlink(ogg_path)
            except Exception as e:
                logger.warning(f"Failed to delete temp file {ogg_path}: {e}")
