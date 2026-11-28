import threading
import numpy as np
from piper import PiperVoice, SynthesisConfig
import sounddevice as sd
from app.config import AppConfig
from app.paths import resolve_path


class TTSEngine:

  def __init__(self, config: AppConfig):
    self.config = config
    model_path = resolve_path(self.config.voice_model)
    self.voice = PiperVoice.load(model_path)
    self._stop_event = threading.Event()

  def _build_syn_config(self) -> SynthesisConfig:
    return SynthesisConfig(
        volume=self.config.volume,
        length_scale=self.config.length_scale,
        noise_scale=self.config.noise_scale,
        noise_w_scale=self.config.noise_w_scale,
        normalize_audio=self.config.normalize_audio,
    )

  def speak(self, text: str) -> None:
    if not text.strip():
      return

    self._stop_event.clear()
    syn_config = self._build_syn_config()

    with sd.OutputStream(
        samplerate=self.voice.config.sample_rate,
        channels=1,
        dtype="int16",
    ) as stream:
      for chunk in self.voice.synthesize(text, syn_config=syn_config):
        if self._stop_event.is_set():
          break
        audio_data = np.frombuffer(chunk.audio_int16_bytes, dtype=np.int16)
        stream.write(audio_data)

  def stop(self) -> None:
    """Call this from a UI button or hotkey to interrupt playback immediately."""
    self._stop_event.set()
