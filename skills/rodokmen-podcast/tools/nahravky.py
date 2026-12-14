"""Pozná stažené nahrávky podle začátku a konce a uloží je pod názvy částí.

Použití: python nahravky.py <složka dílu> <model> <nahrávka.wav>...
<model> je název nebo složka modelu pro faster-whisper (např. large-v3-turbo). Potřebuje faster-whisper a ffmpeg."""
import difflib
import hashlib
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel

VTERIN = 10
SR = 16000
SHODA = 0.5


def slova(text):
    text = unicodedata.normalize("NFD", text.lower())
    return re.findall(r"\w+", "".join(z for z in text if not unicodedata.combining(z)))


def shoda(prepis, text, konec):
    a = slova(prepis)
    b = slova(text)
    b = b[-len(a):] if konec else b[:len(a)]
    return difflib.SequenceMatcher(None, " ".join(a), " ".join(b), autojunk=False).ratio() if a else 0


def nacti(wav):
    data = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(wav), "-f", "f32le", "-ar", str(SR), "-ac", "1", "-"],
                          capture_output=True, check=True).stdout
    return np.frombuffer(data, np.float32)


def prepis(model, zvuk):
    return " ".join(s.text.strip() for s in model.transcribe(zvuk, language="cs", beam_size=1)[0])


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    dil = Path(sys.argv[1])
    texty = {p.stem: p.read_text(encoding="utf-8") for p in sorted((dil / "scenar").glob("[0-9]*.txt"))}
    model = WhisperModel(sys.argv[2], device="cpu", compute_type="int8")
    videne, prirazene, potize = {}, {}, []
    for wav in map(Path, sys.argv[3:]):
        otisk = hashlib.sha256(wav.read_bytes()).digest()
        if otisk in videne:
            print(f"{wav.name}: stejná jako {videne[otisk]}, přeskočeno")
            continue
        videne[otisk] = wav.name
        zvuk = nacti(wav)
        zacatek, konec = prepis(model, zvuk[:VTERIN * SR]), prepis(model, zvuk[-VTERIN * SR:])
        cast = max(texty, key=lambda c: shoda(zacatek, texty[c], False))
        z, k = shoda(zacatek, texty[cast], False), shoda(konec, texty[cast], True)
        print(f"{cast} ← {wav.name}: začátek {z:.0%}, konec {k:.0%}\n  {zacatek}\n  … {konec}")
        if z < SHODA or k < SHODA:
            potize.append(f"{wav.name}: nesedí s částí {cast}")
        elif cast in prirazene:
            potize.append(f"{cast}: dvě různé nahrávky, {prirazene[cast].name} a {wav.name}")
        else:
            prirazene[cast] = wav
    potize += [f"{c}: chybí nahrávka" for c in texty if c not in prirazene]
    if potize:
        sys.exit("NEULOŽENO:\n" + "\n".join(potize))
    (dil / "zvuk").mkdir(exist_ok=True)
    for cast, wav in prirazene.items():
        shutil.copyfile(wav, dil / "zvuk" / f"{cast}.wav")
    print(f"Uloženo {len(prirazene)} částí do {dil / 'zvuk'}")


if __name__ == "__main__":
    main()
