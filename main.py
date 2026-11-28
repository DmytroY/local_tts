# main.py
import os

# Keep CPU threads optimal for a 2-core Pentium processor
os.environ["OMP_THREAD_LIMIT"] = "2"

from app.config import AppConfig
from app.ocr_engine import OCREngine
from app.pipeline import ReadAloudPipeline
from app.tts_engine import TTSEngine


def main():
  config = AppConfig.load()
  config.save()  # Creates settings.json on first run

  print("Loading OCR and TTS engines...")
  ocr = OCREngine(config)
  tts = TTSEngine(config)
  pipeline = ReadAloudPipeline(ocr, tts)

  pipeline.process_image(
      "photo.jpg",
      on_text_ready=lambda txt: print(f"\n[OCR Text]:\n{txt}\n"),
  )


if __name__ == "__main__":
  main()
