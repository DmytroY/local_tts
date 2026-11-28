# UI/UX Requirements Specification

**Project:** Cross-Platform TTS Assistant for Users with Dyslexia (Windows / Linux)

## 1. General Concept and Accessibility Principles

The interface must minimize cognitive load, visual fatigue, and the need for complex keyboard or mouse interactions.

* **Minimalism and Low Visual Noise:** Only essential controls are displayed on the screen, avoiding decorative clutter, complex nested menus, or tiny unlabeled icons.
* **Color Scheme and Contrast:**
  * Avoid pure white backgrounds (`#FFFFFF`) and pure black text (`#000000`) to prevent visual stress or "flickering" effects commonly experienced by people with dyslexia.
  * Provide two built-in themes:
    * **Soft Light Theme:** Warm cream / pastel background (e.g., `#F5F2E9`) with dark charcoal text (`#2B2B2B`).
    * **Soft Dark Theme:** Dark slate background (`#1E1F22`) with soft off-white text (`#E6E4DD`).
* **Typography:**
  * Large, legible fonts with generous letter spacing and line height (`line-height` at least `1.4`).
  * Font selection in settings: specialized dyslexia-friendly fonts (e.g., *OpenDyslexic* or *Atkinson Hyperlegible*) alongside a clean sans-serif default (e.g., *Inter* / *Noto Sans*).
* **Target Size:** All buttons, toggles, and sliders must be large and easy to click (minimum touch/click target size of `40x40 px`).

---

## 2. Operating Modes and Input Scenarios (Hotkeys)

Instead of requiring the user to hold down keys while dragging the mouse, the app uses step-by-step or trigger-based actions to avoid fine motor strain.

### 2.1. Mode 1: Reading Selected Text
* **Scenario A (On-Demand — Primary):**
  1. The user selects text in any application using their standard method.
  2. The user presses a hotkey combination (e.g., `Ctrl + Shift + Space`).
  3. The application captures the selected text, detects the language (if `Auto` is active), and starts speech synthesis.
* **Scenario B (Auto-Read on Selection — Optional Toggle):**
  1. The user enables the "Auto-read on text selection" toggle in the main window or system tray.
  2. Any new text selection made with the mouse is automatically read aloud without pressing any hotkeys.

### 2.2. Mode 2: Screen Region Selection (OCR + TTS)
1. The user presses the OCR hotkey combination (e.g., `Ctrl + Shift + O`).
2. The screen enters capture mode: subtle screen dimming combined with a large, high-contrast crosshair cursor.
3. The user drags a rectangular selection box using the left mouse button (pressing `Esc` cancels capture mode).
4. Upon releasing the mouse button, the application runs OCR on the selected region, detects the language, and reads the recognized text aloud.

### 2.3. Hotkey Management (Windows / Linux)
* Settings must allow the user to **remap any hotkey combination** to avoid conflicts with OS-level shortcuts (especially important across different Linux desktop environments and display servers like X11 and Wayland).
* A dedicated hotkey for immediate playback stop/pause (e.g., `Ctrl + Shift + S`, or `Esc` when the mini-player is focused).

---

## 3. Interface Structure

### 3.1. Main Window (Settings and Control Panel)
The main window should be compact and able to minimize to the System Tray.

1. **Language Selection Block:**
   * Four large, mutually exclusive segmented buttons:
     * `[ EN ]` — English
     * `[ CZ ]` — Czech
     * `[ UA ]` — Ukrainian
     * `[ Auto ]` — Automatic Language Detection
   * Active language indicator (when `Auto` is active, displays the detected language after processing, e.g., *"Detected: UA"*).

2. **Voice Parameters Block:**
   * **Speech Rate (Speed):**
     * Slider with fine increments (`0.05x` or `0.1x`) ranging from `0.5x` to `2.0x` (paying special attention to slower speeds `< 1.0x` for easier comprehension).
     * Quick-reset button to `1.0x` and a clear numerical readout of the current speed.
   * **Volume:**
     * Slider from `0%` to `100%` paired with a quick Mute toggle button.

3. **Quick Actions and Modes Block:**
   * Toggle switch: `Auto-read on text selection (On / Off)`.
   * Action button: `Capture Screen Region (OCR)` — mirrors the OCR hotkey for mouse-first users.
   * Button to open Hotkey and Appearance settings (font family, font size, theme).

### 3.2. Mini-Player / Reading Companion Overlay
During playback, a compact floating window appears (with an option to pin *Always on Top* or disable the overlay in settings).

* **Playback Controls:**
  * **Pause / Resume** button (large, central).
  * **Stop** button (completely halts playback).
  * **Replay Sentence / Step Back** button (jumps back to the start of the current or previous sentence).
* **Visual Reading Support (Optional, Recommended):**
  * Displays the currently spoken text in a large, readable font.
  * **Synchronized Highlighting:** Highlights the active sentence or word in a soft, high-contrast color as it is spoken to reinforce visual-auditory tracking.
* **One-Click Language Override:**
  * If `Auto` mode misidentifies the language (e.g., on very short snippets), the user can click `[ EN ]`, `[ CZ ]`, or `[ UA ]` directly inside the mini-player to immediately re-read the text using the correct TTS model.

### 3.3. System Tray Icon
* Closing the main window minimizes the application to the background system tray.
* The tray icon visually reflects the current application state:
  * **Idle** (calm, neutral color).
  * **Processing / OCR** (active indicator).
  * **Speaking** (playback indicator).
* Tray context menu: *Open Settings*, *Capture Screen Region (OCR)*, *Switch Language (EN / CZ / UA / Auto)*, *Pause / Stop*, *Exit*.

---

## 4. User Feedback and Error Handling

Because interaction primarily happens via global hotkeys while the app is unfocused, clear feedback is essential:

1. **Action Confirmation:** A subtle, non-intrusive audio chime (can be disabled in settings) or brief status toast confirming that text or a screen region was captured.
2. **Empty Result Handling:** If no text is selected or OCR detects no readable characters, display a brief, plain-language notification (e.g., *"No text found"*) without technical error codes.
3. **Low-Confidence Language Detection:** When a text snippet is too short (1–2 words) for reliable auto-detection, fall back to the last successfully used language and highlight the language switcher in the mini-player for easy manual correction.