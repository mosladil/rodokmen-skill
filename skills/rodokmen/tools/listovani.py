#!/usr/bin/env python3
"""Připraví rozsah snímků matriky z Porta fontium k listování (pro pomocníka „listování matrik“, bez AI).

Použití (z kořene projektu: python3 -I tools/listovani.py …; v tomto projektu přes kontejner/rk):
  listovani.py <kniha> <od> <do> [--ctvrtiny]
      stáhne snímky <od>..<do> knihy (např. „<fara>-02“; přes brzdu slusne.py a mezipaměť) do
      pracovni/listovani/<kniha>/s<NNN>.jpg a rozřeže je na čitelné dlaždice:
        dvoustrana (šířka > výška) → s<NNN>_L.jpg a s<NNN>_P.jpg (levá a pravá strana, s malým překryvem)
        jedna strana               → s<NNN>_1.jpg
        --ctvrtiny                 → každou stranu ještě na horní a dolní polovinu (_LH, _LD, _PH, _PD …) pro husté písmo
      Vypíše seznam dlaždic s cestou relativně ke kořeni projektu (pro Read připoj absolutní cestu kořene).
  Detail zápisu pak: portafontium.py snimek <kniha> <snímek> pracovni/listovani/<kniha>/z<NNN>_<něco>.jpg x0,y0,x1,y1
      (z mezipaměti, bez dalšího stahování).
"""
import os, subprocess, sys

if len(sys.argv) < 4 or sys.argv[1] in ("-h", "--help"):
    sys.exit(__doc__.strip())
ROOT = os.environ.get("RODOKMEN_PROJEKT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
kniha, od, do = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
ctvrtiny = "--ctvrtiny" in sys.argv
if do < od or do - od > 60:
    sys.exit("rozsah <od>..<do> musí být vzestupný a nejvýš 61 snímků najednou (ohled na archiv)")
slozka = os.path.join(ROOT, "pracovni", "listovani", kniha.replace("/", "_"))
os.makedirs(slozka, exist_ok=True)
PREKRYV = 0.04


def rozmer(f):
    w, h = subprocess.check_output(["magick", "identify", "-format", "%w %h", f], text=True).split()
    return int(w), int(h)


def vyrez(src, dst, x0, y0, x1, y1, w, h):
    g = f"{int((x1 - x0) * w)}x{int((y1 - y0) * h)}+{int(x0 * w)}+{int(y0 * h)}"
    subprocess.check_call(["magick", src, "-crop", g, "+repage", "-quality", "88", dst])
    return dst


vystup = []
for n in range(od, do + 1):
    cel = os.path.join(slozka, f"s{n:03d}.jpg")
    if not os.path.exists(cel):
        r = subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "portafontium.py"), "snimek", kniha, str(n), cel],
                           capture_output=True, text=True)
        if r.returncode or not os.path.exists(cel):
            vystup.append(f"snímek {n}: CHYBA stažení – {(r.stderr or r.stdout).strip()[-200:]}")
            continue
    w, h = rozmer(cel)
    strany = [("L", 0, 0.5 + PREKRYV), ("P", 0.5 - PREKRYV, 1)] if w > h * 1.1 else [("1", 0, 1)]
    dlazdice = []
    for jm, x0, x1 in strany:
        casti = [("H", 0, 0.5 + PREKRYV), ("D", 0.5 - PREKRYV, 1)] if ctvrtiny else [("", 0, 1)]
        for jm2, y0, y1 in casti:
            dst = os.path.join(slozka, f"s{n:03d}_{jm}{jm2}.jpg")
            if not os.path.exists(dst):
                vyrez(cel, dst, x0, y0, x1, y1, w, h)
            dlazdice.append(dst)
    for d in dlazdice:
        vystup.append(f"snímek {n}: " + os.path.relpath(d, ROOT))
print("\n".join(vystup))
