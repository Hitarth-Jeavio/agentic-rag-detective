import re
import os

from elevenlabs import ElevenLabs
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

DETECTIVE_VOICES: dict[str, str] = {
    "rookie":    "TX3LPaxmHKxFdv7VOQHJ",  # Liam — young male (Karan Bose)
    "detective": "onwK4e9ZLuTAKqWW03F9",  # Daniel — measured British male (Aryan Sharma)
    "visioned":  "Xb7hH8MSUJpSbSDYk0k2",  # Alice — British female (Priya Menon)
}

_VERDICT_KEYWORDS = frozenset({
    "conclude", "therefore", "arrest", "perpetrator",
    "suspect", "guilty", "innocent", "culprit", "primary suspect",
})

router = APIRouter()


def extract_spoken_verdict(text: str) -> str:
    """Return the spoken verdict line from full markdown verdict text."""
    # Strip common markdown
    clean = re.sub(r'#{1,6}\s+', '', text)
    clean = re.sub(r'\*{1,3}([^*\n]+)\*{1,3}', r'\1', clean)
    clean = re.sub(r'`[^`]*`', '', clean)
    clean = re.sub(r'^[-*+]\s+', '', clean, flags=re.MULTILINE)
    clean = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', clean)
    clean = re.sub(r'\n{2,}', '\n', clean).strip()

    # Primary: "In conclusion: ..." on the same line (guaranteed by our prompts)
    m = re.search(r'(?i)in conclusion[:\s]+(.+)', clean)
    if m:
        return m.group(1).strip()[:300]

    # Secondary: "Conclusion:" section with content on the next line
    m = re.search(r'(?i)\bconclusion\b[:\s]*\n(.+)', clean)
    if m:
        return m.group(1).strip()[:300]

    # Tertiary: last sentence containing a verdict keyword
    sentences = [
        s.strip()
        for s in re.split(r'(?<=[.!?])\s+', clean)
        if len(s.strip()) > 20
    ]
    if not sentences:
        return clean[:300]

    for idx, sentence in reversed(list(enumerate(sentences))):
        if any(kw in sentence.lower() for kw in _VERDICT_KEYWORDS):
            excerpt = ' '.join(sentences[idx: idx + 2])
            return excerpt[:300]

    # Final fallback: last two sentences
    return ' '.join(sentences[-2:])[:300]


class SpeakRequest(BaseModel):
    verdict_text: str


@router.post("/{detective}/speak")
async def speak_verdict(detective: str, body: SpeakRequest):
    if detective not in DETECTIVE_VOICES:
        raise HTTPException(status_code=404, detail=f"Unknown detective: {detective}")

    api_key = os.getenv("ELEVENLABS_API_KEY")
    if not api_key:
        raise HTTPException(status_code=503, detail="ELEVENLABS_API_KEY not configured")

    spoken_text = extract_spoken_verdict(body.verdict_text)
    client = ElevenLabs(api_key=api_key)

    def _audio_chunks():
        audio_stream = client.text_to_speech.stream(
            voice_id=DETECTIVE_VOICES[detective],
            text=spoken_text,
            model_id="eleven_flash_v2_5",
            output_format="mp3_44100_128",
        )
        for chunk in audio_stream:
            if chunk:
                yield chunk

    return StreamingResponse(
        _audio_chunks(),
        media_type="audio/mpeg",
        headers={"Cache-Control": "no-cache"},
    )
