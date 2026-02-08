# API Keys Configuration

This project requires several API keys to function correctly.

## 1. Twilio API
*   **Sign up**: [Twilio Console](https://www.twilio.com/console)
*   **Get Credentials**:
    *   `TWILIO_ACCOUNT_SID`
    *   `TWILIO_AUTH_TOKEN`
    *   `TWILIO_WHATSAPP_NUMBER`: Your Sandbox number (e.g., `whatsapp:+14155238886`)

## 2. Google Gemini API
*   **Sign up**: [Google AI Studio](https://aistudio.google.com/)
*   **Get Key**: Create a new API key.
*   **Env Variable**: `GOOGLE_API_KEY`

## 3. Serper API (Google Search)
*   **Sign up**: [Serper.dev](https://serper.dev/)
*   **Get Key**: Create a free account and get your API key.
*   **Env Variable**: `SERPER_API_KEY`

## 4. OpenAI (Optional)
*   **Note**: This project currently defaults to Google Gemini for both transcription and intelligence. OpenAI keys are optional unless you switch the service.
