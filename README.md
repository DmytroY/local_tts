# Local TTS

Local TTS is a Windows desktop utility that captures a region of the screen, extracts its text with a local OCR engine, and reads the text aloud with a local Piper text-to-speech voice. The application is designed to work without uploading screen captures or OCR text to a cloud service.

## Features

- Global hotkey to start screen capture
- Fullscreen screen-region selection with mouse
- Local RapidOCR / ONNX OCR
- Local Piper TTS synthesis and audio playback
- Bundled Czech, English, and Ukrainian Piper voices
- Configurable voice and synthesis parameters
- Single-instance workflow that prevents overlapping captures
- Windows DPI-awareness handling for scaled displays
- Crash details written to `local_tts.log`

The default configuration uses:

- OCR: Latin text recognition
- Voice: `voices/cs_CZ-kasandra-medium.onnx`
- Capture hotkey: `Ctrl + Alt + S`
- Playback: system audio device through `sounddevice`

## How It Works

1. The application loads its OCR and TTS models.
2. Press `Ctrl + Alt + S` to open a fullscreen selection overlay.
3. Drag a rectangle around the text you want to read.
4. Press `Esc` to cancel without processing.
5. RapidOCR extracts text from the selected image.
6. Piper converts the extracted text to speech and plays it through the default audio device.

## Requirements

- Windows
- Python 3.10 or newer
- A working audio output device

The Python dependencies are declared in `requirements.txt`:

- `piper-tts`
- `numpy`
- `sounddevice`
- `rapidocr`
- `onnxruntime`
- `Pillow`
- `pynput`

## Installation

Clone the repository and create a virtual environment:

```powershell
git clone https://github.com/DmytroY/local_tts.git
cd local_tts
py -m venv .venv
.\.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The OCR ONNX models and Piper voice models are included in the repository, so no model download is required for the default setup.

## Running

Start the application from the repository root:

```powershell
python main.py
```

The console confirms the active capture hotkey. Keep the console running while the application listens for the hotkey.

On the first run, `settings.json` is created or rewritten with the default configuration.

## Configuration

Edit `settings.json` to change the application behavior:

| Setting | Description | Default |
|---|---|---|
| `ocr_lang` | RapidOCR recognition language type | `latin` |
| `ocr_det_model` | OCR text-detection ONNX model | `models/PP-OCRv6_det_small.onnx` |
| `ocr_cls_model` | OCR text-direction/classification model | `models/ch_ppocr_mobile_v2.0_cls_mobile.onnx` |
| `ocr_rec_model` | OCR text-recognition ONNX model | `models/latin_PP-OCRv5_rec_mobile.onnx` |
| `voice_model` | Piper voice ONNX model | `voices/cs_CZ-kasandra-medium.onnx` |
| `volume` | Playback volume | `1.0` |
| `length_scale` | Speaking speed; higher values are slower | `1.5` |
| `noise_scale` | Voice variation; `0.0` is more deterministic | `0.0` |
| `noise_w_scale` | Phoneme-duration variation | `1.0` |
| `normalize_audio` | Normalize generated audio | `false` |
| `capture_hotkey` | Global hotkey in `pynput` format | `<ctrl>+<alt>+s` |

Example:

```json
{
  "ocr_lang": "latin",
  "ocr_det_model": "models/PP-OCRv6_det_small.onnx",
  "ocr_cls_model": "models/ch_ppocr_mobile_v2.0_cls_mobile.onnx",
  "ocr_rec_model": "models/latin_PP-OCRv5_rec_mobile.onnx",
  "voice_model": "voices/en_US-amy-medium.onnx",
  "volume": 1.0,
  "length_scale": 1.5,
  "noise_scale": 0.0,
  "noise_w_scale": 1.0,
  "normalize_audio": false,
  "capture_hotkey": "<ctrl>+<alt>+s"
}
```

## Bundled Voices

The `voices/` directory contains these Piper models:

- Czech: Jirka
- Czech: Kasandra
- English: Amy
- Ukrainian: Ukrainian TTS

Set `voice_model` to another bundled `.onnx` file to switch voices. Piper voice models require a matching `.onnx.json` file in the same directory.

Additional voices can be downloaded or discovered through the Piper sample gallery:

- https://rhasspy.github.io/piper-samples/
- https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/API_PYTHON.md

## Project Structure

```text
local_tts/
├── app/
│   ├── config.py           # Persistent application settings
│   ├── hotkey.py           # Global hotkey listener
│   ├── ocr_engine.py       # RapidOCR/ONNX text extraction
│   ├── paths.py            # Source and bundled-app path handling
│   ├── pipeline.py         # Capturing, OCR, and TTS workflow
│   ├── screen_snipper.py   # Screen-region selection overlay
│   └── tts_engine.py       # Piper synthesis and audio playback
├── models/                 # OCR ONNX models
├── voices/                 # Piper voice ONNX models and metadata
├── main.py                 # Application entry point
├── settings.json           # Runtime configuration
└── requirements.txt        # Python dependencies
```

## Building a Standalone Executable

Install PyInstaller:

```powershell
pip install pyinstaller
```

Build the application with ONNX Runtime, RapidOCR, and Piper data collected into the bundle:

```powershell
pyinstaller --noconfirm --onedir --console --name local_tts --collect-all onnxruntime --collect-all rapidocr --collect-all piper main.py
```

The build output is written to:

```text
dist/local_tts/
```

Copy the `models/` and `voices/` directories next to the generated `local_tts.exe`, or place them in the same application directory. `settings.json` is also resolved relative to the application directory in frozen mode.

## Troubleshooting

### OCR models are missing

Confirm that these files exist relative to the repository root:

- `models/PP-OCRv6_det_small.onnx`
- `models/ch_ppocr_mobile_v2.0_cls_mobile.onnx`
- `models/latin_PP-OCRv5_rec_mobile.onnx`

### The voice model is missing

Confirm that both the selected `.onnx` model and its matching `.onnx.json` file exist in `voices/`.

### The hotkey does not trigger

- Verify that `capture_hotkey` uses valid `pynput` syntax.
- Try a hotkey that is not already assigned to another application.
- Run from an elevated or non-elevated terminal consistently with the application.

### No text or incorrect text is recognized

- Select a larger, uncluttered region.
- Increase image contrast and zoom before selecting.
- Ensure the selected text matches the configured OCR language/model.

### Crash details

Unexpected startup or runtime errors are appended to `local_tts.log` in the application directory.

## License

This project is licensed under the [MIT License](LICENSE).
