
Using piper-tts for...

pip install piper-tts
python -m piper.download_voices cs_CZ-jirka-medium
python -m piper.download_voices uk_UA-ukrainian_tts-medium

Try voice and choose voice pakage name here https://rhasspy.github.io/piper-samples/


https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/API_PYTHON.md


py -m pip install sounddevice numpy

## Building

```
pyinstaller --noconfirm --onedir --console --name local_tts --collect-all onnxruntime --collect-all rapidocr --collect-all piper main.py
```
