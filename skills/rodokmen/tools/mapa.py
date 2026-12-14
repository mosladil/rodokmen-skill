#!/usr/bin/env python3
"""Práce se snímky starých map (indikační skici, otisky, katastrální mapy) úsporně: přehled s mřížkou,
cílené výřezy, zvýraznění červeného inkoustu (čísla popisná) a převod souřadnic dnešních adres na mapu.

Použití (z kořene projektu, v kontejneru `kontejner/rk python3 -I tools/mapa.py …`):
  mapa.py meta <obr> <x0,y0,x1,y1> [poznámka]
        -> uloží k obrázku <obr>.json: bbox výřezu v souřadnicích mapové služby (exportImage bbox)
  mapa.py prehled <obr> <vystup> [sloupce radky] [--sirka 1000]
        -> zmenšený přehled s očíslovanou mřížkou (A1, B1…) – jeden levný pohled na celý výřez
  mapa.py vyrez <obr> <vystup> <oblast> [--sirka 900] [--zvyraznit] [--cervena] [--mrizka S R]
        oblast = buňka „C3“, rozsah „C3:D4“ (podle mřížky z `prehled`, výchozí 8×6), zlomky „x0,y0,x1,y1“
                 nebo okolí bodu mapy „bod:X,Y,R“ (X,Y v souřadnicích služby, R poloměr; potřebuje meta)
        --zvyraznit  sytější barvy a kontrast (vybledlé popisky)
        --cervena    jen červený inkoust černě na bílém (čísla popisná a parcel) – na čtení čísel domů
  mapa.py body <body.json> pridej <jmeno> <X> <Y> <ref_x> <ref_y>
        -> vlícovací bod: X,Y na mapě (souřadnice služby) a ref = dnešní poloha (S-JTSK z RÚIAN)
  mapa.py body <body.json> prevod <ref_x> <ref_y>
        -> poloha dnešního bodu na staré mapě (podobnostní transformace z vlícovacích bodů, aspoň 2;
           vypíše i odchylky bodů – ukazují přesnost)
Velikost výstupu drž malou (šířka 800–1000 px): čtení obrázku stojí podle počtu pixelů.
"""
import json, math, os, re, subprocess, sys

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")


def mg(*a):
    r = subprocess.run(["magick", *map(str, a)], capture_output=True, text=True)
    if r.returncode:
        sys.exit("ImageMagick: " + r.stderr.strip()[:400])
    return r.stdout.strip()


def rozmer(obr):
    w, h = mg("identify", "-format", "%w %h", obr + "[0]").split()
    return int(w), int(h)


def meta(obr):
    p = obr + ".json"
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None


def volba(a, jmeno, n=1, vychozi=None):
    if jmeno not in a:
        return vychozi
    i = a.index(jmeno)
    v = a[i + 1:i + 1 + n]
    del a[i:i + 1 + n]
    return v if n > 1 else (v[0] if n == 1 else True)


def bunka(s, sl, ra):
    m = re.fullmatch(r"([A-Za-z])(\d+)", s)
    if not m:
        sys.exit(f"buňka „{s}“ má tvar písmeno+číslo, např. C3")
    c, r = ord(m.group(1).upper()) - 65, int(m.group(2)) - 1
    if not (0 <= c < sl and 0 <= r < ra):
        sys.exit(f"buňka {s} je mimo mřížku {sl}×{ra}")
    return c / sl, r / ra, (c + 1) / sl, (r + 1) / ra


def oblast(s, obr, sl, ra):
    if s.startswith("bod:"):
        m = meta(obr) or sys.exit("bod: potřebuje meta (mapa.py meta <obr> <bbox>)")
        x, y, rad = map(float, s[4:].split(","))
        x0, y0, x1, y1 = m["bbox"]
        fx, fy = (x - x0) / (x1 - x0), (y1 - y) / (y1 - y0)
        rx, ry = rad / (x1 - x0), rad / (y1 - y0)
        return max(0, fx - rx), max(0, fy - ry), min(1, fx + rx), min(1, fy + ry)
    if ":" in s:
        a, b = s.split(":")
        a, b = bunka(a, sl, ra), bunka(b, sl, ra)
        return min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])
    if "," in s:
        v = tuple(map(float, s.split(",")))
        if len(v) != 4 or not (0 <= v[0] < v[2] <= 1 and 0 <= v[1] < v[3] <= 1):
            sys.exit("zlomky x0,y0,x1,y1 v rozsahu 0–1, x0<x1, y0<y1")
        return v
    return bunka(s, sl, ra)


def prehled(obr, out, sl, ra, sirka):
    w, h = rozmer(obr)
    sw = min(sirka, w)
    sh = round(h * sw / w)
    kresba = []
    for i in range(1, sl):
        x = round(i * sw / sl)
        kresba += ["-draw", f"line {x},0 {x},{sh}"]
    for j in range(1, ra):
        y = round(j * sh / ra)
        kresba += ["-draw", f"line 0,{y} {sw},{y}"]
    text = []
    for i in range(sl):
        for j in range(ra):
            text += ["-annotate", f"+{round(i * sw / sl) + 4}+{round(j * sh / ra) + 22}", f"{chr(65 + i)}{j + 1}"]
    mg(obr + "[0]", "-resize", f"{sw}x", "-stroke", "#0050ff", "-strokewidth", "1", "-fill", "none", *kresba,
       "-stroke", "white", "-strokewidth", "3", "-fill", "#0050ff", "-font", "DejaVu-Sans-Bold", "-pointsize", "18",
       *text, "-stroke", "none", *text, "-quality", "85", out)
    print(out, f"{sw}×{sh}", f"mřížka {sl}×{ra}, originál {w}×{h} px")


def vyrez(obr, out, obl, sirka, zvyr, cerv, sl, ra):
    w, h = rozmer(obr)
    x0, y0, x1, y1 = oblast(obl, obr, sl, ra)
    cw, ch = max(1, round((x1 - x0) * w)), max(1, round((y1 - y0) * h))
    ops = ["-crop", f"{cw}x{ch}+{round(x0 * w)}+{round(y0 * h)}", "+repage"]
    if cerv:   # červený inkoust: r výrazně nad g (nažloutlý papír má r≈g) → černá, ostatní bílá
        ops += ["-fx", "(r-g)>0.13 ? 0 : 1", "-colorspace", "Gray"]
    elif zvyr:
        ops += ["-modulate", "100,170", "-sigmoidal-contrast", "3x50%"]
    ops += ["-resize", f"{sirka}x" if cw > sirka else f"{min(sirka, cw * 4)}x"]   # malé výřezy zvětšit (max 4×)
    mg(obr + "[0]", *ops, "-quality", "88", out)
    m = meta(obr)
    extra = ""
    if m:
        bx0, by0, bx1, by1 = m["bbox"]
        extra = (f" | mapa X {bx0 + x0 * (bx1 - bx0):.0f}–{bx0 + x1 * (bx1 - bx0):.0f},"
                 f" Y {by1 - y1 * (by1 - by0):.0f}–{by1 - y0 * (by1 - by0):.0f}")
    print(out, f"výřez {cw}×{ch} px z {w}×{h} (zlomky {x0:.3f},{y0:.3f},{x1:.3f},{y1:.3f}){extra}")


def body(soubor, a):
    d = json.load(open(soubor, encoding="utf-8")) if os.path.exists(soubor) else {"body": {}}
    if a[0] == "pridej" and len(a) == 6:
        d["body"][a[1]] = [float(v) for v in a[2:6]]
        json.dump(d, open(soubor, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"{a[1]} uložen ({len(d['body'])} bodů)")
        return
    if a[0] != "prevod" or len(a) != 3:
        sys.exit(__doc__.strip())
    b = list(d["body"].items())
    if len(b) < 2:
        sys.exit("potřebuji aspoň 2 vlícovací body")
    n = len(b)
    mx = sum(v[2] for _, v in b) / n; my = sum(v[3] for _, v in b) / n    # ref (dnes)
    mu = sum(v[0] for _, v in b) / n; mv = sum(v[1] for _, v in b) / n    # mapa
    s = sum((v[2] - mx) ** 2 + (v[3] - my) ** 2 for _, v in b)
    p = sum((v[2] - mx) * (v[0] - mu) + (v[3] - my) * (v[1] - mv) for _, v in b) / s
    q = sum((v[2] - mx) * (v[1] - mv) - (v[3] - my) * (v[0] - mu) for _, v in b) / s
    f = lambda x, y: (mu + p * (x - mx) - q * (y - my), mv + q * (x - mx) + p * (y - my))
    print(f"měřítko {math.hypot(p, q):.4f}, otočení {math.degrees(math.atan2(q, p)):.1f}°")
    for k, v in b:
        u, w = f(v[2], v[3])
        print(f"  {k}: odchylka {math.hypot(u - v[0], w - v[1]):.0f}")
    u, w = f(float(a[1]), float(a[2]))
    print(f"na mapě: X {u:.0f}, Y {w:.0f}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        sys.exit(__doc__.strip())
    dana = "--sirka" in a
    sirka = int(volba(a, "--sirka", 1, "900"))
    zvyr, cerv = volba(a, "--zvyraznit", 0, False), volba(a, "--cervena", 0, False)
    mr = volba(a, "--mrizka", 2, ["8", "6"])
    sl, ra = int(mr[0]), int(mr[1])
    if a[0] == "meta" and len(a) >= 3:
        bb = [float(v) for v in a[2].split(",")]
        json.dump({"bbox": bb, "pozn": " ".join(a[3:])}, open(a[1] + ".json", "w", encoding="utf-8"), ensure_ascii=False)
        print("meta uloženo:", a[1] + ".json")
    elif a[0] == "prehled" and len(a) >= 3:
        if len(a) >= 5:
            sl, ra = int(a[3]), int(a[4])
        prehled(a[1], a[2], sl, ra, sirka if dana else 1000)
    elif a[0] == "vyrez" and len(a) == 4:
        vyrez(a[1], a[2], a[3], sirka, zvyr, cerv, sl, ra)
    elif a[0] == "body" and len(a) >= 3:
        body(a[1], a[2:])
    else:
        sys.exit(__doc__.strip())
