from backend.services.audio_utils import TextToSpeech

def test_tts_output():
    tts = TextToSpeech()
    audio_bytes = tts.text_to_speech("Hello world")
    assert audio_bytes is not None
    assert audio_bytes.getbuffer().nbytes > 0
