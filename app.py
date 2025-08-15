import os
import time
from dotenv import load_dotenv
from flask import Flask, request, jsonify, render_template, send_from_directory
from werkzeug.utils import secure_filename

# --- Load env ---
load_dotenv()

# Import services
from services.tts_service import tts_with_murf
from services.stt_service import transcribe_with_gemini
from services.llm_service import llm_reply

# --- Flask App ---
app = Flask(__name__, template_folder="templates")

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

FALLBACK_TEXT = "I'm having trouble connecting right now. Please try again in a moment."
chat_history_store = {}

@app.route('/uploads/<path:filename>')
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/agent/chat/<session_id>", methods=["POST"])
def agent_chat(session_id):
    if "audio" not in request.files:
        return jsonify({"error": "No audio file uploaded"}), 400

    file = request.files["audio"]
    if not file or file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    safe_name = secure_filename(f"{session_id}_input.webm")
    path = os.path.join(UPLOAD_FOLDER, safe_name)
    file.save(path)

    history = chat_history_store.setdefault(session_id, [])

    user_text = transcribe_with_gemini(path, mime="audio/webm")

    try:
        if os.path.exists(path):
            os.remove(path)
    except Exception:
        pass

    if not user_text:
        audio_url = tts_with_murf(FALLBACK_TEXT)
        history.append({"role": "user", "content": "[Audio message]"})
        history.append({"role": "assistant", "content": FALLBACK_TEXT})
        simplified = [{"role": m["role"], "content": m["content"]} for m in history]
        return jsonify({"history": simplified, "latest_audio_url": audio_url, "status": "stt_error"})

    history.append({"role": "user", "content": user_text})

    reply = llm_reply(history, user_text)
    if not reply:
        reply = FALLBACK_TEXT

    history.append({"role": "assistant", "content": reply})

    audio_url = tts_with_murf(reply)
    if not audio_url:
        audio_url = tts_with_murf(FALLBACK_TEXT)

    simplified = [{"role": m["role"], "content": m["content"]} for m in history]
    return jsonify({"history": simplified, "latest_audio_url": audio_url, "status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
