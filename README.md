# 🎙️ AI Voice Agent – 30 Days of AI Voice Agents Challenge

## 📌 Overview
This project is part of my journey through the **30 Days of AI Voice Agents Challenge** – a hands-on learning experience where I built and refined an **AI-powered voice assistant capable of listening, processing, and speaking back in natural**, human-like voices.

The main objectives were to:
- Integrate **Speech-to-Text (STT)** for understanding user input.
- Implement **Text-to-Speech (TTS)** for generating natural voice responses.
- Create a **responsive and intuitive web interface**.
- Improve the project iteratively with **continuous enhancements** rather than starting over daily.

By **Day 13**, the project evolved into a **stable, feature-rich voice agent platform**.

---

## 🚀 Features
- **🎤 Real-time Speech-to-Text (STT)** – Converts spoken words into text instantly using **AssemblyAI** or **Whisper API**.
- **🗣️ Natural Text-to-Speech (TTS)** – Generates lifelike audio responses using **ElevenLabs** or **Murf API**.
- **🌐 Modern Web UI** – Flask templates + responsive CSS + JavaScript for smooth interactions.
- **📁 Audio Upload Support** – Process pre-recorded audio files.
- **⚙️ Environment Configurable** – `.env` file support for API keys and settings.
- **🔄 Iterative Development** – Single main codebase with progressive improvements.

---

## 🛠️ Tech Stack
**Frontend**
- HTML5, CSS3, JavaScript
- Web Audio API (for recording/playback)

**Backend**
- Python 3.x
- Flask (Web Framework)
- Flask-SocketIO / WebSockets (for real-time communication)

**APIs & AI Services**
- [AssemblyAI](https://www.assemblyai.com/) – Speech-to-Text
- [OpenAI Whisper](https://openai.com/research/whisper) – Alternative STT
- [ElevenLabs](https://elevenlabs.io/) – Text-to-Speech
- [Murf API](https://murf.ai/) – Alternative TTS

**Utilities**
- `python-dotenv` – Environment variable management
- `requests` / `httpx` – API calls

---

## 🏗️ Architecture
🎤 User Speech
↓ (Captured via Web Audio API in Browser)
🌐 Frontend (HTML + JavaScript)
↓ (Audio Recording & Streaming via WebSockets / HTTP Upload)
🖥️ Flask Backend (Python)
↓ Sends audio to STT API (AssemblyAI / Whisper)
📜 STT API → Returns Text
↓ (Text Processing & Formatting)
🔊 TTS API (ElevenLabs / Murf)
↓ Returns Audio Response
🌐 Backend sends Audio to Frontend
↓ Plays via HTML5 Audio API
👂 User Hears Response

## 📂 Project Structure
voicebot_project/ # Root directory of the AI Voice Agent
│
├── static/ # Frontend static files
│ ├── css/ # Stylesheets
│ │ └── style.css
│ ├── js/ # JavaScript files
│ │ └── main.js
│ ├── images/ # UI images/icons
│ └── audio/ # Saved audio samples (optional)
│
├── templates/ # HTML templates for Flask
│ └── index.html # Main web interface
│
├── uploads/ # Uploaded audio recordings
│
├── app.py # Main Flask app (UI & API endpoints)
├── server.py # WebSocket server for real-time streaming
├── requirements.txt # Python dependencies
├── .env # Environment variables (not pushed to Git)
├── .gitignore # Git ignore rules
└── README.md # Project documentation

## ⚙️ Installation & Setup

1️⃣ Clone the Repository
git clone https://github.com/yourusername/ai-voice-agent.git
cd ai-voice-agent/voicebot_project

2️⃣ Install Python & pip
python --version
pip --version

3️⃣ Create Virtual Environment (Recommended)
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate

4️⃣ Install Dependencies
pip install -r requirements.txt

5️⃣ Set Up Environment Variables
Using .env File (Recommended)
Create a .env file in the root folder:
    ASSEMBLYAI_API_KEY=your_assemblyai_api_key
    ELEVENLABS_API_KEY=your_elevenlabs_api_key
    MURF_API_KEY=your_optional_murf_api_key
    FLASK_ENV=development

▶️ Running the Application
    python app.py

🛑 Stopping the Servers
    CTRL + C
