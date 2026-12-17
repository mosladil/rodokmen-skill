#!/usr/bin/env python3
"""Dávkový zápis nálezů: pro každý zápis z jednoho souboru udělá celý řetězec – svazek (chybí-li), snímek,
výřez, záznam s odkazem, přepis, rámeček a odkaz z osoby. Nahrazuje ručně psané smyčky přes několik nástrojů.

Použití (z kořene projektu):
  davka_zapisu.py <davka.json> [--zkouska] [--jen <klíč> …]
    davka.json  seznam zápisů (objekty JSON), viz níže; napiš ho nástrojem Write do pracovni/
    --zkouska   jen vypíše příkazy, nic nestáhne ani nezapíše
    --jen       zpracuje jen uvedené klíče (oprava jednoho zápisu bez opakování ostatních)

Jeden zápis:
  {
    "klic": "<obec>_krest_jan_novak_1850",          povinné – klíč zápisu (zdroje/ a vyrezy/<klic>.jpg)
    "pf": "<kniha>", "snimek": 106,                 snímek z Porta fontium (stáhne se, doplní svazek pf_<kniha>,
                                                    pole svazek, snimek a odkaz v záznamu, nejsou-li uvedená)
    "soubor": "pracovni/snimek.jpg",                … nebo snímek z jiného portálu (místo pf)
    "vyrez": "x0,y0,x1,y1",                         oblast zápisu (zlomky 0..1), bez ní celá stránka
    "pripoj": {"pf": "<kniha>", "snimek": 107, "vyrez": "…"}  nebo {"soubor": "…", "vyrez": "…"}
                                                    zápis pokračuje na další stránce (vyrez.py --pripoj)
    "vedle": false, "kontrast": false,              volby vyrez.py (--vedle, --kontrast)
    "zaznam": {…} nebo "pracovni/z.json",           položka data/zaznamy.json (klic doplní nástroj)
    "prepis": {…} nebo "pracovni/p.json",           položka data/prepisy.json (nepovinné)
    "ramecek": ["x0,y0,x1,y1", …],                  rámeček na výřezu (nepovinné; pak si prohlédni
                                                    pracovni/ramecek_<klic>.jpg)
    "osoby": [12, "Novák Josef"]                    zapis.py odkaz – osoby, které zápis dokládá (nepovinné)
  }
Zápisy se zpracují v pořadí; při chybě nástroj skončí a vypíše, které klíče jsou hotové (opakování je bezpečné:
zapis.py položku se stejným klíčem nahradí). Síť jen přes portafontium.py (má brzdu slusne.py).
"""
import json, os, subprocess, sys
for _s in (sys.stdout, sys.stderr):   # UTF-8 výstup i na Windows bez -X utf8
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("RODOKMEN_PROJEKT") or os.path.dirname(TOOLS)
PRAC = os.path.join(ROOT, "pracovni", "davka")
PY = [sys.executable, "-I"]
ZKOUSKA = False


def spust(nastroj, *args, vstup=None, vystup=False):
    cmd = PY + [os.path.join(TOOLS, nastroj)] + [str(a) for a in args]
    print("  $", nastroj, *args, flush=True)
    if ZKOUSKA:
        return "https://…" if vystup else ""
    r = subprocess.run(cmd, input=vstup, text=True, encoding="utf-8", cwd=ROOT,
                       capture_output=vystup)
    if r.returncode:
        if vystup:
            sys.stderr.write((r.stdout or "") + (r.stderr or ""))
        raise RuntimeError(f"{nastroj} skončil chybou ({r.returncode})")
    return r.stdout if vystup else ""


def nacti(x, co, klic):
    if x is None:
        return None
    if isinstance(x, dict):
        return dict(x)
    if isinstance(x, str):
        with open(os.path.join(ROOT, x), encoding="utf-8-sig") as f:
            return json.load(f)
    sys.exit(f"{klic}: „{co}“ musí být objekt JSON nebo cesta k souboru")


def svazky():
    p = os.path.join(ROOT, "data", "svazky.json")
    return json.load(open(p, encoding="utf-8-sig")) if os.path.exists(p) else {}


def klic_svazku(kniha):
    """Klíč svazku v data/svazky.json, jak ho zapisuje portafontium.py svazek (i dřívější tvar pf_amtsbuch_…)."""
    k = "pf_" + kniha.strip("/").replace("/", "_")
    d = svazky()
    return "pf_amtsbuch_" + k[3:] if k not in d and "pf_amtsbuch_" + k[3:] in d else k


def snimek(z, klic, pripona=""):
    """Cesta ke snímku stránky: soubor, nebo stažení z Porta fontium do pracovni/davka/."""
    if z.get("soubor"):
        return z["soubor"]
    if not z.get("pf") or not z.get("snimek"):
        sys.exit(f"{klic}: chybí „soubor“, nebo „pf“ a „snimek“{pripona}")
    if klic_svazku(z["pf"]) not in svazky():
        spust("portafontium.py", "svazek", z["pf"])
    out = os.path.join("pracovni", "davka", f"{z['pf'].replace('/', '_')}_{z['snimek']}.jpg")
    if not os.path.exists(os.path.join(ROOT, out)):
        spust("portafontium.py", "snimek", z["pf"], z["snimek"], out)
    return out


def jeden(z):
    klic = z.get("klic") or sys.exit(f"zápis bez „klic“: {json.dumps(z, ensure_ascii=False)[:200]}")
    print(f"== {klic}", flush=True)
    zaznam = nacti(z.get("zaznam"), "zaznam", klic)
    prepis = nacti(z.get("prepis"), "prepis", klic)
    if zaznam is None:
        sys.exit(f"{klic}: chybí „zaznam“")
    src = snimek(z, klic)
    args = [src, klic] + ([z["vyrez"]] if z.get("vyrez") else [])
    if z.get("pripoj"):
        p = z["pripoj"]
        args += ["--pripoj", snimek(p, klic, " v „pripoj“")] + ([p["vyrez"]] if p.get("vyrez") else [])
    args += (["--vedle"] if z.get("vedle") else []) + (["--kontrast"] if z.get("kontrast") else [])
    spust("vyrez.py", *args)
    if z.get("pf"):
        zaznam.setdefault("svazek", klic_svazku(z["pf"]))
        zaznam.setdefault("snimek", z["snimek"])
        if "odkaz" not in zaznam:
            zaznam["odkaz"] = spust("portafontium.py", "link", z["pf"], z["snimek"], vystup=True).strip().splitlines()[-1]
    zaznam["klic"] = klic
    spust("zapis.py", "zaznamy", klic, "-", vstup=json.dumps(zaznam, ensure_ascii=False))
    if prepis is not None:
        spust("zapis.py", "prepisy", klic, "-", vstup=json.dumps(prepis, ensure_ascii=False))
    if z.get("ramecek"):
        spust("ramecek.py", klic, *z["ramecek"])
    for o in z.get("osoby", []):
        spust("zapis.py", "odkaz", o, klic)
    return klic


def main():
    global ZKOUSKA
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        sys.exit(__doc__.strip())
    ZKOUSKA = "--zkouska" in a
    jen = set(a[a.index("--jen") + 1:]) if "--jen" in a else None
    with open(os.path.join(ROOT, a[0]) if not os.path.isabs(a[0]) else a[0], encoding="utf-8-sig") as f:
        davka = json.load(f)
    if not isinstance(davka, list):
        sys.exit("Dávka musí být seznam zápisů [ {…}, {…} ].")
    if jen:
        davka = [z for z in davka if z.get("klic") in jen]
        if not davka:
            sys.exit("Žádný z klíčů za --jen v dávce není.")
    os.makedirs(PRAC, exist_ok=True)
    hotovo = []
    try:
        for z in davka:
            hotovo.append(jeden(z))
    except RuntimeError as e:
        sys.exit(f"\nCHYBA: {e}\nHotovo {len(hotovo)} z {len(davka)}: {', '.join(hotovo) or '–'}\n"
                 "Po opravě spusť znovu (s --jen <klíč> jen zbývající).")
    print(f"\nHotovo: {len(hotovo)} z {len(davka)} zápisů" + (" (zkouška – nic se nezapsalo)" if ZKOUSKA else "")
          + ". Prohlédni rámečky pracovni/ramecek_<klíč>.jpg a výřezy vyrezy/<klíč>.jpg.")


if __name__ == "__main__":
    main()
