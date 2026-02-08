# AI Voice WhatsApp Helper 🤖🎙️

![Python Version](https://img.shields.io/badge/python-3.12-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-009688.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-production--ready-brightgreen)

A powerful WhatsApp bot that combines **Google Gemini** (LLM), **Twilio** (Messaging), and **Serper** (Web Search) to provide intelligent text and voice responses. Send a voice message, and it replies with a voice message!

---

## 🏗️ Architecture

```ascii
                                    +-------------------+
                                    |                   |
                                    |   WhatsApp User   |
                                    |                   |
                                    +--------+----------+
                                             |
                                     (Voice/Text Msg)
                                             |
                                             v
+-------------------+       +----------------------------------+
|                   |       |                                  |
|   Twilio API      +------>+   FastAPI Server (Ngrok Tunnel)  |
|                   |       |                                  |
+---------+---------+       +----------------+-----------------+
          ^                                  |
          |                           (Async Processing)
          |                                  |
          |       +--------------------------+-------------------------+
          |       |                          |                         |
(Voice/Text Response)        v                          v                         v
          |     +----------------+   +-------------------+   +------------------+
          |     |                |   |                   |   |                  |
          +-----+  Google Gemini |   |   Serper API      |   |   gTTS Engine    |
                |  (LLM & STT)   |   |   (Web Search)    |   |   (TTS)          |
                |                |   |                   |   |                  |
                +----------------+   +-------------------+   +------------------+
```

## ✨ Features

- **Voice-to-Voice Interaction**: Send a voice note, get a spoken response.
- **Intelligent Text Chat**: Powered by Google Gemini 1.5/2.0 Flash.
- **Real-time Web Search**: Fetches latest info using Serper API when needed.
- **Media Handling**: Automatically converts OGG/OPUS audio to WAV for processing.
- **Asynchronous Processing**: Handles long-running tasks in the background to avoid timeouts.
- **Robust Error Handling**: Graceful fallbacks and comprehensive logging.

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- FFmpeg installed and added to system PATH.
- Ngrok account (for local tunneling).
- API Keys:
  - Google Gemini API
  - Twilio Account SID & Auth Token
  - Serper API Key

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/syedmusadiqhussain/AI-Voice-WhatsApp-Helper.git
   cd AI-Voice-WhatsApp-Helper
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment**
   Copy `.env.example` to `.env` and fill in your credentials:
   ```bash
   cp .env.example .env
   ```

### Running the Application

1. **Start the FastAPI server**
   ```bash
   uvicorn app:app --reload --port 8000
   ```

2. **Start Ngrok Tunnel**
   ```bash
   ngrok http 8000
   ```

3. **Configure Twilio**
   - Go to your Twilio Console > WhatsApp Sandbox.
   - Set the "When a message comes in" URL to: `https://<your-ngrok-url>/whatsapp`

## 📁 Project Structure

```
AI-Voice-WhatsApp-Helper/
├── app.py                  # Main application entry point
├── config/                 # Configuration settings
├── services/               # Core business logic
│   ├── audio_processor.py  # Audio conversion (OGG -> WAV)
│   ├── llm_service.py      # Gemini integration
│   ├── search_service.py   # Web search integration
│   ├── transcription.py    # Speech-to-Text
│   ├── tts_service.py      # Text-to-Speech
│   ├── twilio_service.py   # Twilio messaging
│   └── validator.py        # System health checks
├── utils/                  # Helper utilities
│   ├── logger.py           # Logging configuration
│   └── helpers.py          # General helpers
├── static/                 # Static assets (audio files)
├── docs/                   # Documentation
└── .github/                # GitHub workflows
```

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Syed Musadiq Hussain**
- GitHub: [@syedmusadiqhussain](https://github.com/syedmusadiqhussain)

---
*Built with ❤️ using FastAPI and Google Gemini.*
