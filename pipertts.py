import wave
from piper.voice import PiperVoice

model_path = "model.onnx"
voice = PiperVoice.load(model_path)

text = "Dobrý den, model Jirka nyní běží lokálně na vašem procesoru."

with wave.open("jirka_test.wav", "wb") as wav_file:
    voice.synthesize(text, wav_file)

print("Hotovo! Soubor jirka_test.wav byl vytvořen.")
