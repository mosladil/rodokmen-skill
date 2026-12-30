#!/usr/bin/env python3
"""Které snímky knihy už někdo prošel, kde jsou mezery a co se četlo víckrát. Jen čte, bez sítě.

Použití (z kořene projektu):
  pokryti.py <kniha nebo fara>       „Holice 02“, id z data/svazky.json nebo signatura; samotné „Holice“ = přehled všech
                                     knih té fary, které deník zná
  pokryti.py <kniha> <od>-<do>       před čtením: co z rozsahu je už přečtené, kdo a kvůli komu, a co zbývá
                                     (kód 1 = část už někdo prošel)
Bere rozsahy snímků z deníku (data/research_log.md, i starého) a z data/mapy_svazku.json.
  celé        u rozsahu je „celé“, „po celých stranách“, „všechny zápisy“ nebo „s dokladem“
  orientačně  „orientačně“, „zmenšené“, „náhled“, „podle rejstříku“
  neuvedeno   deník neříká, jak se četlo
Rozsah do dvou snímků se do pokrytí počítá, jen když u něj stojí „celé“ (jinak je to ověření jednoho zápisu). Je to výtah
z volného textu: než úsek vynecháš, přečti uvedený řádek deníku. Čteno kvůli jednomu jménu neznamená, že tam jiné není.
"""
import json, os, re, sys, unicodedata
for _s in (sys.stdout, sys.stderr):   # UTF-8 výstup i na Windows bez -X utf8
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # python -I složku nástroje sám nepřidá
import precteno

V = "A-ZÁČĎÉÍŇÓŘŠŤÚŽ"
KNIHA = re.compile(rf"(?<!\w)([{V}][^\W\d_]{{2,}}(?:[ -][^\W\d_]{{3,}}){{0,2}}) (\d{{2,3}})(?![\w.]|[–-]\d|/\d)")
DALSI = re.compile(r"(?:,| a) (\d{2,3})(?=\s*(?:\(|:|$| a |,))")                # „Holice 11 (křty) a 13 (zemřelí)“
ZNACKA = re.compile(r"(?<!\w)(?:sn|sk|snímky|snímek|snímků)\.?\s+(?=\d)", re.I)
CISLO = re.compile(r"(\d+)(?:\s*[–-]\s*(\d+))?(?![\w/]|\.\s?[\dIVX])\s*(\([^)]*\))?")
CELE = re.compile(r"\bcel(?:é|ý|á|ou)\b|po celých|všechny (?:zápisy|strany)|s dokladem", re.I)
ORIENT = re.compile(r"orientačn|zmenšen|náhled|podle rejstříku", re.I)
NECTENO = re.compile(r"nečten|nepřečt|neotevř|zbýv|chyb[íě]", re.I)


def zkratka(s):
    """„Holice 02, Matrika narozených …“ → „Holice 02“ (tak se kniha píše v deníku)."""
    m = KNIHA.match(str(s.get("svazek", "")))
    return f"{m[1]} {m[2]}" if m else None


def jmena_knih(svazky):
    """označení v deníku (malými) → jméno knihy v přehledu"""
    out = {}
    for i, s in svazky.items():
        hlavni = zkratka(s) or i
        for o in precteno.oznaceni(i, s) + [hlavni]:
            out.setdefault(o.lower(), hlavni)
    return out


def najdi_knihy(text, oznaceni, vzor):
    """[(pozice, kniha)] v pořadí, jak jdou v textu za sebou."""
    out = {m.start(): oznaceni[m[0].lower()] for m in vzor.finditer(text)} if vzor else {}
    for m in KNIHA.finditer(text):
        n = f"{m[1]} {m[2]}"
        out.setdefault(m.start(), oznaceni.get(n.lower(), n))
        konec = re.search(rf"[;|]|[{V}][^\W\d_]{{2,}} \d{{2}}|\bsn", text[m.end():])
        kus = re.sub(r"\([^)]*\)", lambda z: " (" + " " * (len(z[0]) - 3) + ")" if len(z[0]) > 2 else z[0],
                     text[m.end():m.end() + konec.start()] if konec else text[m.end():])
        for d in DALSI.finditer(kus):
            n = f"{m[1]} {d[1]}"
            out.setdefault(m.end() + d.start(), oznaceni.get(n.lower(), n))
    return sorted(out.items())


def rozsahy(text):
    """[(pozice, od, do, závorka za ním, text za ním po středník)]"""
    out = []
    for z in ZNACKA.finditer(text):
        if re.search(r"(?:asi|zbýv\w*|nečten\w*|bez|kromě|odhad\w*|≈|~)\s*$", text[:z.start()], re.I):
            continue
        i, kus = z.end(), []
        while True:
            m = CISLO.match(text, i)
            if not m:
                break
            a, b = int(m[1]), int(m[2] or m[1])
            if a <= b < a + 1000:
                kus.append((a, b, (m[3] or "")[1:-1]))
            odd = re.match(r"\s*(?:,|a)\s+(?=\d)", text[m.end():])
            if not odd:
                i = m.end()
                break
            i = m.end() + odd.end()
        za = re.split(r";|(?<!\w)(?:sn|sk)\.?\s+\d", text[i:])[0]
        if not NECTENO.search(za[:25]):
            out += [(z.start(), a, b, zav, za) for a, b, zav in kus]
    return out


def jak(*texty):
    for t in texty:   # nejdřív text u rozsahu, pak celý řádek
        if ORIENT.search(t):
            return "orientačně"
        if CELE.search(t):
            return "celé"
    return "neuvedeno"


def nacti(hledane=""):
    """hledane = označení, které v data/svazky.json být nemusí. Vrací ({kniha: [úsek]}, [(číslo řádku, knihy), kde není jasné, ke které rozsah patří], {označení: kniha})"""
    svazky = {i: s for i, s in precteno.jload("svazky.json", {}).items() if isinstance(s, dict)}
    ozn = jmena_knih(svazky)
    if re.search(r"\d", hledane):
        ozn.setdefault(hledane.lower(), hledane)
    vzor = re.compile(r"(?<!\w)(?:" + "|".join(re.escape(o) for o in sorted(ozn, key=len, reverse=True)) + r")(?!\w)", re.I) if ozn else None
    knihy, nejasne = {}, []
    for _, c in precteno.radky_deniku():
        zdroj, rozsah = c[3], c[4]
        text = f"{zdroj} | {rozsah}"
        kde = najdi_knihy(text, ozn, vzor)
        ve_zdroji = {k for p, k in kde if p < len(zdroj)}
        for poz, a, b, zav, za in rozsahy(text):
            pred = [(p, k) for p, k in kde if p < poz]
            if not pred:
                continue
            kniha = pred[-1][1]
            if poz > len(zdroj) and pred[-1][0] < len(zdroj) and len(ve_zdroji) > 1:
                cislo = re.findall(r"(?<![\d–-])(\d{2,3}):\s", text[len(zdroj):poz])   # „Holice 11 a 13 | 11: sn. 5; 13: sn. 8“
                kniha = [k for k in ve_zdroji if cislo and k.endswith(" " + cislo[-1])]
                if len(kniha) != 1:
                    nejasne.append((c[1], ve_zdroji))
                    continue
                kniha = kniha[0]
            u = dict(od=a, do=b, roky=zav, jak=jak(f"{zav} {za}", rozsah), r=c[1], datum=c[2], co=c[5],
                     strany=bool(re.search(r"\bcel(?:é|ý|á)\b|po celých", f"{zav} {za}", re.I)))
            if u not in knihy.setdefault(kniha, []):
                knihy[kniha].append(u)
    for i, sv in precteno.jload("mapy_svazku.json", {}).items():
        for p in sv.get("proslo", []):
            knihy.setdefault(ozn.get(i.lower(), i), []).append(dict(od=p["od"], do=p["do"], roky=p.get("roky", ""),
                             jak=jak(p.get("co", "")), r="mapa", datum=p.get("datum", ""), co=p.get("co", "")))
    return knihy, nejasne, ozn


def pocitane(useky):
    return [u for u in useky if u["do"] - u["od"] >= 2 or u.get("strany")]


def slouc(cisla):
    out = []
    for n in sorted(cisla):
        if out and n == out[-1][1] + 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return out


def pis(useky):
    return ", ".join(f"{a}–{b}" if b > a else str(a) for a, b in useky) or "nic"


def prehled(useky):
    """(přečtené celé, prošlé jinak, mezery mezi prvním a posledním, {snímek: řádky} čtené víckrát)"""
    kdo, cele = {}, set()
    for u in pocitane(useky):
        for n in range(u["od"], u["do"] + 1):
            kdo.setdefault(n, []).append(u["r"])
            if u["jak"] == "celé":
                cele.add(n)
    mezery = set(range(min(kdo), max(kdo) + 1)) - set(kdo) if kdo else set()
    vic = {n: set(r) for n, r in kdo.items() if len(set(r) - {"mapa"}) > 1}
    return cele, set(kdo) - cele, mezery, vic


def radek(u):
    return (f"  sn. {u['od']}" + (f"–{u['do']}" if u["do"] > u["od"] else "") + (f" ({u['roky'][:45]})" if u["roky"] else "")
            + f"  {u['jak']}  #{u['r']} {u['datum']}: {u['co'][:90]}")


def main(argv):
    if argv[:1] in (["-h"], ["--help"]):
        sys.exit(print(__doc__.strip()))
    if not 1 <= len(argv) <= 2 or len(argv) == 2 and not re.fullmatch(r"\d+(?:[–-]\d+)?", argv[1]):
        sys.exit(__doc__.strip())
    knihy, nejasne, ozn = nacti(argv[0].strip())
    h = argv[0].strip().lower()
    holy = lambda t: re.sub(r"[-_\s]+", " ", unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()).strip()   # „dolni-lukavice-01“
    presne = next((k for k in knihy if knihy[k] and holy(k) == holy(h)), None) or ozn.get(h) or next((k for o, k in ozn.items() if holy(o) == holy(h)), None)
    nalezene = [presne] if presne else sorted(k for k in knihy if precteno.slovo(holy(h), holy(k)))
    if not any(knihy.get(k) for k in nalezene):
        print(f"„{argv[0]}“: v deníku ani v mapách svazků není žádný rozsah snímků. Zkus i `precteno.py`.")
        return 0
    if len(argv) == 2:
        if len(nalezene) > 1:
            sys.exit("K rozsahu napiš jednu knihu: " + ", ".join(nalezene))
        a, b = (int(x) for x in (re.split("[–-]", argv[1]) * 2)[:2])
        dotcene = [u for u in pocitane(knihy.get(nalezene[0], [])) if u["od"] <= b and a <= u["do"]]
        ctene = {n for u in dotcene for n in range(u["od"], u["do"] + 1)}
        print(f"{nalezene[0]}, sn. {a}–{b}: ještě nečteno {pis(slouc(set(range(a, b + 1)) - ctene))}")
        for u in dotcene:
            print(radek(u))
        return 1 if dotcene else 0
    for k in nalezene:
        useky = sorted(knihy.get(k, []), key=lambda u: (u["od"], u["do"]))
        cele, jinak, mezery, vic = prehled(useky)
        if not cele and not jinak:
            print(f"{k}: žádný souvislý úsek, jen jednotlivé snímky ({len({u['od'] for u in useky})})")
            continue
        print(f"{k}\n  celé: {pis(slouc(cele))}\n  orientačně nebo neuvedeno: {pis(slouc(jinak))}\n  mezery: {pis(slouc(mezery))}")
        if vic:
            nej = max(len(r) for r in vic.values())
            print(f"  čteno víckrát (počet snímků): {len(vic)}, nejvíc {nej}× ({pis(slouc(n for n, r in vic.items() if len(r) == nej))})")
        if len(nalezene) == 1:
            print("Úseky:")
            for u in pocitane(useky):
                print(radek(u))
    nejasne = list(dict.fromkeys(r for r, kde in nejasne if kde & set(nalezene)))
    if nejasne:
        print(f"Nepřiřazené řádky deníku (víc knih najednou): {', '.join('#' + r for r in nejasne[-12:])}"
              + (f" a {len(nejasne) - 12} dřívějších" if len(nejasne) > 12 else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
