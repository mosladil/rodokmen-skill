"""Použití: <python s faster-whisper> casy.py <vypravec.wav> <model> – vypíše začátky vět nahrávky (s) pro O.hotovo."""
import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel

wav, model = sys.argv[1:3]
data = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", wav, "-f", "s16le", "-ar", "16000", "-ac", "1", "-"],
                      capture_output=True, check=True).stdout
zvuk = np.frombuffer(data, np.int16).astype(np.float32) / 32768
segmenty, _ = WhisperModel(model).transcribe(zvuk, language="cs", word_timestamps=True)
novaVeta = True
for s in segmenty:
    for w in s.words:
        if novaVeta:
            print(f"{w.start:7.2f}  ", end="")
        print(w.word, end="")
        novaVeta = w.word.rstrip().endswith((".", "?", "!"))
        if novaVeta:
            print()
print()
