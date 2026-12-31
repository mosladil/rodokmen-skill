#!/usr/bin/env python3
"""Kronika jako časová osa (data/kronika.md): načtení událostí, kontrola pořadí a podklad pro web.

Formát (od nejstarší události po současnost, napříč rody):

    # Kronika rodu Novákových
    Úvodní odstavec (nepovinný).

    ## 1618 | Brokešové | Narodil se Matěj Brokeš
    Vyprávění v markdownu – odstavce, odrážky, odkazy [Jméno](/osoba/<slug>/).
    Zápisy: klic_zapisu_1, klic_zapisu_2

    ## 24. 7. 1698 | Brokešové | Matěj Brokeš umírá v osmdesáti

Nadpis události: datum | rod | titulek (oddělovač „|“ nebo „·“; rod i titulek jsou nepovinné). Datum: „1618“,
„asi 1618“, „kolem 1655“, „1666–1669“, „VII 1698“, „24. 7. 1698“, „dnes“ (na konec osy, např. Co zatím nevíme). Řádek „Zápisy:“ udělá odkazy na stránky zápisů.
Rod se obarví barvou rodu z LINES (shoda názvu), jinak barvou z palety. Doby z web/src/lib/doby.json se vloží na osu
jako milníky. Starý formát kroniky (## linie, ### téma) se pozná a zobrazí jako dřív.

Použití:
  python3 -I tools/kronika.py kontrola [data/kronika.md]
"""
import hashlib, html, json, os, re, sys

ODDEL = re.compile(r"\s+[|·]\s+")
MESICE = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8, "IX": 9, "X": 10, "XI": 11, "XII": 12}
PALETA = ["#5B8DB8", "#C0784A", "#6A9F58", "#A45C8F", "#B8A040", "#4E9C9C", "#8C6D52", "#7B7FC4"]


def klic_data(datum):
    """Řadicí klíč (rok, měsíc, den) z textu data; None, když v něm není rok."""
    if datum.strip().lower() in ("dnes", "současnost", "nyní"):
        return (9999, 0, 0)   # závěrečné události (co zatím nevíme) na konci osy
    m = re.search(r"(\d{1,2})\.\s*(\d{1,2})\.\s*(\d{4})", datum)
    if m:
        return (int(m.group(3)), int(m.group(2)), int(m.group(1)))
    m = re.search(r"\b([IVX]{1,4})\.?\s+(\d{4})", datum)
    if m and m.group(1) in MESICE:
        return (int(m.group(2)), MESICE[m.group(1)], 0)
    m = re.search(r"(\d{4})", datum)
    return (int(m.group(1)), 0, 0) if m else None


def je_osa(text):
    """Je kronika ve formátu časové osy? (aspoň jeden nadpis ## s datem a oddělovačem)"""
    return any(klic_data(h) and ODDEL.search(h) for h in re.findall(r"^## (.+)$", text, re.M))


def nacti(path):
    """-> (nadpis, úvod, události[dict(datum, klic, rod, titulek, text, zapisy, radek)])"""
    text = open(path, encoding="utf-8-sig").read() if os.path.exists(path) else ""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    nadpis, uvod, udalosti, cur = "", [], [], None
    for i, line in enumerate(text.split("\n"), 1):
        if line.startswith("# ") and not nadpis and not udalosti:
            nadpis = line[2:].strip()
            continue
        if line.startswith("## "):
            casti = ODDEL.split(line[3:].strip())
            cur = dict(datum=casti[0].strip(), klic=klic_data(casti[0]), rod=(casti[1].strip() if len(casti) > 1 else ""),
                       titulek=(" | ".join(casti[2:]).strip() if len(casti) > 2 else ""), text=[], zapisy=[], radek=i)
            udalosti.append(cur)
            continue
        if cur is None:
            uvod.append(line)
            continue
        m = re.match(r"^\s*Zápisy:\s*(.+)$", line)
        if m:
            cur["zapisy"] += [k.strip() for k in re.split(r"[,;]", m.group(1)) if k.strip()]
        else:
            cur["text"].append(line)
    for u in udalosti:
        u["text"] = "\n".join(u["text"]).strip()
    return nadpis, "\n".join(uvod).strip(), udalosti


def kontrola(path, zaznamy=None):
    """Seznam (úroveň, zpráva): chybějící rok, pořadí, prázdná událost, neznámý klíč zápisu."""
    _, _, ud = nacti(path)
    out, prev = [], None
    for u in ud:
        kde = f"řádek {u['radek']} „{u['datum']}“"
        if not u["klic"]:
            out.append(("chyba", f"{kde}: v nadpisu události chybí rok"))
            continue
        if prev and u["klic"] < prev["klic"]:
            out.append(("upozornění", f"{kde}: je dřív než předchozí „{prev['datum']}“ (řádek {prev['radek']}) – osa jde od nejstaršího"))
        if not u["text"]:
            out.append(("upozornění", f"{kde}: událost nemá text"))
        for k in u["zapisy"]:
            if zaznamy is not None and k not in zaznamy:
                out.append(("chyba", f"{kde}: zápis „{k}“ není v data/zaznamy.json"))
        prev = u
    return out


def barva_rodu(rod, barvy):
    if not rod:
        return "#9aa3ad"
    if rod in barvy:
        return barvy[rod]
    rod = re.split(r",\s*|\s+a\s+", rod)[0]   # karta dvou rodů má barvu prvního z nich
    if rod in barvy:
        return barvy[rod]
    return PALETA[int(hashlib.md5(rod.encode("utf-8")).hexdigest(), 16) % len(PALETA)]


TYPY = [("narozeni", r"narodil|narozen|pokřt|křest|křtin"), ("snatek", r"žení|vdává|svatb|sňat|oddán|bere si|berou|ženil|vdala"),
        ("umrti", r"umírá|zemřel|úmrtí|smrt|pohřb|umřel")]
DRUH_TYP = {"N": "narozeni", "O": "snatek", "Z": "umrti"}
# ikony jako na ostatních osách webu (lib/ikony.js), do stránky je vkládá components/IkonyUdalosti.astro
IKONY = {"narozeni": ("kolebka", "narození"), "krest": ("kapka", "křest"), "snatek": ("krouzky", "sňatek"), "umrti": ("krizek", "úmrtí"),
         "jine": ("listina", "událost"), "doba": ("hodiny", "doba")}


def uzel(co):
    jmeno, slovo = IKONY[co]
    return f'<span class="osa-znak" title="{slovo}"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#ik-{jmeno}"></use></svg></span>'


def typ_udalosti(u, druhy=None):
    """narozeni / snatek / umrti / jine – podle titulku, jinak podle druhu prvního zápisu z téže doby (změna víry 1921 připsaná ke křtu 1868 není narození)."""
    t = (u.get("titulek") or "").lower()
    for typ, vzor in TYPY:
        if re.search(vzor, t):
            return typ
    for k in u.get("zapisy", []):
        zap, ud = re.search(r"_(\d{4})(?!\d)", k), _rok(u.get("datum", ""))
        if zap and ud and not ud[0] - 2 <= int(zap[1]) <= ud[1] + 2:
            continue
        if (druhy or {}).get(k) in DRUH_TYP:
            return DRUH_TYP[druhy[k]]
    return "jine"


def stoleti(rok):
    """Číslo století pro filtr (1616 → 17); „dnes“ a bez roku → „dnes“."""
    return "dnes" if not rok or rok >= 9999 else str((rok - 1) // 100 + 1)


def _rok(s):
    m = re.findall(r"(\d{4})", str(s))
    return (int(m[0]), int(m[-1])) if m else None


def pro_web(path, barvy=None, doby=None, zaznamy=None, druhy=None):
    """Markdown s HTML obálkou pro stránku Kronika (časová osa). barvy: {název rodu: barva}; doby: epochy z doby.json;
    zaznamy: {klíč: název}; druhy: {klíč: N/O/Z…} pro typ události."""
    barvy, zaznamy = barvy or {}, zaznamy or {}
    _, uvod, ud = nacti(path)
    epochy = sorted([(_rok(e.get("roky")), e) for e in (doby or []) if _rok(e.get("roky"))], key=lambda x: x[0])
    out = []
    if uvod:
        out += [uvod, ""]
    out.append('<div class="osa kr-osa">\n')
    vlozene = set()
    for u in ud:
        rok = u["klic"][0] if u["klic"] else None
        for (od, do), e in epochy:
            if rok and e["id"] not in vlozene and od <= rok:
                vlozene.add(e["id"])
                if rok <= do + 30:
                    out.append(f'<div class="kr-doba osa-mez" data-st="{stoleti(od)}">\n<span class="osa-rok">{od}</span>{uzel("doba")}'
                               f'<div class="osa-text"><a href="/doby/{html.escape(e["id"])}/"><b>{html.escape(e["nazev"])}</b> '
                               f'<span class="muted">{html.escape(str(e["roky"]))}</span><small>{html.escape(e.get("perex", ""))}</small></a></div>\n</div>\n')
        c = barva_rodu(u["rod"], barvy)
        typ = typ_udalosti(u, druhy)
        krest = typ == "narozeni" and re.search(r"pokřt|křest|křtin", (u["titulek"] or "").lower())
        rok_text = "dnes" if rok and rok >= 9999 else str(rok or "")
        # na ose je rok jako na ostatních osách webu, celé datum („asi 1618“, „9. 3. 1643“) je v kartě vedle rodu
        meta = [f'<i class="osa-tecka"></i><b class="kr-rod">{html.escape(u["rod"])}</b>'] if u["rod"] else []
        if u["datum"] != rok_text:
            meta.append(html.escape(u["datum"]))
        out.append(f'<article class="kr-ud" style="--c:{c}" data-rod="{html.escape(u["rod"])}" data-st="{stoleti(rok)}" data-typ="{typ}">\n'
                   f'<span class="osa-rok">{rok_text}</span>{uzel("krest" if krest else typ)}\n'
                   f'<div class="osa-text kr-karta">\n' + (f'<div class="osa-meta">{" · ".join(meta)}</div>\n' if meta else "") + "\n")
        if u["titulek"]:
            out += [f"### {u['titulek']}", ""]
        if u["text"]:
            out += [u["text"], ""]
        if u["zapisy"]:
            odk = [f'<a href="/zdroj/{html.escape(k)}/">{html.escape(zaznamy.get(k, k))}</a>' for k in u["zapisy"]]
            out.append('<p class="kr-zapisy">Zápisy: ' + " · ".join(odk) + "</p>\n")
        out.append("</div>\n</article>\n")
    out.append("</div>\n")
    return "\n".join(out)


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help") or argv[1] != "kontrola":
        print(__doc__)
        return 0 if len(argv) < 2 or argv[1] in ("-h", "--help") else 2
    path = argv[2] if len(argv) > 2 else os.path.join("data", "kronika.md")
    zp = os.path.join(os.path.dirname(path) or ".", "zaznamy.json")
    zaz = json.load(open(zp, encoding="utf-8")) if os.path.exists(zp) else None
    if isinstance(zaz, list):   # zaznamy.json je seznam záznamů s klíčem „klic“
        zaz = {r.get("klic") or r.get("key") for r in zaz if isinstance(r, dict)}
    elif isinstance(zaz, dict):
        zaz = set(zaz)
    text = open(path, encoding="utf-8-sig").read() if os.path.exists(path) else ""
    if not je_osa(text):
        print("Kronika není ve formátu časové osy (## datum | rod | titulek) – zobrazí se po starém.")
        return 0
    zpr = kontrola(path, zaz)
    _, _, ud = nacti(path)
    for lvl, z in zpr:
        print(f"{lvl}: {z}")
    print(f"{len(ud)} událostí" + (f", {ud[0]['datum']} – {ud[-1]['datum']}" if ud else "") + ("; v pořádku." if not zpr else ""))
    return 1 if any(l == "chyba" for l, _ in zpr) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
