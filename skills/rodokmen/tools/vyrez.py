#!/usr/bin/env python3
"""Výřez zápisu ze staženého snímku stránky (z jakéhokoli portálu).

Použití:
  vyrez.py <snimek.jpg> <klic> [x0,y0,x1,y1] [--pripoj <snimek2.jpg> [x0,y0,x1,y1]] [--vedle] [--kontrast]
      x0..y1 = oblast zápisu jako zlomky šířky a výšky stránky (0..1); bez nich se bere celá stránka.
      Uloží zdroje/<klic>.jpg (plné rozlišení) a vyrezy/<klic>.jpg (zmenšeno na max. 1800 px pro web).
      --pripoj = zápis pokračuje na další stránce: připojí výřez z druhého snímku pod první
      (s --vedle vedle něj) a uloží jeden obrázek.
      --kontrast = vybledlý zápis: šedá škála, papír vybělit a písmo ztmavit (obojí ve zdroje/ i vyrezy/).

Výřez dělejte velkoryse: celý zápis včetně hlavičky sloupců, okrajových poznámek a podpisů.
Potřebuje ImageMagick (příkaz `magick`).
"""
import glob, os, shutil, subprocess, sys
for _s in (sys.stdout, sys.stderr):   # UTF-8 výstup i na Windows bez -X utf8 (cp1250 neumí třeba „→“)
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

ROOT = os.environ.get("RODOKMEN_PROJEKT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # RODOKMEN_PROJEKT = složka projektu, když nástroje leží jinde
# Vybledlé snímky: nejsvětlejších 35 % pixelů (papír) do bílé, nejtmavší 2 % do černé. Řídí se rozložením jasu,
# takže funguje i vedle tmavých předtištěných linek (pevné -level by tam písmo skoro nezměnilo).
KONTRAST = ["-colorspace", "Gray", "-contrast-stretch", "2%x35%"]


def magick():
    """Cesta k ImageMagicku; když chybí, skončí hned (před stahováním) srozumitelnou hláškou."""
    m = (shutil.which("magick") or next(iter(sorted(glob.glob(r"C:\Program Files\ImageMagick*\magick.exe"))), None)
         or (os.name != "nt" and shutil.which("convert")))   # ImageMagick 6 bez magick; na Windows je convert.exe jiný program
    if not m:
        sys.exit("Chybí ImageMagick (příkaz magick). Nainstaluj ho (macOS: brew install imagemagick, "
                 "Windows: winget install ImageMagick.ImageMagick a restart Claude Code) a spusť nástroj znovu.")
    return m


def oblast(MAGICK, src, spec):
    """Volby ImageMagicku pro výřez oblasti x0,y0,x1,y1 (zlomky 0..1) ze snímku src."""
    x0, y0, x1, y1 = (float(v) for v in spec.split(","))
    if not (0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1):   # pixely by ImageMagick jen varoval a uložil celou stránku
        sys.exit(f"Oblast {spec} musí být zlomky 0..1 (x0 < x1, y0 < y1), ne pixely – "
                 "např. 0.1,0.25,0.9,0.6 = od 10 % do 90 % šířky a od 25 % do 60 % výšky.")
    w, h = (int(v) for v in subprocess.run([MAGICK, src + "[0]", "-auto-orient", "-format", "%w %h", "info:"],
                                            capture_output=True, text=True, check=True).stdout.split())
    return ["-crop", f"{round((x1 - x0) * w)}x{round((y1 - y0) * h)}+{round(x0 * w)}+{round(y0 * h)}", "+repage"]


def main():
    kontrast = "--kontrast" in sys.argv
    vedle = "--vedle" in sys.argv
    args = [a for a in sys.argv[1:] if a not in ("--kontrast", "--vedle")]
    druhy = None
    if "--pripoj" in args:
        i = args.index("--pripoj")
        if i + 1 >= len(args):
            sys.exit("Za --pripoj patří cesta k druhému snímku (a případně jeho oblast x0,y0,x1,y1).")
        druhy = args[i + 1:i + 3]
        args = args[:i]
    if len(args) < 2:
        sys.exit(__doc__)
    src, key = args[0], args[1]
    MAGICK = magick()
    full = os.path.join(ROOT, "zdroje", key + ".jpg")
    small = os.path.join(ROOT, "vyrezy", key + ".jpg")
    if os.path.abspath(src) in (os.path.abspath(full), os.path.abspath(small)):   # jinak by se vstup přepsal výřezem
        sys.exit(f"Vstup {src} je zároveň výstup výřezu – nástroj by ho přepsal a další oprava by ořezávala už "
                 "oříznutý obrázek. Výřez dělej ze snímku celé stránky (pracovni/…, nebo cache.py najdi <adresa>); "
                 "když máš jen tento soubor, zkopíruj ho nejdřív do pracovni/ a výřez udělej z kopie.")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    os.makedirs(os.path.dirname(small), exist_ok=True)
    cmd = [MAGICK, src, "-auto-orient"]   # fotky z mobilu: otočit podle EXIF (EXIF i s GPS pak smaže +profile, barevný profil ICC zůstane)
    if len(args) > 2:
        cmd += oblast(MAGICK, src, args[2])
    if druhy:
        src2 = druhy[0]
        if os.path.abspath(src2) in (os.path.abspath(full), os.path.abspath(small)):
            sys.exit(f"Druhý snímek {src2} je zároveň výstup výřezu – vezmi snímek celé stránky.")
        cmd = ([MAGICK, "("] + cmd[1:] + [")", "(", src2, "-auto-orient"]
               + (oblast(MAGICK, src2, druhy[1]) if len(druhy) > 1 else []) + [")"]
               + ["-background", "white", "-gravity", "center", "+append" if vedle else "-append"])
    if kontrast:
        cmd += KONTRAST
    subprocess.run(cmd + ["+profile", "!icc,*", "+set", "comment", "-quality", "90", full], check=True)
    subprocess.run([MAGICK, full, "-resize", "1800x1800>", "-quality", "85", small], check=True)
    print("uloženo:", full, "a", small, "(zvýšený kontrast – poznamenej to v přepisu)" if kontrast else "")


if __name__ == "__main__":
    main()
