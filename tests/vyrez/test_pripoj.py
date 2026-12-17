"""Test vyrez.py --pripoj / --vedle (zápis přes dvě stránky) – offline, vymyšlené snímky.

Z kořene repozitáře:
  python3 -I tests/vyrez/test_pripoj.py skills/rodokmen/tools
"""
import glob, os, shutil, subprocess, sys, tempfile

TOOLS = os.path.abspath(sys.argv[1])
PY = [sys.executable, "-I", "-X", "utf8"]
MAGICK = shutil.which("magick") or next(iter(glob.glob(r"C:\Program Files\ImageMagick*\magick.exe")), None) or "convert"
VYSLEDKY = []


def ma(nazev, ok, detail=""):
    VYSLEDKY.append(bool(ok))
    print(("OK  " if ok else "CHYBA ") + nazev + ("" if ok else f"\n    {detail}"))


def rozmer(f):
    out = subprocess.run([MAGICK, f, "-format", "%w %h", "info:"], capture_output=True, text=True, check=True).stdout
    return tuple(int(v) for v in out.split())


tmp = tempfile.mkdtemp(prefix="vyrez_pripoj_")
for n, w, h in (("a.jpg", 800, 400), ("b.jpg", 600, 200)):
    subprocess.run([MAGICK, "-size", f"{w}x{h}", "xc:white", os.path.join(tmp, n)], check=True)
env = dict(os.environ, RODOKMEN_PROJEKT=tmp)


def vyrez(*a):
    return subprocess.run(PY + [os.path.join(TOOLS, "vyrez.py")] + list(a), cwd=tmp, env=env,
                          capture_output=True, text=True, encoding="utf-8")


r = vyrez("a.jpg", "k1", "0,0.5,1,1", "--pripoj", "b.jpg", "0,0,1,0.5")
ma("pod sebou: šířka větší, výška součet (200 + 100)", r.returncode == 0
   and rozmer(os.path.join(tmp, "zdroje", "k1.jpg")) == (800, 300), r.stderr)
r = vyrez("a.jpg", "k2", "--pripoj", "b.jpg", "--vedle")
ma("vedle sebe: šířka součet, výška větší", r.returncode == 0
   and rozmer(os.path.join(tmp, "zdroje", "k2.jpg")) == (1400, 400), r.stderr)
r = vyrez("a.jpg", "k3", "0,0,0.5,0.5")
ma("bez --pripoj beze změny", r.returncode == 0 and rozmer(os.path.join(tmp, "zdroje", "k3.jpg")) == (400, 200), r.stderr)
r = vyrez("a.jpg", "k4", "--pripoj")
ma("--pripoj bez snímku = chyba", r.returncode != 0 and "--pripoj" in r.stderr, r.stderr)

shutil.rmtree(tmp, ignore_errors=True)
print(f"\n{sum(VYSLEDKY)}/{len(VYSLEDKY)} v pořádku")
sys.exit(0 if all(VYSLEDKY) else 1)
