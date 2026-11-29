# app/hotkey.py
import threading
from typing import Callable

from pynput import keyboard


class HotkeyController:
  """Listens for a global hotkey and runs a callback without overlapping runs."""

  def __init__(
      self,
      hotkey_spec: str,
      on_trigger: Callable[[], None],
      on_busy: Callable[[], None] | None = None,
  ) -> None:
    self.hotkey_spec = hotkey_spec
    self._on_trigger = on_trigger
    self._on_busy = on_busy
    self._busy_lock = threading.Lock()
    self._hotkey = keyboard.HotKey(
        keyboard.HotKey.parse(hotkey_spec),
        self._handle_trigger,
    )
    self._listener = keyboard.Listener(
        on_press=self._for_canonical(self._hotkey.press),
        on_release=self._for_canonical(self._on_release),
    )

  def _for_canonical(
      self, handler: Callable[[keyboard.Key | keyboard.KeyCode], None]
  ) -> Callable[[keyboard.Key | keyboard.KeyCode], None]:
    def wrapper(key: keyboard.Key | keyboard.KeyCode) -> None:
      canonical_key = self._listener.canonical(key)
      handler(canonical_key)

    return wrapper

  def _reset_state(self) -> None:
    # Clear held keys so missed key-up events during a screen snip don't stick
    self._hotkey._state.clear()

  def _on_release(self, key: keyboard.Key | keyboard.KeyCode) -> None:
    self._hotkey.release(key)
    # If the user releases Ctrl or Alt, reset any leftover combo state
    if key in (
        keyboard.Key.ctrl,
        keyboard.Key.ctrl_l,
        keyboard.Key.ctrl_r,
        keyboard.Key.alt,
        keyboard.Key.alt_l,
        keyboard.Key.alt_r,
        keyboard.Key.alt_gr,
    ):
      self._reset_state()

  def _handle_trigger(self) -> None:
    # Clear state immediately on trigger so keys held into the snip overlay don't linger
    self._reset_state()
    if not self._busy_lock.acquire(blocking=False):
      if self._on_busy:
        self._on_busy()
      return
    try:
      self._on_trigger()
    finally:
      self._busy_lock.release()
      self._reset_state()

  def start(self) -> None:
    self._listener.start()

  def stop(self) -> None:
    self._listener.stop()