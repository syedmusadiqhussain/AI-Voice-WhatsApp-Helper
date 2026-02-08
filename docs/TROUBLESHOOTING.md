# Troubleshooting Guide

## Common Issues

### 1. "No response from Twilio"
*   **Cause**: Timeout or Webhook URL mismatch.
*   **Fix**:
    *   Check if Ngrok is running.
    *   Verify the Ngrok URL in Twilio Sandbox settings matches the current Ngrok session.
    *   Ensure `python app.py` is running without errors.

### 2. Voice messages not processed
*   **Cause**: FFMPEG missing or API limits.
*   **Fix**:
    *   Ensure FFMPEG is installed and in your system PATH (required for `pydub`).
    *   Check server logs for "Quota exceeded" errors from Gemini.

### 3. "Quota exceeded" (429 Error)
*   **Cause**: Gemini Free Tier limits.
*   **Fix**:
    *   Wait for a minute and retry.
    *   Switch to a paid plan or cycle API keys.

### 4. Audio format errors
*   **Cause**: Twilio sends OGG/OPUS, system expects WAV.
*   **Fix**:
    *   The `audio_processor.py` handles this conversion. Ensure `pydub` and `ffmpeg` are correctly set up.

## Logs
Check `logs/app.log` for detailed error messages.
