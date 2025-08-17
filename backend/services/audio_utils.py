import pyttsx3
from io import BytesIO
import tempfile

class TextToSpeech:
    def __init__(self, rate: int = 150):
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", rate)

    def text_to_speech(self, text: str) -> BytesIO:
        if not text.strip():
            raise ValueError("Text cannot be empty for TTS.")

        tmp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
        self.engine.save_to_file(text, tmp_file.name)
        self.engine.runAndWait()

        with open(tmp_file.name, "rb") as f:
            audio_bytes = BytesIO(f.read())

        audio_bytes.seek(0)
        return audio_bytes
