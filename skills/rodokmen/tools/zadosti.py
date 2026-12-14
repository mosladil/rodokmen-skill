#!/usr/bin/env python3
"""Žádosti archivům, matričním úřadům a obcím – kontrola a přehled `data/zadosti.md`.

`data/zadosti.md` je jediný zdroj (formát v reference/zadosti.md): tabulky Otevřené / Odloženo / Uzavřené, jeden řádek
na žádost. Volitelné sloupce: Kanál (datová schránka, e-mail, pošta…) a Čeká na (čísla žádostí, na jejichž odpověď tahle
čeká). Volitelný oddíl `## Podrobnosti` s blokem `### <#> <název>` a řádky `- **Proč:** …`, `- **Žádáme:** …`,
`- **Souvisí:** 3, 5`, `- **Nahrazeno:** 7`, `- **Lhůta:** …`, `- **Poplatek:** …`, `- **Přílohy:** …`, `- **Poznámka:** …`.

Použití (z kořene projektu):
  python3 -I tools/zadosti.py kontrola     -> chyby (neznámá čísla v „Čeká na“, dvojí čísla) a upozornění
                                              (e-mail nebo telefon v souboru, odesláno bez odpovědi > 30 dní,
                                              dvě otevřené žádosti na tutéž instituci bez vazby „Čeká na“)
  python3 -I tools/zadosti.py prehled      -> co poslat hned, co čeká na jinou odpověď, co je odesláno

Web: stránka /zadosti/ (plán, závislosti, karty) jen když je ve data/web.json "zadosti_na_webu": true; podklad pro ni
vyrábí export_web.py touto knihovnou (funkce pro_web). Kontakty žadatele do data/zadosti.md nepatří (jen do konceptů
v pracovni/zadosti/); e-maily a telefony export z webových údajů vynechá.
"""
import datetime, os, re, sys

ROOT = os.environ.get("RODOKMEN_PROJEKT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "data", "zadosti.md")

SEKCE = {"otevřené": "otevrene", "otevrene": "otevrene", "odloženo": "odlozeno", "odlozeno": "odlozeno",
         "odložené": "odlozeno", "uzavřené": "uzavrene", "uzavrene": "uzavrene"}
SLOUPCE = {"#": "id", "č.": "id", "komu": "komu", "co": "co", "pro koho": "pro_koho", "kanál": "kanal", "kanal": "kanal",
           "odesláno": "odeslano", "odeslano": "odeslano", "stav": "stav", "čeká na": "ceka_na", "ceka na": "ceka_na",
           "koncept / podklady": "koncept", "koncept": "koncept", "podklady": "koncept"}
POLE = {"proč": "proc", "proc": "proc", "žádáme": "zadame", "zadame": "zadame", "souvisí": "souvisi",
        "souvisi": "souvisi", "nahrazeno": "nahrazeno", "lhůta": "lhuta", "lhuta": "lhuta", "poplatek": "poplatek",
        "přílohy": "prilohy", "prilohy": "prilohy", "poznámka": "poznamky", "poznamka": "poznamky"}
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
TELEFON = re.compile(r"(?<![\d.])(\+\d{3} ?)?\d{3} ?\d{3} ?\d{3}(?![\d.])")

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")


def _cisla(text):
    """„3, 5“ / „č. 3 a 5“ / „—“ -> ['3', '5'] (čísla žádostí jako text, bez úvodních nul navíc)."""
    return [c.lstrip("0") or "0" for c in re.findall(r"\d+", text or "")]


def _bunky(radek):
    radek = radek.strip()
    if radek.startswith("|"):
        radek = radek[1:]
    if radek.endswith("|"):
        radek = radek[:-1]
    return [b.strip() for b in radek.split("|")]


def druh(z):
    """Kam žádost patří: koncept / odeslano / krok (odpověď s dalším krokem) / odlozeno / uzavrena."""
    stav = (z.get("stav") or "").lower()
    if z["sekce"] == "uzavrene" or re.search(r"vyřízen|vyrizen|zamítnut|zamitnut|opuštěn|opusten|nahrazen|zrušen|zrusen", stav):
        return "uzavrena"
    if z["sekce"] == "odlozeno":
        return "odlozeno"
    if re.search(r"čeká na úhrad|ceka na uhrad|doplnit|odpověď|odpoved|zpracovat|zaplatit", stav):
        return "krok"
    if z.get("odeslano") or re.search(r"odeslán|odeslan|čeká se|ceka se", stav):
        return "odeslano"
    return "koncept"


HOTOVO = {"krok", "uzavrena"}   # na tuhle žádost už přišla odpověď – závislé žádosti mohou jít


def nacti(path=PATH):
    """Vrátí (žádosti, chyby). Žádost = dict s klíči sloupců + sekce, podrobnosti (proc, zadame, …)."""
    if not os.path.exists(path):
        return [], []
    text = open(path, encoding="utf-8-sig").read()
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    zadosti, chyby, sekce, hlavicka, detail = [], [], None, None, None
    by_id = {}
    for radek in text.splitlines():
        if radek.startswith("## "):
            nazev = radek[3:].strip().lower()
            sekce = SEKCE.get(nazev, "podrobnosti" if nazev.startswith("podrobnost") else None)
            hlavicka, detail = None, None
            continue
        if sekce == "podrobnosti":
            m = re.match(r"###\s+#?(\d+)\b\s*[–—-]?\s*(.*)", radek)
            if m:
                detail = by_id.get(m.group(1).lstrip("0") or "0")
                if detail is None:
                    chyby.append(f"Podrobnosti k neznámé žádosti {m.group(1)}")
                elif m.group(2).strip() and not detail.get("nazev"):
                    detail["nazev"] = m.group(2).strip()
                continue
            m = re.match(r"\s*[-*]\s+\*\*([^*:]+):?\*\*:?\s*(.*)", radek)
            if m and detail is not None:
                klic = POLE.get(m.group(1).strip().lower())
                hodnota = m.group(2).strip()
                if klic in ("zadame", "poznamky", "prilohy"):
                    detail.setdefault(klic, []).append(hodnota)
                elif klic in ("souvisi",):
                    detail[klic] = _cisla(hodnota)
                elif klic == "nahrazeno":
                    detail[klic] = (_cisla(hodnota) or [""])[0]
                elif klic:
                    detail[klic] = hodnota
            continue
        if sekce not in ("otevrene", "odlozeno", "uzavrene") or not radek.strip().startswith("|"):
            continue
        bunky = _bunky(radek)
        if hlavicka is None:
            hlavicka = [SLOUPCE.get(b.lower(), b.lower()) for b in bunky]
            continue
        if all(re.fullmatch(r":?-{2,}:?", b or "--") for b in bunky):
            continue
        z = {k: v for k, v in zip(hlavicka, bunky)}
        z["sekce"] = sekce
        zid = (_cisla(z.get("id", "")) or [""])[0]
        if not zid:
            chyby.append(f"řádek bez čísla žádosti: {radek.strip()[:60]}")
            continue
        if zid in by_id:
            chyby.append(f"číslo žádosti {zid} je dvakrát")
            continue
        z["id"] = zid
        z["ceka_na"] = _cisla(z.get("ceka_na", ""))
        by_id[zid] = z
        zadosti.append(z)
    for z in zadosti:
        for c in z["ceka_na"] + z.get("souvisi", []) + ([z["nahrazeno"]] if z.get("nahrazeno") else []):
            if c not in by_id:
                chyby.append(f"žádost {z['id']}: odkaz na neexistující žádost {c}")
        z["druh"] = druh(z)
    for z in zadosti:
        z["blokuje"] = [c for c in z["ceka_na"] if c in by_id and by_id[c]["druh"] not in HOTOVO]
    return zadosti, chyby


def _datum(text):
    m = re.search(r"(\d{1,2})\.\s*(\d{1,2})\.\s*(\d{4})", text or "") or None
    if m:
        return datetime.date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", text or "")
    return datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else None


def kontrola(path=PATH, dnes=None):
    zadosti, chyby = nacti(path)
    upoz = []
    text = open(path, encoding="utf-8-sig").read() if os.path.exists(path) else ""
    if EMAIL.search(text):
        upoz.append("v data/zadosti.md je e-mailová adresa – vaše kontakty patří jen do konceptů v pracovni/zadosti/ "
                    "(adresa úřadu nevadí; na web se e-maily nedostanou)")
    if TELEFON.search(text):
        upoz.append("v data/zadosti.md je číslo podobné telefonu – vaše kontakty patří jen do konceptů v pracovni/zadosti/")
    dnes = dnes or datetime.date.today()
    otevrene = [z for z in zadosti if z["druh"] in ("koncept", "odeslano", "krok")]
    podle_komu = {}
    for z in otevrene:
        klic = re.sub(r"\s+", " ", re.sub(r"\(.*?\)", "", z.get("komu", ""))).strip(" –—-").lower()   # celé „Komu“ (oddělení se liší)
        if klic:
            podle_komu.setdefault(klic, []).append(z)
    for klic, zz in podle_komu.items():
        for i, a in enumerate(zz):
            for b in zz[i + 1:]:
                if a["id"] in b["ceka_na"] or b["id"] in a["ceka_na"]:
                    continue
                upoz.append(f"{a.get('komu', '')}: dvě otevřené žádosti ({a['id']} a {b['id']}) – neodeslané slouč, "
                            f"jinak u novější nastav „Čeká na“ (na jednu instituci nanejvýš jedna otevřená)")
    for z in zadosti:
        d = _datum(z.get("odeslano"))
        if z["druh"] == "odeslano" and d and (dnes - d).days > 30:
            upoz.append(f"žádost {z['id']} ({z.get('komu', '')}) je odeslaná {(dnes - d).days} dní bez odpovědi – připomenout")
    return zadosti, chyby, upoz


def prehled(zadosti):
    skupiny = [("POSLAT HNED (nic neblokuje)", lambda z: z["druh"] == "koncept" and not z["blokuje"]),
               ("ČEKÁ NA ODPOVĚĎ JINÉ ŽÁDOSTI", lambda z: z["druh"] == "koncept" and z["blokuje"]),
               ("ODESLÁNO – ČEKÁ SE", lambda z: z["druh"] == "odeslano"),
               ("ODPOVĚĎ – DALŠÍ KROK", lambda z: z["druh"] == "krok"),
               ("ODLOŽENO", lambda z: z["druh"] == "odlozeno")]
    out = []
    for nadpis, f in skupiny:
        zz = [z for z in zadosti if f(z)]
        if not zz:
            continue
        out.append(f"=== {nadpis} ({len(zz)}) ===")
        for z in zz:
            extra = [f"čeká na {', '.join(z['blokuje'])}"] if z["blokuje"] else []
            if z.get("odeslano"):
                extra.append(f"odesláno {z['odeslano']}")
            nazev = z.get("nazev") or z.get("co", "")
            out.append(f"{z['id']:>3}  {nazev} – {z.get('komu', '')}" + (f"  [{'; '.join(extra)}]" if extra else ""))
            if z.get("kanal"):
                out.append(f"     {z['kanal']}")
        out.append("")
    uzavrene = [z["id"] for z in zadosti if z["druh"] == "uzavrena"]
    if uzavrene:
        out.append(f"Uzavřené: {', '.join(uzavrene)}")
    return "\n".join(out)


def _bez_kontaktu(v):
    if isinstance(v, list):
        return [_bez_kontaktu(x) for x in v]
    if isinstance(v, str):
        return TELEFON.sub("…", EMAIL.sub("…", v))
    return v


def pro_web(path=PATH, osoby=None):
    """Podklad pro stránku /zadosti/: seznam žádostí bez konceptů a kontaktů.
    osoby: {Kekulé: (slug, jméno)} – čísla v „Pro koho“ se převedou na odkazy."""
    zadosti, _ = nacti(path)
    out = []
    for z in zadosti:
        w = {k: _bez_kontaktu(v) for k, v in z.items() if k not in ("koncept",)}
        lidi = []
        for kus in re.split(r"[,;]", z.get("pro_koho", "")):
            kus = kus.strip()
            m = re.fullmatch(r"(?:č\.\s*)?(\d+)", kus)
            if m and osoby and int(m.group(1)) in osoby:
                slug, jmeno = osoby[int(m.group(1))]
                lidi.append(dict(slug=slug, name=jmeno))
            elif kus:
                lidi.append(dict(slug="", name=_bez_kontaktu(kus)))
        w["osoby"] = lidi
        out.append(w)
    aktualizovano = datetime.date.fromtimestamp(os.path.getmtime(path)).isoformat() if os.path.exists(path) else ""
    return out, aktualizovano


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__.strip())
        return 0
    if argv[0] == "kontrola":
        zadosti, chyby, upoz = kontrola()
        for u in upoz:
            print("upozornění:", u)
        for c in chyby:
            print("CHYBA:", c)
        print(f"{len(zadosti)} žádostí; " + ("v pořádku." if not chyby else f"{len(chyby)} chyb."))
        return 1 if chyby else 0
    if argv[0] == "prehled":
        zadosti, chyby = nacti()
        print(prehled(zadosti) or "Žádné žádosti.")
        for c in chyby:
            print("CHYBA:", c)
        return 0
    print(__doc__.strip())
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
