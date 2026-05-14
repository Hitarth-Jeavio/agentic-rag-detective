import pytest
from api.tts import extract_spoken_verdict


def test_extracts_in_conclusion_inline():
    """Primary case: detective prompt guarantees this exact format."""
    text = (
        "After reviewing all evidence, Arun Singh was ruled out.\n\n"
        "In conclusion: Meera Joshi is responsible because she had prior contact with the Antwerp buyer."
    )
    result = extract_spoken_verdict(text)
    assert "Meera Joshi" in result
    assert len(result) <= 300


def test_extracts_conclusion_section_on_next_line():
    """Fallback: LLM puts content on the line after 'Conclusion:'."""
    text = (
        "## Analysis\n\nThe evidence points to several suspects.\n\n"
        "**Conclusion:**\nI conclude that Meera Joshi is the perpetrator. "
        "She had access to Room 5."
    )
    result = extract_spoken_verdict(text)
    assert "Meera Joshi" in result
    assert len(result) <= 300


def test_falls_back_to_verdict_keyword_sentence():
    text = (
        "Arun Singh was present at the gallery. "
        "The badge logs show multiple entries. "
        "Therefore I arrest Ravi Mehta for the theft."
    )
    result = extract_spoken_verdict(text)
    assert "Ravi Mehta" in result


def test_falls_back_to_last_two_sentences():
    text = (
        "The gallery had many visitors. "
        "Security was lax that evening. "
        "Nothing stood out. "
        "The painting was extremely valuable."
    )
    result = extract_spoken_verdict(text)
    assert "The painting was extremely valuable." in result
    assert len(result) <= 300


def test_strips_markdown_bold_and_headings():
    text = "In conclusion: **Meera Joshi** is responsible because *she had key access*."
    result = extract_spoken_verdict(text)
    assert "**" not in result
    assert "*" not in result


def test_strips_bullet_points():
    text = "- Suspect A was here.\n- Suspect B fled.\nIn conclusion: Suspect B is guilty because she fled."
    result = extract_spoken_verdict(text)
    assert not result.strip().startswith("-")


def test_caps_at_300_chars():
    long_sentence = "I conclude that the suspect is guilty of the crime and should be arrested. "
    text = long_sentence * 10
    result = extract_spoken_verdict(text)
    assert len(result) <= 300


def test_handles_empty_text():
    result = extract_spoken_verdict("")
    assert isinstance(result, str)


def test_tertiary_picks_last_matching_sentence():
    """reversed()+enumerate() must return the LAST keyword sentence, not the first."""
    text = (
        "The suspect is unknown. "          # first match — should NOT be chosen
        "More analysis was needed. "
        "The suspect is Meera Joshi."        # last match — should be chosen
    )
    result = extract_spoken_verdict(text)
    assert "Meera Joshi" in result


# --- Endpoint tests (use a minimal app to avoid ChromaDB startup) ---

from unittest.mock import patch, MagicMock
from fastapi import FastAPI
from fastapi.testclient import TestClient


def _make_test_client() -> TestClient:
    from api.tts import router as tts_router
    app = FastAPI()
    app.include_router(tts_router, prefix="/api")
    return TestClient(app)


def test_speak_unknown_detective():
    tc = _make_test_client()
    response = tc.post("/api/unknown/speak", json={"verdict_text": "test verdict"})
    assert response.status_code == 404


def test_speak_missing_api_key(monkeypatch):
    monkeypatch.delenv("ELEVENLABS_API_KEY", raising=False)
    tc = _make_test_client()
    response = tc.post("/api/rookie/speak", json={"verdict_text": "test verdict"})
    assert response.status_code == 503


def test_speak_returns_audio_stream(monkeypatch):
    monkeypatch.setenv("ELEVENLABS_API_KEY", "test-key")
    mock_el = MagicMock()
    mock_el.text_to_speech.stream.return_value = iter([b"chunk1", b"chunk2"])
    with patch("api.tts.ElevenLabs", return_value=mock_el):
        tc = _make_test_client()
        response = tc.post(
            "/api/detective/speak",
            json={"verdict_text": "In conclusion: Meera Joshi is responsible because she had key access."},
        )
    assert response.status_code == 200
    assert "audio/mpeg" in response.headers["content-type"]
    assert response.content == b"chunk1chunk2"


def test_speak_uses_correct_voice_for_each_detective(monkeypatch):
    monkeypatch.setenv("ELEVENLABS_API_KEY", "test-key")
    expected = {
        "rookie":    "bIHbv24MWmeRgasZH58o",
        "detective": "JBFqnCBsd6RMkjVDRZzb",
        "visioned":  "Xb7hH8MSUJpSbSDYk0k2",
    }
    for detective, voice_id in expected.items():
        mock_el = MagicMock()
        mock_el.text_to_speech.stream.return_value = iter([b"audio"])
        with patch("api.tts.ElevenLabs", return_value=mock_el):
            tc = _make_test_client()
            tc.post(f"/api/{detective}/speak", json={"verdict_text": "In conclusion: X is responsible because Y."})
        call_kwargs = mock_el.text_to_speech.stream.call_args.kwargs
        assert call_kwargs["voice_id"] == voice_id, f"Wrong voice for {detective}: got {call_kwargs['voice_id']}"
