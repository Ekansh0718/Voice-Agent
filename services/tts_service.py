import os
import time
import base64
import requests

MURF_API_KEY = os.environ.get("MURF_API_KEY", "")
MURF_VOICE_ID = os.environ.get("MURF_VOICE_ID", "en-US-natalie")
MURF_STYLE = os.environ.get("MURF_STYLE", "conversational")
UPLOAD_FOLDER = "uploads"

def tts_with_murf(text: str) -> str | None:
    """Generate TTS using Murf; save locally & return URL."""
    if not MURF_API_KEY:
        print("[TTS] No Murf API key.")
        return None
    try:
        resp = requests.post(
            "https://api.murf.ai/v1/speech/generate",
            headers={"Content-Type": "application/json", "api-key": MURF_API_KEY},
            json={
                "voiceId": MURF_VOICE_ID,
                "style": MURF_STYLE,
                "text": text[:3000],
                "format": "MP3"
            },
            timeout=45,
        )
        resp.raise_for_status()
        data = resp.json()

        audio_url = data.get("audioFile")
        audio_b64 = data.get("audio")

        if audio_url:
            return audio_url
        elif audio_b64:
            filename = f"tts_{int(time.time())}.mp3"
            filepath = os.path.join(UPLOAD_FOLDER, filename)
            with open(filepath, "wb") as f:
                f.write(base64.b64decode(audio_b64))
            return f"/uploads/{filename}"
        else:
            print("[TTS] No audio URL or base64 returned.")
            return None
    except Exception as e:
        print(f"[TTS] Murf error: {e}")
        return None
