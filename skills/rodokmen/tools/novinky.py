#!/usr/bin/env python3
"""Co je nového (data/novinky.md): krátké zprávy o nálezech pro rodinu, na úvodu webu a na stránce /novinky/.

  python3 -I tools/novinky.py kontrola                          zkontroluje datumy, nadpisy a klíče zápisů
  python3 -I tools/novinky.py pridej --nadpis "…" --text "…" [--zapisy klic1,klic2] [--datum "25. 12. 2026"]

Formát souboru (na pořadí nezáleží, web řadí od nejnovější):

  ## 25. 12. 2026 | Našla se svatba mlynáře Jana
  Pár vět pro rodinu, odkazy [Jan Novák](/osoba/jan-novak-1650/).
  Zápisy: holice_snatek_jan_novak_1649

Datum je den, kdy se nález dostal na web, ne datum události. U zprávy se ukáže výřez prvního zápisu, který ho má.
"""
import argparse, datetime, json, os, re, sys

ROOT = os.environ.get("RODOKMEN_PROJEKT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOUBOR = os.path.join(ROOT, "data", "novinky.md")
HLAVICKA = """# Co je nového

<!-- Krátké zprávy o nálezech pro rodinu: ## datum | nadpis, pak 1–3 věty bez žargonu. Přidává tools/novinky.py pridej.
     Datum = den, kdy se nález dostal na web. -->
"""


def _datum(s):
    m = re.fullmatch(r"\s*(\d{1,2})\.\s*(\d{1,2})\.\s*(\d{4})\s*", s)
    try:
        return datetime.date(int(m[3]), int(m[2]), int(m[1])) if m else None
    except ValueError:
        return None


def nacti(text):
    """[{datum, iso, nadpis, text, zapisy}] od nejnovější; vadné bloky v druhém seznamu jako hlášky."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    out, chyby = [], []
    for blok in re.split(r"(?m)^## ", text)[1:]:
        hlava, _, telo = blok.partition("\n")
        cast = [x.strip() for x in hlava.split("|", 1)]
        d = _datum(cast[0])
        if not d or len(cast) < 2 or not cast[1]:
            chyby.append(f"novinka „{hlava.strip()}“: čekám „## 25. 12. 2026 | Nadpis“")
            continue
        zapisy = []
        for m in re.finditer(r"(?m)^Zápisy:\s*(.+)$", telo):
            zapisy += [z.strip() for z in m[1].split(",") if z.strip()]
        telo = re.sub(r"(?m)^Zápisy:.*$", "", telo).strip()
        if not telo:
            chyby.append(f"novinka „{cast[1]}“: chybí text")
        out.append(dict(datum=f"{d.day}. {d.month}. {d.year}", iso=d.isoformat(), nadpis=cast[1], text=telo, zapisy=zapisy))
    out.sort(key=lambda x: x["iso"], reverse=True)   # stejný den: pořadí ze souboru
    return out, chyby


def pro_web(cesta, zapisy):
    """Novinky pro site.json; zapisy = {klíč: má výřez}. Vrací (novinky, hlášky)."""
    if not os.path.exists(cesta):
        return [], []
    out, chyby = nacti(open(cesta, encoding="utf-8-sig").read())
    for n in out:
        for z in [z for z in n["zapisy"] if z not in zapisy]:
            chyby.append(f"novinka „{n['nadpis']}“: neznámý zápis {z}")
        n["zapisy"] = [z for z in n["zapisy"] if z in zapisy]
        n["obr"] = next((z for z in n["zapisy"] if zapisy[z]), None)
    return out, chyby


def _zapisy():
    z = json.load(open(os.path.join(ROOT, "data", "zaznamy.json"), encoding="utf-8"))
    klice = z if isinstance(z, dict) else [x.get("key") or x.get("klic") for x in z]
    return {k: os.path.exists(os.path.join(ROOT, "vyrezy", f"{k}.jpg")) for k in klice if not str(k).startswith("_")}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("prikaz", choices=["kontrola", "pridej"])
    ap.add_argument("--nadpis")
    ap.add_argument("--text")
    ap.add_argument("--zapisy", default="")
    ap.add_argument("--datum")
    a = ap.parse_args()
    if a.prikaz == "pridej":
        if not a.nadpis or not a.text:
            sys.exit("CHYBA: pridej potřebuje --nadpis a --text")
        t = datetime.date.today()
        datum = a.datum or f"{t.day}. {t.month}. {t.year}"
        klice = [z.strip() for z in a.zapisy.split(",") if z.strip()]
        blok = f"## {datum} | {a.nadpis.strip()}\n{a.text.strip()}\n" + (f"Zápisy: {', '.join(klice)}\n" if klice else "")
        nove, chyby = nacti(blok)
        chyby += [f"neznámý zápis {z}" for z in klice if z not in _zapisy()]
        stare = open(SOUBOR, encoding="utf-8-sig").read() if os.path.exists(SOUBOR) else HLAVICKA
        if len(nove) != 1:
            chyby.append("nadpis ani text nesmí obsahovat další nadpis ##")
        elif any(n["nadpis"] == nove[0]["nadpis"] and n["iso"] == nove[0]["iso"] for n in nacti(stare)[0]):
            chyby.append("taková novinka už v souboru je")
        if chyby:
            sys.exit("CHYBA: " + "; ".join(chyby))
        m = re.search(r"(?m)^## ", re.sub(r"<!--.*?-->", lambda k: "x" * len(k[0]), stare, flags=re.S))
        kde = m.start() if m else len(stare)
        nova = stare[:kde].rstrip("\n") + "\n\n" + blok + ("\n" + stare[kde:] if m else "")
        with open(SOUBOR, "w", encoding="utf-8", newline="\n") as f:
            f.write(nova)
        print(f"přidáno: {datum} | {a.nadpis}")
        return
    out, chyby = pro_web(SOUBOR, _zapisy())
    for c in chyby:
        print("CHYBA:", c)
    print(f"{len(out)} novinek" + ("" if chyby else ", v pořádku"))
    sys.exit(1 if chyby else 0)


if __name__ == "__main__":
    main()
