#!/usr/bin/env python3
"""Osobní návštěva archivu: podklady před cestou a ukládání fotek poslaných do chatu (postup reference/badatelna.md).

Použití (z kořene projektu):
  badatelna.py priprava Zámrsk Lanškroun
      vše, co na archivu čeká: otevřené žádosti s podrobnostmi, archivni_dotazy.md, k_navratu.md. Stačí kterékoli
      ze slov, ve všech pádech; zadej archiv, jeho město i panství nebo obce, o které jde.
  badatelna.py uloz <návštěva> "<kniha>" "<strana>" <foto> … [--pozn "co na ní je, co přefotit"]
      uloží fotku do pracovni/badatelna/<návštěva>/ (narovnanou, HEIC jako JPG) a zapíše ji do fotky.md.
      <foto> = cesta, kterou má fotka u zprávy v chatu. Chat fotky zmenšuje asi na 2576 px, originál zůstává v mobilu.

Nic nestahuje. <návštěva> = datum a archiv, třeba 2027-01-11_zamrsk.
"""
import hashlib, os, re, shutil, subprocess, sys

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v_datech import DATA, ROOT, kmen, prosty  # noqa: E402

OBRAZKY = (".jpg", ".jpeg", ".png", ".heic", ".heif", ".webp", ".tif", ".tiff")
MALA = 2000   # delší strana v px; pod ní drobné písmo celé strany nejde přečíst
HLAVA = "| # | Kniha | Strana | Soubor | Rozměr | Poznámka | Otisk |\n|---|---|---|---|---|---|---|\n"


def bloky(text):
    """(nadpis, blok): řádek tabulky i se jmény sloupců, odrážka s pokračováním, nebo odstavec."""
    nadpis, hlava, blok = "", None, []

    def hotovo():
        t = "\n".join(blok).strip()
        blok.clear()
        return [(nadpis, t)] if t else []
    for r in re.sub(r"<!--.*?-->", "", text, flags=re.S).split("\n"):
        if re.match(r"#{1,2} ", r):
            yield from hotovo()
            nadpis, hlava = r.lstrip("# ").strip(), None
        elif r.startswith("|"):
            yield from hotovo()
            b = [x.strip() for x in re.split(r"(?<!\\)\|", r.strip())[1:-1]]
            if hlava is None:
                hlava = b
            elif not set("".join(b)) <= set("-: "):
                yield nadpis, " | ".join(f"{h}: {x}" for h, x in zip(hlava, b) if x)
        elif r.startswith("### "):
            yield from hotovo()
            blok.append(r)
        elif re.match(r"[-*] ", r) and not (blok and blok[0].startswith("### ")) or not r.strip():
            yield from hotovo()
            blok.append(r)
        else:
            blok.append(r)
    yield from hotovo()


def priprava(slova):
    vzory = [re.compile(r"\b" + kmen(s)) for s in re.findall(r"\w+", " ".join(slova)) if len(s) > 2]
    if not vzory:
        sys.exit("Zadej archiv, město nebo panství.")
    celkem = 0
    for soubor in ("zadosti.md", "archivni_dotazy.md", "k_navratu.md"):
        p = os.path.join(DATA, soubor)
        if not os.path.exists(p):
            continue
        with open(p, encoding="utf-8") as f:
            vse = [(n, b) for n, b in bloky(f.read()) if not prosty(n).startswith("uzavren")]
        nase = [(n, b) for n, b in vse if any(v.search(prosty(b)) for v in vzory)]
        if soubor == "zadosti.md":   # k žádosti i její podrobnosti, a naopak
            otevrene = {m[1] for n, b in vse if (m := re.match(r"#: (\w+)", b))}
            cisla = {m[1] for _, b in nase if (m := re.match(r"(?:#: |### )(\w+)", b))} & otevrene
            nase = [(n, b) for n, b in vse if (m := re.match(r"(?:#: |### )(\w+)", b)) and m[1] in cisla]
        if nase:
            print(f"## {soubor} ({len(nase)})")
            for n, b in nase:
                print(f"[{n}] {b}\n" if n else f"{b}\n")
        celkem += len(nase)
    if not celkem:
        print("Nic. Zkus město archivu, panství nebo obec.")
    return 0 if celkem else 1


def magick(*a):
    m = shutil.which("magick") or os.name != "nt" and shutil.which("convert")
    if not m:
        sys.exit("Chybí ImageMagick (macOS: brew install imagemagick, Windows: winget install ImageMagick.ImageMagick).")
    r = subprocess.run([m, *a], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"Obrázek nejde zpracovat: {r.stderr.strip()[:300]}")
    return r.stdout


def zkratka(t):
    return re.sub(r"[^a-z0-9]+", "-", prosty(t)).strip("-")[:40] or "x"


def uloz(navsteva, kniha, strana, fotky, pozn):
    if not re.fullmatch(r"[\w.-]+", navsteva) or navsteva.startswith("."):
        sys.exit("Návštěva je jen název složky bez mezer a lomítek, třeba 2027-01-11_zamrsk.")
    slozka = os.path.join(ROOT, "pracovni", "badatelna", navsteva)
    seznam = os.path.join(slozka, "fotky.md")
    text = open(seznam, encoding="utf-8").read() if os.path.exists(seznam) else f"# Fotky {navsteva}\n\n{HLAVA}"
    n = len(re.findall(r"(?m)^\| \d+ \|", text))
    for f in fotky:
        if not os.path.isfile(f):
            sys.exit(f"Soubor neexistuje: {f}")
        with open(f, "rb") as h:
            otisk = hashlib.sha256(h.read()).hexdigest()[:12]
        if f"| {otisk} |" in text:
            print(f"Už uložená: {os.path.basename(f)}")
            continue
        n += 1
        os.makedirs(slozka, exist_ok=True)
        jmeno = f"{n:03d}_{zkratka(kniha)}_{zkratka(strana)}.jpg"
        cil = os.path.join(slozka, jmeno)
        # výřezy (vyrez.py, overit.py) počítají s narovnaným obrázkem; údaje z mobilu (poloha) v něm nezůstanou
        magick(f, "-auto-orient", "-strip", "-quality", "95", cil)
        w, h = map(int, magick(cil, "-format", "%w %h", "info:").split())
        text = text.rstrip("\n") + "\n| " + " | ".join(
            x.replace("|", "/").replace("\n", " ") for x in (str(n), kniha, strana, jmeno, f"{w}×{h}", pozn or "")) + f" | {otisk} |\n"
        with open(seznam, "w", encoding="utf-8") as s:
            s.write(text)
        print(f"{os.path.relpath(cil, ROOT)} ({w}×{h})" + (
            " – MALÁ: na drobné písmo foť stranu po částech" if max(w, h) < MALA else ""))
    return 0


def main(a):
    if not a or {"-h", "--help"} & set(a):
        print(__doc__)
        return 0
    if a[0] == "priprava":
        return priprava(a[1:])
    if a[0] == "uloz":
        pozn = None
        if "--pozn" in a:
            i = a.index("--pozn")
            if i + 1 >= len(a):
                sys.exit("Za --pozn patří text.")
            pozn, a = a[i + 1], a[:i] + a[i + 2:]
        if len(a) >= 5:
            return uloz(a[1], a[2], a[3], a[4:], pozn)
    print("Neznámý příkaz, viz --help.")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
