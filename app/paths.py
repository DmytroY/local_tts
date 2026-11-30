from pathlib import Path
import sys

def get_base_dir() -> Path:
  """Returns the app root folder in dev mode or PyInstaller's bundle folder."""
  if getattr(sys, "frozen", False):
    # return Path(sys._MEIPASS)
    return Path(sys.executable).resolve().parent
  return Path(__file__).resolve().parent.parent

def resolve_path(relative_path: str) -> str:
  return str(get_base_dir() / relative_path)

def get_log_path() -> Path:
  return get_base_dir() / "local_tts.log"

def write_crash_log(exc: BaseException) -> Path:
  import traceback

  log_path = get_log_path()
  with open(log_path, "a", encoding="utf-8") as f:
    f.write(f"\n=== {datetime.now().isoformat()} ===\n")
    traceback.print_exception(type(exc), exc, exc.__traceback__, file=f)
  return log_path