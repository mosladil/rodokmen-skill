#!/usr/bin/env python3
"""Staré konverzace Claude Code k tomuto projektu: uloží jejich text a smaže je z disku. Stažené snímky nechává být.

Použití (z kořene projektu):
  konverzace.py                          seznam: velikost, kdy naposledy, jestli je otevřená
  konverzace.py uklid [--dny 1]          co by uklidil, nic nemění
  konverzace.py uklid [--dny 1] --proved uloží text do pracovni/konverzace/<datum>_<id>.tar.gz, ověří ho a teprve pak smaže

Archiv má všechno kromě obrázků, které si Claude otevřel (v přepisu jsou jako text a zaberou skoro všechno místo).
Fotky vložené uživatelem do zprávy a soubory uložené konverzací zůstanou. Otevřenou konverzaci a konverzaci mladší než
--dny (nejméně 1) nechá být. Ve smazané konverzaci už nejde pokračovat.
Nápad: uklid.py (OPlevka, PR #365 originálu).
"""
import glob, hashlib, json, os, re, shutil, sys, tarfile, tempfile, time

for _s in (sys.stdout, sys.stderr):   # UTF-8 výstup i na Windows
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

ROOT = os.path.realpath(os.environ.get("RODOKMEN_PROJEKT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CLAUDE = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(os.path.expanduser("~"), ".claude")
SLOZKA = os.path.join(CLAUDE, "projects", re.sub(r"[^A-Za-z0-9]", "-", ROOT))
ARCHIV = os.path.join(ROOT, "pracovni", "konverzace")
OBRAZEK = re.compile(rb'"(?:/9j/|iVBOR|R0lGOD|UklGR)[A-Za-z0-9+/=]{2000,}"')   # JPG, PNG, GIF, WebP


def velikost(n):
    return (f"{n / 1e9:.1f} GB" if n >= 1e9 else f"{n / 1e6:.1f} MB").replace(".", ",")


def casti(sid):
    """Přepis konverzace a soubory z její složky (pomocníci, výstupy nástrojů)."""
    return [os.path.join(SLOZKA, sid + ".jsonl")] + sorted(
        os.path.join(d, f) for d, _, fs in os.walk(os.path.join(SLOZKA, sid)) for f in fs)


def otevrene():
    ids = {os.environ.get("CLAUDE_CODE_SESSION_ID")}
    for p in glob.glob(os.path.join(CLAUDE, "sessions", "*.json")):
        try:
            with open(p, encoding="utf-8") as f:
                ids.add(json.load(f).get("sessionId"))
        except (OSError, ValueError, AttributeError):
            sys.exit(f"Nejde zjistit, které konverzace jsou otevřené ({p}). Nic nemažu.")
    return ids


def zacatek(sid):
    """(datum, složka) ze začátku přepisu."""
    datum = cwd = None
    with open(os.path.join(SLOZKA, sid + ".jsonl"), encoding="utf-8", errors="replace") as f:
        for i, radek in enumerate(f):
            try:
                d = json.loads(radek)
            except ValueError:
                d = {}
            datum, cwd = datum or str(d.get("timestamp") or "")[:10], cwd or d.get("cwd")
            if (datum and cwd) or i > 200:
                break
    return datum or "neznamo", cwd


def nase(cwd):
    """Jméno složky přepisů je stejné třeba pro „a-b“ a „a/b“, proto rozhoduje složka zapsaná v přepisu."""
    return bool(cwd) and (os.path.realpath(cwd) + os.sep).startswith(ROOT + os.sep)


def od_uzivatele(radek):
    """Je v řádku fotka vložená přímo do zprávy?"""
    if b'"image"' not in radek:
        return False
    try:
        d = json.loads(radek)
        obsah = d["message"]["content"] if d.get("type") == "user" else None
    except (ValueError, KeyError, TypeError):
        return False
    return isinstance(obsah, list) and any(isinstance(b, dict) and b.get("type") == "image" for b in obsah)


def kousky(p):
    """Obsah souboru tak, jak patří do archivu."""
    with open(p, "rb") as f:
        if not p.endswith(".jsonl"):
            yield from iter(lambda: f.read(1 << 20), b"")
            return
        for radek in f:
            yield radek if len(radek) < 2000 or od_uzivatele(radek) else OBRAZEK.sub(b'"[obrazek vynechan]"', radek)


def otisk(data):
    h = hashlib.sha256()
    for x in data:
        h.update(x)
    return h.hexdigest()


def jmeno(p):
    return os.path.relpath(p, SLOZKA).replace(os.sep, "/")


def uloz(sid, cil):
    with tarfile.open(cil + ".tmp", "w:gz", compresslevel=6) as t:
        for p in casti(sid):
            with tempfile.TemporaryFile(dir=ARCHIV) as f:
                for x in kousky(p):
                    f.write(x)
                info = tarfile.TarInfo(jmeno(p))
                info.size, info.mtime = f.tell(), int(os.path.getmtime(p))
                f.seek(0)
                t.addfile(info, f)
    os.replace(cil + ".tmp", cil)


def chyba(sid, cil):
    """None, když je v archivu každý soubor konverzace a jeho obsah se shoduje s tím, co je teď na disku."""
    v_archivu = {}
    try:
        with tarfile.open(cil, "r:gz") as t:
            for m in t:
                f = t.extractfile(m)
                v_archivu[m.name] = otisk(iter(lambda: f.read(1 << 20), b""))
    except (OSError, EOFError, tarfile.TarError) as e:
        return f"archiv nejde přečíst ({e})"
    for p in casti(sid):
        if v_archivu.get(jmeno(p)) != otisk(kousky(p)):
            return f"v archivu nesedí {jmeno(p)}"
    return None


def stav(sid):
    return {p: (os.path.getsize(p), os.path.getmtime(p)) for p in casti(sid)}


def main(a):
    if a and a[0] in ("-h", "--help"):
        return print(__doc__)
    dny, proved = 1, "--proved" in a
    a = [x for x in a if x != "--proved"]
    if "--dny" in a:
        i = a.index("--dny")
        if not "".join(a[i + 1:i + 2]).isdigit():
            sys.exit(__doc__)
        dny = max(1, int(a[i + 1]))
        del a[i:i + 2]
    if a not in ([], ["uklid"]) or (not a and proved):
        sys.exit(__doc__)
    zive, k_uklidu, celkem = otevrene(), [], 0
    for sid in sorted((os.path.basename(p)[:-6] for p in glob.glob(os.path.join(glob.escape(SLOZKA), "*.jsonl"))), key=lambda s: zacatek(s)[0]):
        soubory = stav(sid)
        kolik, naposledy = sum(v for v, _ in soubory.values()), max(m for _, m in soubory.values())
        datum, cwd = zacatek(sid)
        proc = ("otevřená" if sid in zive else "patří jiné složce" if not nase(cwd) else
                "čerstvá" if time.time() - naposledy < dny * 86400 else "")
        if not proc:
            k_uklidu.append((sid, datum))
            celkem += kolik
        print(f"  {sid[:8]}  od {datum}, naposledy {time.strftime('%Y-%m-%d', time.localtime(naposledy))}  {velikost(kolik):>9}  {proc or 'jde uklidit'}")
    print(f"Jde uklidit: {len(k_uklidu)}, {velikost(celkem)}")
    if not a or not k_uklidu:
        return
    if not proved:
        return print("Nic se nezměnilo. Uložit text a smazat: přidej --proved (se souhlasem uživatele).")
    os.makedirs(ARCHIV, exist_ok=True)
    uvolneno = zabrano = potize = 0
    for sid, datum in k_uklidu:
        cil, pred = os.path.join(ARCHIV, f"{datum}_{sid}.tar.gz"), stav(sid)
        uloz(sid, cil)
        potiz = chyba(sid, cil) or ("konverzace se mezitím změnila" if stav(sid) != pred or sid in otevrene() else None)
        if potiz:
            potize += 1
            print(f"  {sid[:8]}  NESMAZÁNO: {potiz}")
            continue
        os.remove(os.path.join(SLOZKA, sid + ".jsonl"))
        if os.path.isdir(os.path.join(SLOZKA, sid)):
            shutil.rmtree(os.path.join(SLOZKA, sid))
        uvolneno += sum(v for v, _ in pred.values())
        zabrano += os.path.getsize(cil)
        print(f"  {sid[:8]}  hotovo, text {velikost(os.path.getsize(cil))}", flush=True)
    print(f"Uvolněno {velikost(uvolneno)}, texty zabraly {velikost(zabrano)} v pracovni/konverzace/.")
    if potize:
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
