import os
import wave
import requests
from piper.voice import PiperVoice

model_name = "en_US-lessac-medium.onnx"
config_name = "en_US-lessac-medium.onnx.json"
base_url = "https://huggingface.co"

for filename in [model_name, config_name]:
    if not os.path.exists(filename):
        print(f"Downloading {filename}...")
        response = requests.get(f"{base_url}{filename}?download=true", allow_redirects=True)
        response.raise_for_status()
        with open(filename, "wb") as f:
            f.write(response.content)

voice = PiperVoice.load(model_name)
with wave.open("output_piper.wav", "wb") as wav_file:
    voice.synthesize("Piper is now working locally on Windows!", wav_file)

print("Done! Saved to output_piper.wav")
