# app_config.py
import os
from dotenv import load_dotenv

load_dotenv()

UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER", "uploads")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
MURF_API_KEY = os.getenv("MURF_API_KEY", "")
MURF_VOICE_ID = os.getenv("MURF_VOICE_ID", "en-US-natalie")
MURF_STYLE = os.getenv("MURF_STYLE", "conversational")
FLASK_DEBUG = os.getenv("FLASK_DEBUG", "True").lower() in ("1", "true", "yes")
PORT = int(os.getenv("PORT", 5000))
