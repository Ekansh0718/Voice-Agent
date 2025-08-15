import os
import time
import google.generativeai as genai

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

def transcribe_with_gemini(path: str, mime: str = "audio/webm") -> str | None:
    if not GEMINI_API_KEY:
        print("[STT] Gemini API key not available.")
        return None
    try:
        gfile = genai.upload_file(path=path, mime_type=mime)
        for _ in range(30):
            if gfile.state.name == "ACTIVE":
                break
            if gfile.state.name == "FAILED":
                raise RuntimeError("Gemini file processing failed.")
            time.sleep(1)
            gfile = genai.get_file(gfile.name)

        if gfile.state.name != "ACTIVE":
            raise RuntimeError(f"Gemini file state: {gfile.state.name}")

        model = genai.GenerativeModel("models/gemini-1.5-flash")
        res = model.generate_content(["Transcribe this audio to plain text.", gfile])
        text = (res.text or "").strip()

        try:
            genai.delete_file(gfile.name)
        except Exception as de:
            print(f"[STT] Cleanup warning: {de}")

        return text if text else None
    except Exception as e:
        print(f"[STT] Error: {e}")
        return None
