from pathlib import Path
import sys

def get_base_dir() -> Path:
  """Returns the app root folder in dev mode or PyInstaller's bundle folder."""
  if getattr(sys, "frozen", False):
    return Path(sys._MEIPASS)
  return Path(__file__).resolve().parent.parent


def resolve_path(relative_path: str) -> str:
  return str(get_base_dir() / relative_path)
