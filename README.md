# Jarvis
Jarvis - A personal voice assistant built using python. 

# Jarvis Voice Assistant

Jarvis is a custom-built voice assistant developed in **Python 3.12**, featuring smart voice recognition, text-to-speech capabilities, web automation, and AI-powered query responses. The system runs within a dedicated virtual environment and integrates multiple productivity and entertainment functions through voice commands.

## Features

### Voice Activation
- Activated through the wake word **"Jarvis"**

### Web Navigation
- Opens popular websites via voice commands:
  - Google
  - YouTube
  - Facebook
  - Netflix

### News Headlines
- Fetches and reads out daily news headlines using **NewsAPI**

### Music Playback
- Plays songs on youtube by storing direct links for songs in a local **music library**.

### Smart Search and AI Integration
- Converts speech to text using `recognize_google()`
- Performs direct Google search operations through voice
- Uses **Google Gemini 2.5 Flash API** to provide concise, intelligent responses

### Text-to-Speech Engine
- Uses `pyttsx3` version **2.91** for offline TTS functionality

## Technology Stack

| Component | Library / Tool |
|----------|----------------|
| Programming Language | Python 3.12 |
| Voice Recognition | SpeechRecognition |
| Text-to-Speech | pyttsx3 v2.91 |
| AI Response Engine | Google Gemini 2.5 Flash API |
| News Headlines Source | NewsAPI |
| Browser Automation | Built-in automation commands |

## Installation and Setup

1. Clone the repository
   ```bash
   git clone https://github.com/<your-username>/<repo-name>.git
   cd <repo-name>

2. Create and activate the virtual environment
   ```bash
   python -m venv .venv
   .venv\Scripts\activate      # Windows
   source .venv/bin/activate   # Linux / Mac

3. Install dependencies
   ```bash
   pip install -r requirements.txt

4. Run the program
   ```bash
   python main.py

## Usage Notes

- Speak clearly into a laptop mic or wired earphones

- Bluetooth earphones may cause lag or improper audio recognition

- Ensure a stable internet connection for API-based operations

