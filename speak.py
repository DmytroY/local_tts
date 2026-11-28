import numpy as np
import sounddevice as sd
from piper import PiperVoice, SynthesisConfig

voice = PiperVoice.load("voices/cs_CZ-kasandra-medium.onnx")
syn_config = SynthesisConfig(
    volume=1.0,  # 0.5 = half as loud
    length_scale=1.7,  # 2 = twice as slow
    noise_scale=0.0,  # more audio variation. 0 - deterministic, 1.0 - more variation
    noise_w_scale=2.0,  # more speaking variation
    normalize_audio=False, # use raw audio from voice
)

# Open an audio output stream matching the voice's sample rate
with sd.OutputStream(
    samplerate=voice.config.sample_rate,
    channels=1,
    dtype="int16",
) as stream:
    for chunk in voice.synthesize("Ahoj! Jak se máš?", syn_config=syn_config):
        # Convert raw int16 bytes into a numpy array and play immediately
        audio_data = np.frombuffer(chunk.audio_int16_bytes, dtype=np.int16)
        stream.write(audio_data)
