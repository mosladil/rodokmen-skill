#!/usr/bin/env python3
"""Hlídá, jestli příběhy (data/pribeh.md a web.json -> dalsi_pribehy) odpovídají datům.

Spouštět po `npm run data`:
  python3 -I tools/pribehy_kontrola.py            vypíše změny u osob, na které příběhy odkazují (kód 1 = něco se změnilo)
  python3 -I tools/pribehy_kontrola.py --schval   příběhy jsou přečtené a upravené, uložit stav (data/pribehy_stav.json)
Vždy upozorní i na odstavec, který začíná datem („20. prosince 1943 …“): web by ho ukázal jako číslovaný seznam,
a na příběh bez jediného zdroje (odkaz na zápis, řádek „Zápisy:“ nebo „Zdroj:“, viz zdroje_pribehu.py), příběh bez kresby nebo s chybějícím obrázkem, jednotvárné kresby (stejné rozvržení), obrázek bez popisku, příběh zahlcený daty
a příběh, který by se měl rozdělit (pravidla: reference/pribehy.md).
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # python -I složku nástroje sám nepřidá
import zdroje_pribehu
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


MESIC = "ledna|února|března|dubna|května|června|července|srpna|září|října|listopadu|prosince"
PRESNE = re.compile(rf"\b\d{{1,2}}\. ?(?:{MESIC}|\d{{1,2}}\.) ?[12]\d{{3}}\b")
NEJVIC_SLOV, NEJVIC_DAT = 2000, 5   # celý příběh; přesná data na tisíc slov


def podoba(text, slozka):
    """Připomínky k tomu, jak příběh vypadá: kresba, obrázky, délka a hustota dat."""
    out = []
    hlavicka = re.match(r"---\n(.*?)\n---\n", text, re.S)
    telo = re.sub(r"<!--.*?-->", "", text[hlavicka.end():] if hlavicka else text, flags=re.S)
    m = re.search(r"^obrazek:\s*[\"']?([^\s\"']+)", hlavicka[1] if hlavicka else "", re.M)
    if not m:
        out.append("nemá kresbu (hlavička `obrazek:`), viz tools/kresba.py")
    for soubor in ([m[1]] if m else []) + re.findall(r'src="/img/ilustrace/([^"]+)"', telo):
        if not os.path.exists(os.path.join(slozka, soubor)):
            out.append(f"obrázek data/ilustrace/{soubor} chybí")
    for f in re.findall(r"<figure\b.*?</figure>", telo, re.S):
        if "<figcaption" not in f or not re.sub(r"<[^>]*>", "", f).strip():
            out.append("obrázek nemá popisek se zdrojem: " + (re.findall(r'src="([^"]+)"', f) or ["?"])[0])
    cisty = re.sub(r"<figure\b.*?</figure>", "", telo, flags=re.S)
    cisty = re.sub(r"^(?:Zápisy|Zdroje?|Prameny):.*$", "", cisty, flags=re.M)
    slov, dat = len(cisty.split()), len(PRESNE.findall(cisty))
    if slov > NEJVIC_SLOV:
        out.append(f"má {slov} slov. Rozděl ho: každé téma do vlastního příběhu")
    if dat > 3 and dat * 1000 > NEJVIC_DAT * slov:
        out.append(f"má {dat} přesných dat na {slov} slov a špatně se čte. Data nech ve faktech, piš roční dobu, věk nebo odstup")
    return out


def jednotvarnost(kresby, rodu=0):
    """Kresby v pořadí, v jakém stojí na stránce Příběhy: [(název, svg)], prvních `rodu` je v oddílu Příběhy rodů.
    Bez kompozice = stará kresba, předmět vpředu."""
    r = [(n, (re.search(r'data-kompozice="(\w+)"', s) or [0, "predmet"])[1], 'class="okno"' in s) for n, s in kresby]
    out = [f"{a[0]} a {b[0]} stojí vedle sebe a mají stejné rozvržení ({b[1]})" for i, (a, b) in enumerate(zip(r, r[1:]), 1) if a[1] == b[1] and i != rodu]
    if len(out) > 3:
        out = [f"vedle sebe stojí {len(out)} dvojic se stejným rozvržením, třeba {out[0].split(' stojí')[0]}"]
    for k in sorted({x[1] for x in r}):
        n = sum(x[1] == k for x in r)
        if len(r) >= 6 and n * 3 > len(r):
            out.append(f"rozvržení {k} má {n} z {len(r)} kreseb, nejvýš by měla třetina")
    if (n := sum(x[1] == "silueta" for x in r)) > max(1, len(r) // 20):
        out.append(f"obrysů proti obloze je {n}, stačí jeden na dvacet kreseb")
    if (n := sum(x[2] for x in r)) > max(1, len(r) // 10):
        out.append(f"výhled z okna je na {n} kresbách, stačí jedna z deseti")
    return out


def main():
    site = nacti(os.path.join(ROOT, "web", "src", "data", "site.json"))
    lide = site["people"]
    web = nacti(os.path.join(DATA, "web.json"))
    dalsi = web.get("dalsi_pribehy", [])
    soubory = ["pribeh.md"] + [d["soubor"] for d in dalsi]
    # příběhy rodů čtyř prarodičů má web zvlášť nahoře (lib/stories.js), ostatní jdou podle doby
    rody = {}
    for s, rod in [("pribeh.md", (web.get("pribeh") or {}).get("rod", 8))] + [(d["soubor"], d.get("rod")) for d in dalsi if d.get("o_rodu")]:
        if rod in (8, 10, 12, 14) and rod not in rody.values() and os.path.exists(os.path.join(DATA, s)):
            rody[s] = rod
    ted, chyby, kresby = {}, 0, []
    for s in soubory:
        cesta = os.path.join(DATA, s)
        if not os.path.exists(cesta):
            continue
        with open(cesta, encoding="utf-8-sig") as f:
            text = f.read()
        slugy = sorted(set(re.findall(r"/osoba/([^/)#]+)/", text)))
        for i, radek in data_na_zacatku(text):
            print(f"POZOR {s}, řádek {i}: „{radek[:50]}“ začíná datem a na webu bude číslovaný seznam. Napiš třeba „Dne {radek.lstrip('> ')[:12]}…“")
        if not zdroje_pribehu.rozeber(re.sub(r"<!--.*?-->", "", text, flags=re.S))[1]:
            print(f"POZOR {s}: příběh nemá žádný zdroj. Doplň na konec oddílu řádek „Zápisy: klíč, klíč“ nebo „Zdroj: kniha, strana“.")
        for p in podoba(text, os.path.join(DATA, "ilustrace")):
            print(f"POZOR {s}: příběh {p}." if not p.startswith("obrázek") else f"POZOR {s}: {p}.")
        m = re.search(r"^obrazek:\s*[\"']?([^\s\"']+\.svg)", text, re.M)
        if m and os.path.exists(svg := os.path.join(DATA, "ilustrace", m[1])):
            rok = re.search(r"^doba:.*?(\d{4})", text, re.M)
            with open(svg, encoding="utf-8") as f:
                kresby.append(((0, rody[s]) if s in rody else (1, int(rok[1]) if rok else 9999), m[1], f.read()))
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
    for p in jednotvarnost([x[1:] for x in sorted(kresby, key=lambda x: x[0])], sum(x[0][0] == 0 for x in kresby)):
        print(f"POZOR kresby: {p}. Rozvržení: tools/kresba.py, KOMPOZICE.")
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
