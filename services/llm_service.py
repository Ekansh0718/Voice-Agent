import os
import google.generativeai as genai

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

def llm_reply(history: list[dict], user_text: str) -> str | None:
    if not GEMINI_API_KEY:
        print("[LLM] Gemini API key not available.")
        return None
    try:
        g_history = []
        for m in history:
            if m["role"] == "user":
                g_history.append({"role": "user", "parts": [m["content"]]})
            else:
                g_history.append({"role": "model", "parts": [m["content"]]})

        model = genai.GenerativeModel("models/gemini-1.5-flash")
        chat = model.start_chat(history=g_history)
        res = chat.send_message(user_text)
        text = (res.text or "").strip()
        return text if text else None
    except Exception as e:
        print(f"[LLM] Error: {e}")
        return None
