from typing import Union
import numpy as np
import cv2
from PIL import Image
from pathlib import Path
from rapidocr import EngineType, ModelType, OCRVersion, RapidOCR
from app.config import AppConfig
from app.paths import resolve_path


class OCREngine:

  def __init__(self, config: AppConfig, warmup: bool = True):
    self.config = config

    det_path = resolve_path(self.config.ocr_det_model)
    cls_path = resolve_path(self.config.ocr_cls_model)
    rec_path = resolve_path(self.config.ocr_rec_model)

    for path in (det_path, cls_path, rec_path):
      if not Path(path).exists():
        raise FileNotFoundError(f"Missing local OCR model: {path}")

    self.engine = RapidOCR(
        params={
            "Det.engine_type": EngineType.ONNXRUNTIME,
            "Det.model_path": det_path,
            "Cls.engine_type": EngineType.ONNXRUNTIME,
            "Cls.model_path": cls_path,
            "Rec.engine_type": EngineType.ONNXRUNTIME,
            "Rec.lang_type": self.config.ocr_lang,
            "Rec.model_type": ModelType.MOBILE,
            "Rec.ocr_version": OCRVersion.PPOCRV5,
            "Rec.model_path": rec_path,
        }
    )

    # warmup = True forses load models on programm startup.
    # warmup = False causes load model only on first call of extract_text()
    if warmup:
      self.warmup()

  # def warmup(self) -> None:
  #   """Load OCR models and warm up ONNX Runtime sessions at startup."""
  #   dummy_img = np.full((64, 128, 3), 255, dtype=np.uint8)
  #   self.engine(dummy_img)

  def warmup(self) -> None:
    """Load det, cls, and rec models at startup using a synthetic text image."""
    dummy_img = np.full((100, 300, 3), 255, dtype=np.uint8)
    cv2.putText(
        dummy_img,
        "warmup",
        (20, 65),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.5,
        (0, 0, 0),
        3,
    )
    self.engine(dummy_img)

  def extract_text(
      self,
      image_source: Union[str, Image.Image],
      margin: int = 40,
      border_color: tuple[int, int, int] = (255, 255, 255)  
  ) -> str:
    # Convert PIL Image to RGB numpy array if passed from ScreenSnipper
    if isinstance(image_source, Image.Image):
      img_input = np.array(image_source.convert("RGB"))
    else:
      # img_input = image_source
      with Image.open(image_source) as pil_img:
        img_input = np.array(pil_img.convert("RGB"))

    # image of one word with tide padding has problem to OCR to solve lets add some emty space around
    if margin > 0 and img_input.size > 0:
      img_input = cv2.copyMakeBorder(
          img_input,
          margin,
          margin,
          margin,
          margin,
          cv2.BORDER_CONSTANT,
          value=border_color,
      )

    result = self.engine(img_input)
    if not result or not result.txts:
      return ""

    raw_text = " ".join(result.txts)
    cleaned_text = raw_text.replace("- ", "")
    return cleaned_text.strip()
