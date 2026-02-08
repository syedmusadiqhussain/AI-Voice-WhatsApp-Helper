from pydantic import BaseModel

class HealthCheck(BaseModel):
    status: str = "ok"
    version: str = "1.0.0"

class WhatsAppPayload(BaseModel):
    From: str
    Body: str | None = None
    MediaUrl0: str | None = None
    # Add other Twilio fields as needed
