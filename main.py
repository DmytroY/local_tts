# main.py
import os
import threading

# Keep CPU threads optimal for a 2-core Pentium processor
os.environ["OMP_THREAD_LIMIT"] = "2"

from app.config import AppConfig
from app.ocr_engine import OCREngine
from app.tts_engine import TTSEngine
from app.pipeline import ReadAloudPipeline
from app.hotkey import HotkeyController

HOTKEY = "<ctrl>+<alt>+s"

def run_snip(pipeline: ReadAloudPipeline) -> None:
  print("\nSelect a region on your screen (press Esc to cancel)...")
  pipeline.process_screen_snip(
      on_text_ready=lambda txt: print(f"\n[OCR Text]:\n{txt}\n")
  )
  print(f"Ready. Press {HOTKEY} to snip again (Ctrl+C in console to exit).")

def main():
  config = AppConfig.load()
  config.save()  # Creates settings.json on first run

  print("Loading OCR and TTS engines...")
  ocr = OCREngine(config)
  tts = TTSEngine(config)
  pipeline = ReadAloudPipeline(ocr, tts)
  
  # print("Select a region on your screen (press Esc to cancel)...")
  # pipeline.process_screen_snip(
  #     on_text_ready=lambda txt: print(f"\n[OCR Text]:\n{txt}\n")
  # )

  stop_event = threading.Event()
  controller = HotkeyController(
      hotkey_spec=HOTKEY,
      on_trigger=lambda: run_snip(pipeline),
      on_busy=lambda: print("Already processing a snip. Please wait..."),
  )

  controller.start()
  print(f"Ready! Press {HOTKEY} to select a screen region (Ctrl+C to quit).")

  try:
    while not stop_event.is_set():
      stop_event.wait(0.5)
  except KeyboardInterrupt:
    print("\nExiting...")
  finally:
    controller.stop()


if __name__ == "__main__":
  main()
