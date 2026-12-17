"""Test davka_zapisu.py (dávkový zápis) – offline na dočasném projektu s vymyšlenými snímky.

Z kořene repozitáře:
  python3 -I tests/davka/test_davka.py skills/rodokmen/tools
Snímky „soubor“ (bez Porta fontium); ověří výřez, připojení druhé stránky, záznam, přepis, rámeček,
--zkouska (nic nezapíše) a --jen. Potřebuje ImageMagick.
"""
import glob, json, os, shutil, subprocess, sys, tempfile

TOOLS = os.path.abspath(sys.argv[1])
PY = [sys.executable, "-I", "-X", "utf8"]
MAGICK = shutil.which("magick") or next(iter(glob.glob(r"C:\Program Files\ImageMagick*\magick.exe")), None) or "convert"
VYSLEDKY = []


def ma(nazev, ok, detail=""):
    VYSLEDKY.append(bool(ok))
    print(("OK  " if ok else "CHYBA ") + nazev + ("" if ok else f"\n    {str(detail)[:800]}"))


def rozmer(f):
    out = subprocess.run([MAGICK, f, "-format", "%w %h", "info:"], capture_output=True, text=True, check=True).stdout
    return tuple(int(v) for v in out.split())


def projekt():
    tmp = tempfile.mkdtemp(prefix="davka_")
    os.makedirs(os.path.join(tmp, "tools"))
    for n in ("davka_zapisu.py", "vyrez.py", "zapis.py", "ramecek.py"):
        shutil.copy(os.path.join(TOOLS, n), os.path.join(tmp, "tools", n))
    os.makedirs(os.path.join(tmp, "data"))
    os.makedirs(os.path.join(tmp, "pracovni"))
    for n, obsah in (("zaznamy.json", "[]"), ("prepisy.json", "{}"), ("zvyrazneni.json", "{}"), ("svazky.json", "{}")):
        open(os.path.join(tmp, "data", n), "w", encoding="utf-8").write(obsah + "\n")
    for n, w, h in (("s1.jpg", 1000, 800), ("s2.jpg", 1000, 600)):
        subprocess.run([MAGICK, "-size", f"{w}x{h}", "xc:white", "-draw", "line 100,100 900,700",
                        os.path.join(tmp, "pracovni", n)], check=True)
    return tmp


def spust(tmp, *args):
    env = dict(os.environ, RODOKMEN_PROJEKT=tmp)
    return subprocess.run(PY + [os.path.join(tmp, "tools", "davka_zapisu.py")] + list(args), cwd=tmp, env=env,
                          capture_output=True, text=True, encoding="utf-8")


tmp = projekt()
davka = [
    {"klic": "novakov_krest_jan_novak_1850", "soubor": "pracovni/s1.jpg", "vyrez": "0,0.5,1,1",
     "zaznam": {"druh": "N", "datum": "1. 1. 1850", "nazev": "Křest Jana Nováka"},
     "prepis": {"orig": "Joannes Nowak"}, "ramecek": ["0.1,0.1,0.9,0.9"]},
    {"klic": "novakov_oddani_jan_novak_1875", "soubor": "pracovni/s1.jpg", "vyrez": "0,0.75,1,1",
     "pripoj": {"soubor": "pracovni/s2.jpg", "vyrez": "0,0,1,0.5"},
     "zaznam": {"druh": "O", "datum": "2. 2. 1875", "nazev": "Sňatek Jana Nováka"}},
]
json.dump(davka, open(os.path.join(tmp, "pracovni", "davka.json"), "w", encoding="utf-8"), ensure_ascii=False)

r = spust(tmp, "pracovni/davka.json", "--zkouska")
ma("--zkouska projde", r.returncode == 0, r.stdout + r.stderr)
ma("--zkouska nic nezapíše", json.load(open(os.path.join(tmp, "data", "zaznamy.json"), encoding="utf-8")) == []
   and not os.path.exists(os.path.join(tmp, "zdroje")))

r = spust(tmp, "pracovni/davka.json")
ma("dávka projde", r.returncode == 0, r.stdout + r.stderr)
z = json.load(open(os.path.join(tmp, "data", "zaznamy.json"), encoding="utf-8"))
ma("dva záznamy s klíčem jako prvním polem", [list(e)[0] for e in z] == ["klic", "klic"] and len(z) == 2, z)
p = json.load(open(os.path.join(tmp, "data", "prepisy.json"), encoding="utf-8"))
ma("přepis u prvního zápisu", p.get("novakov_krest_jan_novak_1850", {}).get("orig") == "Joannes Nowak", p)
zv = json.load(open(os.path.join(tmp, "data", "zvyrazneni.json"), encoding="utf-8"))
ma("rámeček zapsán", "novakov_krest_jan_novak_1850" in zv, zv)
ma("výřez = spodní polovina", rozmer(os.path.join(tmp, "zdroje", "novakov_krest_jan_novak_1850.jpg")) == (1000, 400))
ma("připojená stránka pod výřezem (200 + 300 px)",
   rozmer(os.path.join(tmp, "zdroje", "novakov_oddani_jan_novak_1875.jpg")) == (1000, 500),
   rozmer(os.path.join(tmp, "zdroje", "novakov_oddani_jan_novak_1875.jpg")))

davka[1]["zaznam"]["datum"] = "3. 2. 1875"
json.dump(davka, open(os.path.join(tmp, "pracovni", "davka.json"), "w", encoding="utf-8"), ensure_ascii=False)
r = spust(tmp, "pracovni/davka.json", "--jen", "novakov_oddani_jan_novak_1875")
z = json.load(open(os.path.join(tmp, "data", "zaznamy.json"), encoding="utf-8"))
ma("--jen nahradí jeden zápis, nic nezdvojí", r.returncode == 0 and len(z) == 2
   and z[1]["datum"] == "3. 2. 1875", r.stdout + r.stderr)

json.dump([{"klic": "x", "zaznam": {}}], open(os.path.join(tmp, "pracovni", "spatna.json"), "w", encoding="utf-8"))
r = spust(tmp, "pracovni/spatna.json")
ma("zápis bez snímku skončí srozumitelnou chybou", r.returncode != 0 and "soubor" in r.stderr, r.stderr)

shutil.rmtree(tmp, ignore_errors=True)
print(f"\n{sum(VYSLEDKY)}/{len(VYSLEDKY)} v pořádku")
sys.exit(0 if all(VYSLEDKY) else 1)
