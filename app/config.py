from dataclasses import asdict, dataclass
import json
from pathlib import Path


@dataclass
class AppConfig:
  # Local OCR Models
  ocr_lang: str = "latin"
  ocr_det_model: str = "models/PP-OCRv6_det_small.onnx"
  ocr_cls_model: str = "models/ch_ppocr_mobile_v2.0_cls_mobile.onnx"
  ocr_rec_model: str = "models/latin_PP-OCRv5_rec_mobile.onnx"

  # Local TTS Model initial settings
  voice_model: str = "voices/cs_CZ-kasandra-medium.onnx"
  volume: float = 1.0
  length_scale: float = 1.7  # Speed (higher = slower)
  noise_scale: float = 0.0  # 0.0 - most deterministic, over 1.0 can be unstable
  noise_w_scale: float = 1.0  # 0.0 - most deterministic, over 1.0 can be unstable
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
  