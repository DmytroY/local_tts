# app/pipeline.py
from typing import Callable, Optional
from app.ocr_engine import OCREngine
from app.tts_engine import TTSEngine
from app.screen_snipper import ScreenSnipper


class ReadAloudPipeline:

  def __init__(self, ocr: OCREngine, tts: TTSEngine):
    self.ocr = ocr
    self.tts = tts
    self.snipper = ScreenSnipper()

  def process_image(
      self,
      image_source,
      on_text_ready: Optional[Callable[[str], None]] = None,
  ) -> str:
    text = self.ocr.extract_text(image_source)
    if not text:
      text = "Ve vybrané oblasti nebyl nalezen žádný text."

    if on_text_ready:
      on_text_ready(text)

    self.tts.speak(text)
    return text

  def process_screen_snip(
        self,
        on_text_ready: Optional[Callable[[str], None]] = None,
    ) -> Optional[str]:
      cropped_img = self.snipper.capture_region()
      if cropped_img is None:
        return None  # User pressed Esc or selection was too small

      return self.process_image(cropped_img, on_text_ready=on_text_ready)