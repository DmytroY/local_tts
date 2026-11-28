import wave
from piper import PiperVoice

voice = PiperVoice.load("voices\cs_CZ-jirka-medium.onnx")
with wave.open("test.wav", "wb") as wav_file:
    voice.synthesize_wav("Ahoj!", wav_file)
