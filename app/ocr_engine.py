from rapidocr import EngineType, ModelType, OCRVersion, RapidOCR
from app.config import AppConfig


class OCREngine:

  def __init__(self, config: AppConfig):
    self.config = config
    self.engine = RapidOCR(
        params={
            "Rec.engine_type": EngineType.ONNXRUNTIME,
            "Rec.lang_type": self.config.ocr_lang,
            "Rec.model_type": ModelType.MOBILE,
            "Rec.ocr_version": OCRVersion.PPOCRV5,
        }
    )

  def extract_text(self, image_path: str) -> str:
    result = self.engine(image_path)
    if not result or not result.txts:
      return ""

    # Join lines into natural flowing text for Czech TTS
    raw_text = " ".join(result.txts)
    # Fix hyphenated words split across line breaks (e.g., "počí- tač" -> "počítač")
    cleaned_text = raw_text.replace("- ", "")
    return cleaned_text.strip()
