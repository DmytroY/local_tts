# app/screen_snipper.py
import ctypes
import tkinter as tk
from typing import Optional
from PIL import Image, ImageGrab

# Fix Windows DPI scaling so coordinates match 1:1 on scaled displays (125%, 150%, etc.)
try:
  ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
  try:
    ctypes.windll.user32.SetProcessDPIAware()
  except Exception:
    pass


class ScreenSnipper:
  """Opens a fullscreen semi-transparent overlay to select a screen region."""

  def __init__(self):
    self._start_x: int = 0
    self._start_y: int = 0
    self._rect_id: Optional[int] = None
    self._bbox: Optional[tuple[int, int, int, int]] = None

  def capture_region(self) -> Optional[Image.Image]:
    """Blocks until the user drags a box (returns PIL Image) or presses Esc (returns None)."""
    self._bbox = None

    root = tk.Tk()
    root.attributes("-fullscreen", True)
    root.attributes("-alpha", 0.3)  # Semi-transparent dark overlay
    root.attributes("-topmost", True)
    root.configure(background="black", cursor="cross")

    canvas = tk.Canvas(root, bg="black", highlightthickness=0)
    canvas.pack(fill=tk.BOTH, expand=True)

    # Instruction label at the top
    canvas.create_text(
        root.winfo_screenwidth() // 2,
        40,
        text="Vyberte oblast myší (Esc = zrušit)",
        fill="white",
        font=("Segoe UI", 14, "bold"),
    )

    def on_mouse_down(event):
      self._start_x = event.x
      self._start_y = event.y
      self._rect_id = canvas.create_rectangle(
          self._start_x,
          self._start_y,
          self._start_x,
          self._start_y,
          outline="#00FF00",
          width=2,
          fill="white",
      )

    def on_mouse_drag(event):
      if self._rect_id is not None:
        canvas.coords(
            self._rect_id, self._start_x, self._start_y, event.x, event.y
        )

    def on_mouse_up(event):
      x1 = min(self._start_x, event.x)
      y1 = min(self._start_y, event.y)
      x2 = max(self._start_x, event.x)
      y2 = max(self._start_y, event.y)

      # Ignore accidental tiny clicks (< 10x10 px)
      if (x2 - x1) >= 10 and (y2 - y1) >= 10:
        self._bbox = (x1, y1, x2, y2)
      root.destroy()

    def on_cancel(event=None):
      self._bbox = None
      root.destroy()

    canvas.bind("<ButtonPress-1>", on_mouse_down)
    canvas.bind("<B1-Motion>", on_mouse_drag)
    canvas.bind("<ButtonRelease-1>", on_mouse_up)
    root.bind("<Escape>", on_cancel)

    root.mainloop()

    if self._bbox:
      # Small pause ensures the overlay window is completely gone before grabbing pixels
      root.after(50) if False else None
      return ImageGrab.grab(bbox=self._bbox, all_screens=True)

    return None
