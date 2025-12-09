from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from starlette.background import BackgroundTask
import pyttsx3
from gtts import gTTS
import tempfile
import os
from typing import Optional

LANGUAGE_MAP = {
    "en": "en",
    "hi": "hi",
    "kn": "kn",
}

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")


class TtsRequest(BaseModel):
    text: str
    language: Optional[str] = "en"
    rate: Optional[int] = 180
    volume: Optional[float] = 1.0
    voice_gender: Optional[str] = "default"


class LoginRequest(BaseModel):
    username: str
    password: str


USERS = {
    "admin": "admin123",
    "user1": "password1",
    "user2": "password2",
}


@app.post("/tts")
async def synthesize_speech(payload: TtsRequest):
    if not payload.text.strip():
        return {"error": "Text is required"}
    target_lang = LANGUAGE_MAP.get(payload.language or "en", "en")

    # Use offline pyttsx3 for English; use gTTS (online) for Hindi/Kannada.
    if target_lang == "en":
        engine = pyttsx3.init()

        rate = max(100, min(300, payload.rate or 180))
        engine.setProperty("rate", rate)

        volume = payload.volume if payload.volume is not None else 1.0
        volume = max(0.0, min(1.0, volume))
        engine.setProperty("volume", volume)

        voices = engine.getProperty("voices")
        selected_voice = None

        if payload.voice_gender == "female":
            for v in voices:
                if "female" in v.name.lower() or "zira" in v.name.lower():
                    selected_voice = v.id
                    break
        elif payload.voice_gender == "male":
            for v in voices:
                if "male" in v.name.lower() or "david" in v.name.lower():
                    selected_voice = v.id
                    break

        if selected_voice is None and voices:
            selected_voice = voices[0].id

        if selected_voice is not None:
            engine.setProperty("voice", selected_voice)

        fd, temp_path = tempfile.mkstemp(suffix=".wav")
        os.close(fd)

        engine.save_to_file(payload.text, temp_path)
        engine.runAndWait()

        return FileResponse(
            path=temp_path,
            media_type="audio/wav",
            filename="speech.wav",
            background=BackgroundTask(os.remove, temp_path),
        )
    else:
        # gTTS outputs MP3; we return it directly as audio/mpeg.
        fd, temp_path = tempfile.mkstemp(suffix=".mp3")
        os.close(fd)

        tts = gTTS(text=payload.text, lang=target_lang)
        tts.save(temp_path)

        return FileResponse(
            path=temp_path,
            media_type="audio/mpeg",
            filename="speech.mp3",
            background=BackgroundTask(os.remove, temp_path),
        )


@app.post("/login")
async def login(payload: LoginRequest):
    expected = USERS.get(payload.username)
    if expected is None or expected != payload.password:
        return {"success": False, "message": "Invalid username or password"}
    return {"success": True}


@app.get("/")
async def show_login_page():
    login_path = os.path.join("static", "login.html")
    return FileResponse(login_path)


@app.get("/app")
async def show_tts_app():
    index_path = os.path.join("static", "index.html")
    return FileResponse(index_path)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
