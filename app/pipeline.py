# app/pipeline.py
from typing import Callable, Optional
from app.ocr_engine import OCREngine
from app.tts_engine import TTSEngine


class ReadAloudPipeline:

  def __init__(self, ocr: OCREngine, tts: TTSEngine):
    self.ocr = ocr
    self.tts = tts

  def process_image(
      self,
      image_path: str,
      on_text_ready: Optional[Callable[[str], None]] = None,
  ) -> str:
    text = self.ocr.extract_text(image_path)
    if not text:
      text = "V obrázku nebyl nalezen žádný text."

    if on_text_ready:
      on_text_ready(text)

    self.tts.speak(text)
    return text
