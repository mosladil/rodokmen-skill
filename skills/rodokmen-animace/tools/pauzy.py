"""Použití: python3 -I pauzy.py <nahravka.wav> <pauzy.js> <vystup.wav> – vloží pauzy podle PAUZY = [[čas, délka, …], …].

Každou pauzu posune do nejbližšího ticha mezi větami (opravený čas zapíše zpět do pauzy.js) a vyplní ji šumem
místnosti z téhož ticha, napojeným prolínačkou: žádné lupnutí ani náhlé vypnutí zvuku.
Informativní pauzu (bez třetího čísla) zkrátí, aby ticho i s mezerou v nahrávce nebylo delší než DLOUHE_TICHO.
"""
import re
import sys
import wave

import numpy as np

OKNO = 0.02
PRELINANI = 0.015
NEJDAL = 0.5
NEJKRATSI_TICHO = 0.1
DLOUHE_TICHO = 1.8

vstup, pauzy_js, vystup = sys.argv[1:4]
with wave.open(vstup) as w:
    sr, kanaly, sirka = w.getframerate(), w.getnchannels(), w.getsampwidth()
    if sirka != 2:
        sys.exit(f"CHYBA: {vstup} není 16bitový WAV")
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).reshape(-1, kanaly).astype(np.float64)

zdroj = open(pauzy_js).read()
pole = re.search(r"PAUZY\s*=\s*(\[.*?\]);", zdroj, re.S)
pauzy = sorted(eval(pole.group(1)))

o = int(OKNO * sr)
n = len(x) // o
db = 20 * np.log10(np.sqrt((x[:n * o].mean(axis=1).reshape(n, o) ** 2).mean(axis=1)) + 1e-9)
prah = np.percentile(db, 5) + 12
tiche = db < prah


def ticho_u(t):
    """Nejbližší souvislé ticho (začátek, konec v s) aspoň NEJKRATSI_TICHO dlouhé do NEJDAL od t."""
    behy, i = [], 0
    while i < n:
        if tiche[i]:
            j = i
            while j < n and tiche[j]:
                j += 1
            if (j - i) * OKNO >= NEJKRATSI_TICHO:
                behy.append((i * OKNO, j * OKNO))
            i = j
        else:
            i += 1
    vzdal = lambda b: 0 if b[0] <= t <= b[1] else min(abs(t - b[0]), abs(t - b[1]))
    blizko = [b for b in behy if vzdal(b) <= NEJDAL]
    return min(blizko, key=vzdal) if blizko else None


def sum_mistnosti(a, b, delka):
    """Šum z ticha a–b (bez okrajů) poskládaný prolínačkami na požadovanou délku."""
    kus = x[int((a + 0.03) * sr):int((b - 0.03) * sr)]
    p = int(PRELINANI * sr)
    if len(kus) < 3 * p:
        kus = x[int(a * sr):int(b * sr)]
    nahoru = np.linspace(0, 1, p)[:, None]
    out = kus.copy()
    while len(out) < delka * sr + p:
        out = np.concatenate([out[:-p], out[-p:] * (1 - nahoru) + kus[:p] * nahoru, kus[p:]])
    return out[:int(delka * sr)]


def napoj(a, b):
    p = min(int(PRELINANI * sr), len(a), len(b))
    nahoru = np.linspace(0, 1, p)[:, None]
    return np.concatenate([a[:-p], a[-p:] * (1 - nahoru) + b[:p] * nahoru, b[p:]])


chyby, opravene, kusy, od = [], [], [], 0
for pz in pauzy:
    t, d = pz[0], pz[1]
    ticho = ticho_u(t)
    if not ticho:
        chyby.append(f"CHYBA: pauza v {t} s nemá do {NEJDAL} s žádné ticho mezi větami")
        continue
    a, b = ticho
    t2 = round(min(max(t, a + 0.05), b - 0.05), 2)
    if abs(t2 - t) >= 0.01:
        print(f"pauza {t} s posunuta do ticha {a:.2f}–{b:.2f} s → {t2} s")
    if len(pz) < 3 and (b - a) + d > DLOUHE_TICHO:
        d = round(max(0.0, DLOUHE_TICHO - (b - a)), 2)
        print(f"pauza {t2} s zkrácena na {d} s: nahrávka tu sama mlčí {b - a:.2f} s")
    print(f"  {t2:7.2f} s: ticho v nahrávce {b - a:.2f} s + vložené {d:g} s = {(b - a) + d:.2f} s")
    opravene.append([t2, d, *pz[2:]])
    vz = int(t2 * sr)
    kusy += [x[od:vz], sum_mistnosti(a, b, d + 2 * PRELINANI)]
    od = vz
if chyby:
    sys.exit("\n".join(chyby))
kusy.append(x[od:])
y = kusy[0]
for k in kusy[1:]:
    y = napoj(y, k)

with wave.open(vystup, "wb") as w:
    w.setnchannels(kanaly)
    w.setsampwidth(2)
    w.setframerate(sr)
    w.writeframes(np.clip(np.round(y), -32768, 32767).astype(np.int16).tobytes())

if opravene != pauzy:
    cisla = lambda v: f"{v:g}" if isinstance(v, (int, float)) else str(v)
    novy = "[" + ", ".join("[" + ", ".join(cisla(v) for v in p) + "]" for p in opravene) + "]"
    open(pauzy_js, "w").write(zdroj[:pole.start(1)] + novy + zdroj[pole.end(1):])
    print(f"{pauzy_js}: časy pauz opraveny")
print(f"{vystup}: vloženo {len(opravene)} pauz, {sum(p[1] for p in opravene):.1f} s")
