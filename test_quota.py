import google.generativeai as genai
import os
from dotenv import load_dotenv
import time

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

models_to_test = [
    "gemini-1.5-flash",
    "gemini-flash-latest",
    "gemini-pro",
    "gemini-pro-latest",
    "gemini-2.0-flash-001"
]

print("Testing models for quota/availability...")

for model_name in models_to_test:
    print(f"\nTesting: {model_name}")
    try:
        model = genai.GenerativeModel(model_name)
        response = model.generate_content("Hello, this is a test.")
        print(f"✅ SUCCESS: {model_name}")
        print(f"Response: {response.text}")
        break
    except Exception as e:
        print(f"❌ FAILED: {model_name}")
        print(f"Error: {e}")
        time.sleep(1)
