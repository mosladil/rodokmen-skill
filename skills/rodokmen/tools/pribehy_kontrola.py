#!/usr/bin/env python3
"""Hlídá, jestli příběhy (data/pribeh.md a web.json -> dalsi_pribehy) odpovídají datům.

Spouštět po `npm run data`:
  python3 -I tools/pribehy_kontrola.py            vypíše změny u osob, na které příběhy odkazují (kód 1 = něco se změnilo)
  python3 -I tools/pribehy_kontrola.py --schval   příběhy jsou přečtené a upravené, uložit stav (data/pribehy_stav.json)
Vždy upozorní i na odstavec, který začíná datem („20. prosince 1943 …“): web by ho ukázal jako číslovaný seznam.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
STAV = os.path.join(DATA, "pribehy_stav.json")
POLE = ("name", "years", "status", "note", "father", "mother", "spouse")


def nacti(p):
    with open(p, encoding="utf-8-sig") as f:
        return json.load(f)


DATUM = re.compile(r"\s{0,3}(?:>\s*)*(\d{1,2})\.\s+(?:led|únor|břez|dub|květ|červ|srp|září|říj|listopad|prosin|\d{1,2}\.|[12]\d{3}\b)", re.I)


def data_na_zacatku(text):
    """Řádky, které markdown kvůli datu na začátku odstavce vykreslí jako číslovaný seznam (uvnitř odstavce to dělá jen „1.“)."""
    out, pred = [], ""
    for i, radek in enumerate(text.splitlines(), 1):
        m = DATUM.match(radek)
        if m and (not pred.strip(" >") or pred.startswith("#") or m[1] == "1"):
            out.append((i, radek.strip()))
        pred = radek
    return out


def main():
    site = nacti(os.path.join(ROOT, "web", "src", "data", "site.json"))
    lide = site["people"]
    soubory = ["pribeh.md"] + [d["soubor"] for d in nacti(os.path.join(DATA, "web.json")).get("dalsi_pribehy", [])]
    ted, chyby = {}, 0
    for s in soubory:
        cesta = os.path.join(DATA, s)
        if not os.path.exists(cesta):
            continue
        with open(cesta, encoding="utf-8-sig") as f:
            text = f.read()
        slugy = sorted(set(re.findall(r"/osoba/([^/)#]+)/", text)))
        for i, radek in data_na_zacatku(text):
            print(f"POZOR {s}, řádek {i}: „{radek[:50]}“ začíná datem a na webu bude číslovaný seznam. Napiš třeba „Dne {radek.lstrip('> ')[:12]}…“")
        ted[s] = {}
        for slug in slugy:
            p = lide.get(slug)
            if not p:
                print(f"CHYBA {s}: osoba {slug} v datech není")
                chyby += 1
                continue
            o = {k: p.get(k) for k in POLE}
            o["fakta"] = list(p.get("facts", [])) + [f"{x['name']}: {x['text']}" for x in p.get("side", [])]
            ted[s][slug] = o
    if chyby:
        return 2
    if "--schval" in sys.argv:
        with open(STAV, "w", encoding="utf-8", newline="\n") as f:
            json.dump(ted, f, ensure_ascii=False, indent=1)
            f.write("\n")
        print(f"Uložen stav: {len(ted)} příběhů, {sum(map(len, ted.values()))} odkazů na osoby")
        return 0
    if not os.path.exists(STAV):
        print("Stav ještě není uložený – projdi příběhy a spusť s --schval")
        return 1
    pred, zmen = nacti(STAV), 0
    for s, osoby in ted.items():
        for slug, o in osoby.items():
            q = pred.get(s, {}).get(slug)
            if q == o:
                continue
            zmen += 1
            if q is None:
                print(f"{s}: {o['name']} – nově v příběhu")
                continue
            print(f"{s}: {o['name']} ({slug})")
            for k in POLE:
                if q.get(k) != o[k]:
                    print(f"   {k}: {q.get(k)} -> {o[k]}")
            for x in o["fakta"]:
                if x not in q["fakta"]:
                    print(f"   + {x}")
            for x in q["fakta"]:
                if x not in o["fakta"]:
                    print(f"   - {x}")
    print(f"Změn: {zmen}. Uprav příběhy a pak --schval." if zmen else "Příběhy odpovídají datům.")
    return 1 if zmen else 0


if __name__ == "__main__":
    sys.exit(main())
