# AI-Based Text-to-Speech Conversion System (Python)

## Overview

This project is a minimal implementation of your AI-based Text-to-Speech (TTS) system using Python. It has:

- FastAPI backend exposing a `/tts` endpoint
- Offline TTS engine using `pyttsx3`
- Simple web UI (HTML/JS/CSS) to enter text, set basic parameters, and play/download audio

The structure is ready to be extended with deep learning TTS models (Tacotron2, VITS, etc.).

## Project Structure

- `main.py` – FastAPI backend
- `requirements.txt` – Python dependencies
- `static/index.html` – Web UI
- `static/script.js` – Frontend logic
- `static/styles.css` – UI styling

## Setup (Windows)

1. Create and activate a virtual environment (recommended):

```bash
python -m venv .venv
.venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the backend server (which also serves the login page and frontend UI):

```bash
python main.py
```

The app will be available at: `http://127.0.0.1:8000`

## Login and Open the Web UI

1. In your browser, go to: `http://127.0.0.1:8000/`
2. You will see a **Login** page. Use one of the demo accounts:
   - `admin` / `admin123`
   - `user1` / `password1`
   - `user2` / `password2`
3. After successful login you will be redirected to the main TTS app at `/app`.

The pages and all static files (CSS, JS) are served directly from the FastAPI backend, so you do not need to open files manually from the filesystem.

## Next Steps / Extensions

- Integrate advanced TTS models (Tacotron2, WaveGlow, VITS, FastSpeech2)
- Add multilingual support (English, Hindi, Kannada, etc.)
- Add user accounts and database (SQLite/MySQL) for saving history and audio files
- Build a React-based frontend for richer UI and state management
