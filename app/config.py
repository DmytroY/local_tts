from dataclasses import asdict, dataclass
import json
from pathlib import Path


@dataclass
class AppConfig:
  # OCR Settings
  ocr_lang: str = "latin"

  # TTS Settings (directly maps to your Piper SynthesisConfig)
  voice_model: str = "voices/cs_CZ-kasandra-medium.onnx"
  volume: float = 1.0
  length_scale: float = 1.7  # Speed (higher = slower)
  noise_scale: float = 0.0
  noise_w_scale: float = 1.0
  normalize_audio: bool = False

  def save(self, filepath: str = "settings.json") -> None:
    with open(filepath, "w", encoding="utf-8") as f:
      json.dump(asdict(self), f, indent=4, ensure_ascii=False)

  @classmethod
  def load(cls, filepath: str = "settings.json") -> "AppConfig":
    path = Path(filepath)
    if path.exists():
      with open(path, "r", encoding="utf-8") as f:
        return cls(**json.load(f))
    return cls()
  