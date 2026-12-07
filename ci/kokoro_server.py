"""Minimal OpenAI-compatible /v1/audio/speech server backed by hexgrad/kokoro.

Used in CI so MoneyPrinterTurbo can generate voiceover without any API key.
WAV output is fine: MPT saves the response bytes and ffmpeg sniffs the content.
"""

import io
import re

import numpy as np
import soundfile as sf
from fastapi import FastAPI, Response
from pydantic import BaseModel

from kokoro import KPipeline

SAMPLE_RATE = 24000
_LANG_BY_PREFIX = {
    "a": "a",  # American English
    "b": "b",  # British English
    "e": "e",  # Spanish
    "f": "f",  # French
    "h": "h",  # Hindi
    "i": "i",  # Italian
    "j": "j",  # Japanese
    "p": "p",  # Portuguese
    "z": "z",  # Chinese
}

_pipelines = {}


def get_pipeline(voice: str) -> KPipeline:
    lang = _LANG_BY_PREFIX.get(voice[:1].lower(), "a")
    if lang not in _pipelines:
        _pipelines[lang] = KPipeline(lang_code=lang)
    return _pipelines[lang]


def _to_numpy(audio):
    # kokoro yields torch tensors for some inputs and numpy arrays for others.
    if hasattr(audio, "detach"):
        return audio.detach().cpu().numpy()
    return np.asarray(audio)


class SpeechRequest(BaseModel):
    model: str = "kokoro"
    input: str
    voice: str = "af_heart"
    speed: float = 1.0
    response_format: str = "mp3"


app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/v1/audio/voices")
def voices():
    return {
        "voices": [
            {"id": v}
            for v in [
                "af_heart", "af_bella", "af_nicole", "af_sarah",
                "am_adam", "am_michael", "bf_emma", "bf_isabella",
                "bm_george", "bm_lewis",
            ]
        ]
    }


@app.post("/v1/audio/speech")
def speech(req: SpeechRequest):
    text = re.sub(r"\s+", " ", req.input).strip()
    if not text:
        return Response(content=b"", status_code=400)
    speed = max(0.5, min(2.0, req.speed))
    pipeline = get_pipeline(req.voice)
    chunks = [_to_numpy(audio) for _, _, audio in pipeline(text, voice=req.voice, speed=speed)]
    if not chunks:
        return Response(content=b"", status_code=500)
    audio = np.concatenate(chunks) if len(chunks) > 1 else chunks[0]
    buf = io.BytesIO()
    sf.write(buf, audio, SAMPLE_RATE, format="WAV")
    return Response(content=buf.getvalue(), media_type="audio/wav")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8880)
