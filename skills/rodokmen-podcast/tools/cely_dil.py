"""Celý díl jedním namluvením: text s pauzami a rozdělení nahrávky na části.

Použití:
  python3 -I cely_dil.py text <složka dílu> [--deleni 01-06,07-13]
      Spojí části scenar/NN_*.txt do <složka dílu>/cely_dil.txt, mezi části dá <long pause>.
      S --deleni udělá pro každý úsek zvlášť cely_dil_cast1.txt, cely_dil_cast2.txt … (díl o víc částech poslechu).
  python cely_dil.py rozdel <složka dílu> <model> <nahrávka.wav>...
      Najde začátky částí v nahrávce celého dílu a uloží je jako zvuk/<název části>.wav. Díl rozdělený na víc
      textů (cely_dil_cast1.txt, cely_dil_cast2.txt …) se dá namluvit zvlášť: každou nahrávku nástroj podle začátku
      přiřadí k jejímu textu a ohlásí, když některý text chybí nebo je namluvený dvakrát.
      Přepíše celou nahrávku (asi desetinu její délky), zarovná ji s textem a řeže v pauze před první větou každé
      části. Část končí v první pauze po svém posledním slově, nádech před další částí do ní nepatří.
      Vypíše místa, kde hlas něco vynechal, přidal nebo řekl jinak.
  python cely_dil.py over <složka dílu> <model> <nahrávka.wav>...
      Jen kontrola bez řezání: vypíše s časem, co hlas vynechal, přidal navíc nebo řekl jinak.
  python cely_dil.py usek <model> <nahrávka.wav> <od> <do>
      Přepis úseku s časy (vteřiny od začátku nahrávky). Ber aspoň 30 vteřin, v kratším úseku přepis občas větu vynechá.
  python cely_dil.py vystrih <nahrávka.wav> <nová.wav> <od> <do>
      Vyřízne úsek, hranice posune do středu nejbližšího ticha. Původní nahrávku nemění.
<model> je název nebo složka modelu pro faster-whisper. Rozdělení potřebuje faster-whisper, numpy a ffmpeg."""
import difflib
import json
import os
import re
import subprocess
import sys
import unicodedata
import wave
from pathlib import Path

SR = 16000
OKNO = 6.0
PAUZA = "<long pause>"


CISLOVKA = re.compile(r"\d|^(jed(en|na|no|ne|noho|nom)|dva|dve|dvou|dvema|tri|trech|ctyr|pet|pat|sest|sedm|osm|devet|devat|deset|desat|"
                      r"sto|set|tisic|prvni|druh|treti|ctvrt)|nact|cet|desat")


def slova(text):
    """Slova bez diakritiky a bez číslovek: hlas říká čísla slovy, přepis je píše číslicemi."""
    text = unicodedata.normalize("NFD", re.sub(r"<[^>]*>", " ", text.lower()))
    return [w for w in re.findall(r"\w+", "".join(z for z in text if not unicodedata.combining(z))) if not CISLOVKA.search(w)]


def casti(dil):
    return [(p.stem, p.read_text(encoding="utf-8")) for p in sorted((dil / "scenar").glob("[0-9]*.txt"))]


def text(dil, deleni=None):
    useky = [u.split("-") for u in deleni.split(",")] if deleni else [("00", "99")]
    for i, (od, do) in enumerate(useky, 1):
        vyber = [t for n, t in casti(dil) if od <= n[:2] <= do]
        cil = dil / (f"cely_dil_cast{i}.txt" if deleni else "cely_dil.txt")
        cil.write_text(f"\n\n{PAUZA}\n\n".join(t.strip() for t in vyber) + "\n", encoding="utf-8")
        print(cil, len(vyber), "částí")


def ticha(x):
    import numpy as np
    n = SR // 50
    e = np.sqrt(np.mean(x[: len(x) // n * n].reshape(-1, n) ** 2, axis=1))
    prah = 0.03 * np.percentile(e, 95)
    vysledek, zac = [], None
    for i, v in enumerate(np.append(e, 1)):
        if v < prah:
            zac = i if zac is None else zac
        elif zac is not None:
            vysledek.append(((i - zac) / 50, zac / 50, i / 50))
            zac = None
    return vysledek


def skupiny(dil):
    """Části podle textů k namluvení: cely_dil*.txt, každý s částmi, které obsahuje."""
    vse = casti(dil)
    vysledek = []
    soubory = sorted(dil.glob("cely_dil?*.txt")) or sorted(dil.glob("cely_dil.txt"))
    for soubor in soubory:
        obsah = re.sub(r"\s+", " ", soubor.read_text(encoding="utf-8"))
        moje = [(n, t) for n, t in vse if re.sub(r"\s+", " ", t.strip())[:200] in obsah]
        if moje:
            vysledek.append((soubor.name, moje))
    return vysledek or [("cely_dil.txt", vse)]


def prirad(m, dil, nahravky):
    import numpy as np

    skup = skupiny(dil)
    prirazeno = {}
    for nahravka in nahravky:
        x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", nahravka, "-t", str(OKNO * 2), "-f", "s16le", "-ac", "1",
                                          "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
        slysim = slova(" ".join(s.text for s in m.transcribe(x, language="cs", beam_size=1)[0]))
        nej = max(skup, key=lambda g: difflib.SequenceMatcher(None, slysim, slova(g[1][0][1])[: len(slysim) + 3], autojunk=False).ratio())
        if nej[0] in prirazeno:
            sys.exit(f"{Path(nahravka).name} i {Path(prirazeno[nej[0]]).name} začínají textem {nej[0]}. Jeden z nich je asi omylem namluvený dvakrát.")
        prirazeno[nej[0]] = nahravka
    chybi = [g for g, _ in skup if g not in prirazeno]
    if chybi:
        print("Bez nahrávky:", ", ".join(chybi))
    return skup, prirazeno


def model(nazev):
    from faster_whisper import WhisperModel
    return WhisperModel(nazev, device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 4)


def rozdel(dil, nazev_modelu, nahravky):
    m = model(nazev_modelu)
    skup, prirazeno = prirad(m, dil, nahravky)
    for nazev, moje in skup:
        if nazev in prirazeno:
            rozdel_jednu(dil, m, prirazeno[nazev], moje)


def soubor_prepisu(nahravka):
    return Path(f"{nahravka}.prepis.json")


def prepis(m, x, nahravka):
    """Přepíše celou nahrávku na [[slovo, čas], …] a uloží vedle ní, aby ho kontrola čísel nedělala znovu."""
    vysledek = [[w.word, round(float(w.start), 2)] for s in m.transcribe(x, language="cs", beam_size=1, word_timestamps=True,
                                                                         condition_on_previous_text=False)[0] for w in s.words]
    soubor_prepisu(nahravka).write_text(json.dumps(vysledek, ensure_ascii=False), encoding="utf-8")
    return vysledek


def zarovnej(m, x, moje, nahravka):
    """Přepíše celou nahrávku a zarovná ji s textem: (slyšená slova, jejich časy, čekaná slova, část každého slova, SequenceMatcher)."""
    cekam, cast = [], []
    for n, t in moje:
        w = slova(t)
        cekam += w
        cast += [n] * len(w)
    slysim, casy = [], []
    for slovo, cas in prepis(m, x, nahravka):
        for s in slova(slovo):
            slysim.append(s)
            casy.append(cas)
    return slysim, casy, cekam, cast, difflib.SequenceMatcher(None, slysim, cekam, autojunk=False)


def rozdily(slysim, casy, cekam, cast, sm):
    for op, i0, i1, j0, j1 in sm.get_opcodes():
        if op == "equal" or max(i1 - i0, j1 - j0) < 6:
            continue
        kdy = casy[min(i0, len(casy) - 1)] if casy else 0
        druh = {"delete": "NAVÍC (není v textu)", "insert": "VYNECHÁNO", "replace": "JINAK"}[op]
        print(f"  {int(kdy // 60)}:{int(kdy % 60):02d} {druh}, část {cast[min(j0, len(cast) - 1)]}")
        if j1 > j0:
            print("     text:", " ".join(cekam[j0:j1][:25]))
        if i1 > i0:
            print("     slyš:", " ".join(slysim[i0:i1][:25]))


def nacti(nahravka, *volby):
    import numpy as np
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", nahravka, "-f", "s16le", "-ac", "1", *volby, "-"],
                                        capture_output=True, check=True).stdout, np.int16)


def rozdel_jednu(dil, m, nahravka, moje):
    x = nacti(nahravka, "-ar", str(SR)).astype("float32") / 32768
    delka = len(x) / SR
    slysim, casy, cekam, cast, sm = zarovnej(m, x, moje, nahravka)
    print(f"{Path(nahravka).name}: {delka:.0f} s, {len(moje)} částí, shoda s textem {sm.ratio():.2f}")
    rozdily(slysim, casy, cekam, cast, sm)
    kde = {}
    for a, b, n in sm.get_matching_blocks():
        if n >= 3:
            for k in range(n):
                kde.setdefault(b + k, a + k)
    pauzy = [t for t in ticha(x) if t[0] >= 0.3]
    rezy, prvni = [0.0], 0
    for nazev, _ in moje[1:]:
        prvni = cast.index(nazev, prvni)
        j = next((j for j in range(prvni, min(prvni + 40, len(cekam))) if j in kde), None)
        if j is None:
            sys.exit(f"{nazev}: začátek v nahrávce nenalezen (hlas ho asi vynechal). Nic neukládám.")
        t = casy[kde[j]]
        pred = [p for p in pauzy if t - 4 - 0.5 * (j - prvni) < p[2] <= t + 0.4 and p[2] > rezy[-1] + 5]
        nej = max(pred, key=lambda p: p[2]) if pred else None
        rez = (nej[1] + nej[2]) / 2 if nej else t - 0.2
        rezy.append(rez)
        print(f"{nazev}: {rez:.1f} s{'' if j == prvni else f' (prvních {j - prvni} slov nepoznáno)'}{'' if pred else ', bez pauzy'}")
    rezy.append(delka)
    konce = []
    for (nazev, _), a, b in zip(moje, rezy, rezy[1:]):
        moje_slova = [j for j, c in enumerate(cast) if c == nazev]
        konec = next((j for j in reversed(moje_slova[-3:]) if j in kde), None)
        posledni = casy[kde[konec]] if konec is not None else None
        po = [p for p in pauzy if posledni is not None and posledni < p[1] < b]
        konce.append(min(b, po[0][1] + 0.15) if po else b)
    with wave.open(nahravka) as w:
        puvodni = w.getframerate()
    plne = nacti(nahravka)
    cil = dil / "zvuk"
    cil.mkdir(exist_ok=True)
    for (nazev, _), a, b in zip(moje, rezy, konce):
        with wave.open(str(cil / f"{nazev}.wav"), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(puvodni)
            w.writeframes(plne[int(a * puvodni):int(b * puvodni)].tobytes())
    print("uloženo do", cil)


def over(dil, nazev_modelu, nahravky):
    m = model(nazev_modelu)
    skup, prirazeno = prirad(m, dil, nahravky)
    for nazev, moje in skup:
        if nazev in prirazeno:
            x = nacti(prirazeno[nazev], "-ar", str(SR)).astype("float32") / 32768
            vysledek = zarovnej(m, x, moje, prirazeno[nazev])
            print(f"== {Path(prirazeno[nazev]).name} → {nazev}: shoda {vysledek[4].ratio():.2f}")
            rozdily(*vysledek)


def usek(nazev_modelu, nahravka, od, do):
    x = nacti(nahravka, "-ss", str(od), "-to", str(do), "-ar", str(SR)).astype("float32") / 32768
    for s in model(nazev_modelu).transcribe(x, language="cs", condition_on_previous_text=False)[0]:
        t = od + s.start
        print(f"{int(t // 60)}:{int(t % 60):02d} {s.text.strip()}")


def vystrih(nahravka, nova, od, do):
    import numpy as np
    pauzy = [p for p in ticha(nacti(nahravka, "-ar", str(SR)).astype("float32") / 32768) if p[0] >= 0.3]
    rezy = []
    for t in (od, do):
        nej = min(pauzy, key=lambda p: max(p[1] - t, t - p[2], 0))
        if max(nej[1] - t, t - nej[2], 0) > 1.5:
            sys.exit(f"U {t} s není do 1,5 s žádné ticho. Nic neukládám.")
        rezy.append((nej[1] + nej[2]) / 2)
    if rezy[1] <= rezy[0]:
        sys.exit("Oba časy padly do stejného ticha. Nic neukládám.")
    with wave.open(nahravka) as w:
        sr = w.getframerate()
    plne = nacti(nahravka)
    with wave.open(nova, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(np.concatenate([plne[:int(rezy[0] * sr)], plne[int(rezy[1] * sr):]]).tobytes())
    print(f"vystřiženo {rezy[0]:.2f}–{rezy[1]:.2f} s, uloženo {nova}")


def main():
    i = sys.argv.index("--deleni") if "--deleni" in sys.argv else None
    a = [v for k, v in enumerate(sys.argv[1:], 1) if not v.startswith("--") and (i is None or k != i + 1)]
    if len(a) == 2 and a[0] == "text":
        text(Path(a[1]), sys.argv[i + 1] if i else None)
    elif len(a) >= 4 and a[0] == "over":
        over(Path(a[1]), a[2], a[3:])
    elif len(a) >= 4 and a[0] == "rozdel":
        rozdel(Path(a[1]), a[2], a[3:])
    elif len(a) == 5 and a[0] == "usek":
        usek(a[1], a[2], float(a[3]), float(a[4]))
    elif len(a) == 5 and a[0] == "vystrih":
        vystrih(a[1], a[2], float(a[3]), float(a[4]))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
