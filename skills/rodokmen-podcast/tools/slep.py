"""Použití: python3 -I slep.py [--znelka <soubor>] <vystup.mp3> <cast1.wav> <cast2.wav> ...

Bez --znelka se použije vestavěná: závěr Menuetu G dur na cembalo, asi 5 vteřin."""
import os
import subprocess
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")  # s víc vlákny trvá znělka minuty místo vteřin

import numpy as np

SR = 24000
BEAT = 60 / 104
JINGLE_DB_BELOW_SPEECH = 13

NOTES = {"G2": 43, "D3": 50, "G3": 55, "B3": 59, "D4": 62, "F#4": 66, "G4": 67, "A4": 69, "B4": 71}

MELODY = {
    15: [("A4", 1), ("B4", .5), ("A4", .5), ("G4", .5), ("F#4", .5)],
    16: [("G4", 3)],
}
BASS = {
    15: [("D4", 1), ("B3", 1), ("G3", 1)],
    16: [("G3", 1), ("D3", 1), ("G2", 1)],
}


def pluck(midi, dur, rng):
    freq = 440 * 2 ** ((midi - 69) / 12)
    n = int((dur + 1.2) * SR)
    period = int(round(SR / freq))
    buf = rng.uniform(-1, 1, period)
    out = np.empty(n)
    for i in range(n):
        j = i % period
        out[i] = buf[j]
        buf[j] = 0.498 * (buf[j] + buf[(j + 1) % period])
    release = int(dur * SR)
    out[release:] *= np.exp(-np.arange(n - release) / (0.08 * SR))
    return out


def voice(score, bars, gain, rng):
    length = int((3 * len(bars) * BEAT + 1.5) * SR)
    track = np.zeros(length)
    t = 0.0
    for bar in bars:
        for name, beats in score[bar]:
            note = pluck(NOTES[name], beats * BEAT, rng) * gain
            start = int(t * SR)
            track[start:start + len(note)] += note[:length - start]
            t += beats * BEAT
    return track


def jingle(bars, rng):
    mix = voice(MELODY, bars, 1.0, rng) + voice(BASS, bars, 0.7, rng)
    ir_len = int(1.5 * SR)
    ir = rng.standard_normal(ir_len) * np.exp(-np.arange(ir_len) / (0.35 * SR))
    wet = np.convolve(mix, ir)[:len(mix)]
    mix = mix + 0.25 * wet / np.abs(wet).max() * np.abs(mix).max()
    fade = int(1.2 * SR)
    mix[-fade:] *= np.linspace(1, 0, fade)
    return mix


def rms(x):
    return np.sqrt(np.mean(x ** 2))


def decode(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "s16le", "-ar", str(SR),
                          "-ac", "1", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768


def main():
    args = sys.argv[1:]
    own_jingle = None
    if args[:1] == ["--znelka"]:
        own_jingle, args = args[1], args[2:]
    if len(args) < 2:
        sys.exit(__doc__)
    out_path, parts = args[0], args[1:]
    speech = [decode(path) for path in parts]
    rng = np.random.default_rng(1)
    target = rms(np.concatenate(speech)) * 10 ** (-JINGLE_DB_BELOW_SPEECH / 20)
    tune = decode(own_jingle) if own_jingle else jingle([15, 16], rng)
    tune *= target / rms(tune)
    gap = np.zeros(int(0.8 * SR))
    seq = [tune, gap]
    for i, part in enumerate(speech):
        if i:
            seq += [gap, tune, gap]
        start = sum(len(x) for x in seq) // SR
        print(f"kapitola {i + 1}: {start // 60}:{start % 60:02d}")
        seq.append(part)
    full = np.concatenate(seq)
    pcm = (np.clip(full, -1, 1) * 32767).astype(np.int16)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1",
                    "-i", "-", "-c:a", "libmp3lame", "-b:a", "48k", out_path],
                   input=pcm.tobytes(), check=True)
    print(f"{out_path}: {len(full) / SR / 60:.1f} min")


if __name__ == "__main__":
    main()
