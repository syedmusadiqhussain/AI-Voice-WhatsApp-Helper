# Setup Guide

## Prerequisites

1.  **Python 3.11+**: Ensure Python is installed.
2.  **Ngrok**: Required for exposing your local server to Twilio.
3.  **Twilio Account**: For WhatsApp API.
4.  **Google Gemini API Key**: For AI processing.
5.  **Serper API Key**: For Google Search capabilities.

## Step-by-Step Installation

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/syedmusadiqhussain/AI-Voice-WhatsApp-Helper.git
    cd AI-Voice-WhatsApp-Helper
    ```

2.  **Create Virtual Environment**
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Linux/Mac
    source venv/bin/activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment Variables**
    *   Copy `.env.example` to `.env`.
    *   Fill in your API keys (see `API_KEYS.md`).

5.  **Run the Application**
    ```bash
    python app.py
    ```

6.  **Expose Localhost via Ngrok**
    ```bash
    ngrok http 8000
    ```

7.  **Configure Twilio Webhook**
    *   Go to Twilio Console > Messaging > Settings > WhatsApp Sandbox Settings.
    *   Set "When a message comes in" to your Ngrok URL + `/whatsapp` (e.g., `https://your-url.ngrok-free.app/whatsapp`).
    *   Set method to `POST`.

## Verification

Send a WhatsApp message "Hello" to your Sandbox number. You should receive a reply.
