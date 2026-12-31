#!/usr/bin/env python3
"""Co ještě najít: narození, sňatky a úmrtí předků, ke kterým v datech chybí zápis, od nejsnazšího. Jen čte, bez sítě.

Použití (z kořene projektu):
  co_najit.py                    co jde hledat hned (známe rok i obec) a kde je rozmezí do 15 let
  co_najit.py --vse              i události, u kterých máme jen hrubý odhad nebo nevíme nic
  co_najit.py <číslo | jméno>    jen jedna osoba (všechno, co jí chybí)
Rozmezí let u neznámého data je odhad podle dětí, sňatku a úmrtí: říká, kde začít. „asi“ u obce = odhad podle rodiny.
„kniha“ je svazek z data/svazky.json, který podle názvu nebo dřívějších nálezů pokrývá obec i roky; ostatní vyhledej
v archivu. „deník“ = řádky data/research_log.md, kde osoba je: než začneš, přečti je a spusť pokryti.py.
Co najít nejde (kniha shořela), odškrtni u osoby v data/osoby.py: nehledat={"umrti": "proč"} (narozeni, snatek, umrti).
Stejný seznam ukazuje web na stránce Co ještě najít. Žijící a ti, kdo by mohli žít, se vynechávají.
"""
import datetime, json, os, re, sys
for _s in (sys.stdout, sys.stderr):   # UTF-8 výstup i na Windows bez -X utf8
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # python -I složku nástroje sám nepřidá
from chronologie import udalosti, zastupna  # noqa: E402
from datumy import MAX, MIN, fakt, najdi  # noqa: E402

DRUHY = {"narozeni": ("N", "narození"), "snatek": ("O", "sňatek"), "umrti": ("Z", "úmrtí")}
ZNAK = {"narozeni": "*", "snatek": "×", "umrti": "†"}
V_NAZVU = {"N": r"narozen|křest|křt|rodný list", "O": r"sňat|oddac|oddan|svatb", "Z": r"úmrt|zemřel|pohř|parte"}
V_KNIZE = {"N": r"\bN\b|(?i:naroz|křt|křest)", "O": r"\bO\b|(?i:oddan|svat|sňat)", "Z": r"\bZ\b|(?i:zemřel|úmrt|pohř)"}
URAD = {"N": 100, "O": 75, "Z": 75}      # tak dlouho od posledního zápisu bývá kniha na matričním úřadě (zadosti.md)
ZIVOT_LET = 110                          # stejná hranice jako v export_web.py
HNED, UZKE = 2, 15                       # největší šířka rozmezí v letech
V = "A-ZÁČĎÉĚÍĽĹŇÓŘŠŤÚŮÝŽÄÖÜ"


def misto(f, jmena=(), obce=()):
    """Obec hned za datem faktu: „* 19. 1. 1861 Lhota č. 34, syn …“ → „Lhota“; „× 1807 fara Holice, Eva …“ → „Holice“."""
    f = re.sub(r"\((?:\?|křest|pokřtěna?)\)", "", f)
    m = re.match(rf"\s*[*×†][^,;({V}]*([{V}][^,;()/]*)", f)   # v závorce obec není: „† před 1782 (u svatby dcery Anny …)“
    if not m:
        return ""
    obec = re.sub(r"\s+(?:č\.|čp\.|čís|dům|\d|–|-\s|v domě|ve? ).*$", "", m[1]).strip(" .–-")
    if obec not in obce:   # „Dobřany jako vdovec“ → „Dobřany“, ale „Ruda nad Moravou“ zůstane
        obec = re.split(r"\s+(?!(?:nad|pod|na|u|při|ve?) [" + V + r"])(?=[a-záčďéěíňóřšťúůýž])", obec)[0]
    prvni = obec.split(" ")[0]
    if obec not in obce and (obec.isupper() or prvni in jmena or prvni[:-1] in jmena):   # „× 1792 Jan Novák“ – bez obce
        return ""
    return obec


def roky(d):
    return (None if not d or d.od == MIN else d.od.year, None if not d or d.do == MAX else d.do.year)


def uzsi(*meze):
    """Průnik rozmezí (od, do); None = bez meze. Když si odporují, platí dřívější z nich."""
    od = do = None
    for a, b in meze:
        n_od = max(x for x in (od, a) if x is not None) if (od, a) != (None, None) else None
        n_do = min(x for x in (do, b) if x is not None) if (do, b) != (None, None) else None
        if n_od is not None and n_do is not None and n_od > n_do:
            continue
        od, do = n_od, n_do
    return od, do


def knihy(svazky, zaznamy):
    """[(druhy, text pro hledání obce, od, do, id, svazek)]; roky z názvu, jinak z dat už přečtených zápisů."""
    z_dat = {}
    for z in zaznamy:
        d = najdi(str(z.get("datum", "")))
        if d and d.rok:
            z_dat.setdefault((z.get("svazek"), z.get("druh")), []).append(d.rok)
    out = []
    for i, s in svazky.items():
        if not isinstance(s, dict):
            continue
        nazev = str(s.get("svazek", ""))
        r = re.search(r"\b(1[4-9]\d\d|20\d\d)\s*[–-]\s*(1[4-9]\d\d|20\d\d)\b", nazev)
        for druh, rx in V_KNIZE.items():
            roky_dat = z_dat.get((i, druh), [])
            if not roky_dat and (not re.search(rx, nazev) or re.search(r"rejstřík|index", nazev, re.I)):
                continue
            if r or len(roky_dat) > 1:
                a, b = (int(r[1]), int(r[2])) if r else (min(roky_dat), max(roky_dat))
                out.append((druh, f"{nazev} {s.get('popis', '')}", a, b, i, s))
    return out


def seznam(P, SAME=None, zaznamy=(), svazky=None, dokumenty=(), denik=(), letos=None, obce=()):
    """Chybějící události od nejsnazší: [dict(k, partner, druh, od, do, misto, misto_asi, uroven, urad, kniha, denik)]
    uroven 1 = známe rok i obec, 2 = rozmezí do UZKE let a obec aspoň odhadem, 3 = ostatní."""
    SAME, letos = SAME or {}, letos or datetime.date.today().year
    osoby = {k for k in P if isinstance(k, int) and k not in SAME and P[k].get("st") != "unk" and not zastupna(P[k])}
    rec = {z.get("klic"): z for z in zaznamy}
    ud = {k: udalosti(P, k) for k in osoby}
    jmena = {P[k]["n"].split(" ")[0] for k in osoby}
    kde = {k: {d: next((m for f in P[k].get("f", []) if f.lstrip().startswith(ZNAK[d]) for m in [misto(f, jmena, obce)] if m), "")
               for d in DRUHY} for k in osoby}
    klice = {k: list(P[k].get("r", [])) for k in osoby}
    for a, c in SAME.items():
        if c in osoby:
            klice[c] += P.get(a, {}).get("r", [])
    svaz = knihy(svazky or {}, zaznamy)

    def tady(k):
        k = SAME.get(k, k)
        return k if k in osoby else None

    def zije(k):
        pozn = (P[k].get("note") or "").strip().lower()
        if pozn.startswith("žijící") or P[k].get("living"):
            return True
        if ud[k]["umrti"] or any(f.lstrip().startswith("†") for f in P[k].get("f", [])) or "†" in (P[k].get("y") or ""):
            return False
        nar = roky(ud[k]["narozeni"])[0]
        if "žijící" in pozn and not (nar and letos - nar >= ZIVOT_LET):
            return True
        return letos - nar < ZIVOT_LET if nar else k < 8

    def ma_zapis(ks, druh, od, do):
        pism = DRUHY[druh][0]
        for k in ks:
            for f in P[k].get("f", []):   # „† 13. 2. 1862 Lhota č. 9 (zápis 1862)“
                x = fakt(f)
                if x and x[0] == ZNAK[druh] and re.search(r"\([^)]*(?:zápis|matri)", f) and not re.search(r"neviděl|nečt|nepřeč", f):
                    return True
            if any(k in d.get("osoby", []) and re.search(V_NAZVU[pism], d.get("popis", ""), re.I) for d in dokumenty):
                return True
            for r in klice[k]:
                z = rec.get(r)
                if not z or not (z.get("druh") == pism or z.get("druh") not in "NOZ" and re.search(V_NAZVU[pism], z.get("nazev", ""), re.I)):
                    continue
                d = najdi(str(z.get("datum", "")))   # rodiče mívají u sebe i zápisy dětí: rozhoduje rok
                if d and d.rok and (od is None or d.rok >= od - 1) and (do is None or d.rok <= do + 1):
                    return True
        return False

    def najdi_knihu(druh, obec, od, do):
        if not obec or od is None or do is None:
            return None
        rx = re.compile(rf"(?<!\w){re.escape(obec)}(?!\w)")
        vhodne = [(b - a, i, s) for d, t, a, b, i, s in svaz if d == DRUHY[druh][0] and a <= od and do <= b and rx.search(t)]
        if not vhodne:
            return None
        _, i, s = min(vhodne, key=lambda x: x[:2])
        return dict(id=i, nazev=str(s.get("svazek", i)), url=s.get("url", ""))

    def v_deniku(k):
        jm = [w for w in re.findall(r"\w+", P[k].get("n", "")) if len(w) > 2]
        if len(jm) < 2:
            return []
        rx = re.compile(rf"(?<!\w){re.escape(jm[0][:max(3, len(jm[0]) - 2)])}\w*(?: \w+)? {re.escape(jm[-1][:max(3, len(jm[-1]) - 3)])}\w*")
        return [c for c, t in denik if rx.search(t)]

    out = []

    def pridej(k, druh, meze, obce, partner=None):
        if druh in (P[k].get("nehledat") or {}) or partner and druh in (P[partner].get("nehledat") or {}):
            return
        zname = roky(ud[k][druh] or (ud[partner][druh] if partner else None))
        od, do = uzsi(zname, *meze)
        ks = [k] + ([partner] if partner else [])
        if druh == "snatek" or None not in zname:   # u neznámého narození a úmrtí by se jinak počítal zápis dítěte
            if ma_zapis(ks, druh, od, do):
                return
        vlastni = kde[k][druh] or (kde[partner][druh] if partner else "")
        obec = vlastni or next((o for o in obce if o), "")
        sire = do - od if od is not None and do is not None else None
        uroven = 1 if sire is not None and sire <= HNED and vlastni else 2 if sire is not None and sire <= UZKE and obec else 3
        out.append(dict(k=k, partner=partner, druh=druh, od=od, do=do, misto=obec, misto_asi=bool(obec) and not vlastni, uroven=uroven,
                        urad=do is not None and do > letos - URAD[DRUHY[druh][0]], kniha=najdi_knihu(druh, obec, od, do), denik=v_deniku(k)))

    for k in sorted(osoby):
        if k == 1 or zije(k):
            continue
        dite, zena = tady(k // 2), k % 2 == 1
        u, par = ud[k], tady(k ^ 1)
        cb = roky(ud[dite]["narozeni"]) if dite else (None, None)
        svatba, umrti = roky(u["snatek"]), roky(u["umrti"])
        posun = lambda m, a, b: (None if m[0] is None else m[0] + a, None if m[1] is None else m[1] + b)
        otec, matka = tady(2 * k), tady(2 * k + 1)
        misto_ditete = kde[dite]["narozeni"] if dite else ""
        pridej(k, "narozeni", [posun(cb, -45, -16) if zena else posun(cb, -60, -18), posun(svatba, -40, -16), (None, umrti[1])],
               [kde[x][d] for x in (otec, matka) if x for d in ("umrti", "narozeni", "snatek")] + [kde[k]["snatek"], misto_ditete])
        nar = roky(u["narozeni"])
        pridej(k, "umrti", [(cb[0] if cb[0] is None or zena else cb[0] - 1, None), (svatba[0], None), (None, nar[1] + 95 if nar[1] else None),
                            (None, cb[1] + 75 if cb[1] else None)], [misto_ditete, kde[k]["snatek"], kde[k]["narozeni"]])
        if not zena or not par:   # sňatek jednou za pár
            if not par or zije(par):
                continue
            nar_z = roky(ud[par]["narozeni"])
            pridej(k, "snatek", [posun(cb, -20, 1), (nar[0] + 16 if nar[0] else None, None), (nar_z[0] + 15 if nar_z[0] else None, None)],
                   [kde[par]["narozeni"], misto_ditete], partner=par)
    out.sort(key=lambda x: (x["uroven"], x["urad"], x["kniha"] is None, x["k"].bit_length(), x["k"], list(DRUHY).index(x["druh"])))
    return out


def roky_text(x):
    if x["od"] is None and x["do"] is None:
        return "rok neznáme"
    if x["od"] is None:
        return f"před {x['do'] + 1}"
    if x["do"] is None:
        return f"po {x['od'] - 1}"
    return str(x["od"]) if x["od"] == x["do"] else f"{x['od']}–{x['do']}"


def main(argv):
    if argv[:1] in (["-h"], ["--help"]):
        sys.exit(print(__doc__.strip()))
    root = os.environ.get("RODOKMEN_PROJEKT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    def jload(jmeno, jinak):
        cesta = os.path.join(root, "data", jmeno)
        return json.load(open(cesta, encoding="utf-8-sig")) if os.path.exists(cesta) else jinak
    ns = {}
    exec(open(os.path.join(root, "data", "osoby.py"), encoding="utf-8-sig").read(), ns)
    P = ns["P"]
    import precteno
    vse = seznam(P, ns.get("SAME"), jload("zaznamy.json", []), jload("svazky.json", {}), jload("dokumenty.json", []),
                 [(c[1], " ".join(c[2:])) for _, c in precteno.radky_deniku()],
                 obce=jload("mista.json", {}))
    kdo = " ".join(a for a in argv if a != "--vse").strip()
    if kdo:
        vse = [x for x in vse for lidi in [[q for q in (x["k"], x["partner"]) if q]]
               if (int(kdo) in lidi if kdo.isdigit() else any(kdo.lower() in P[q]["n"].lower() for q in lidi))]
        if not vse:
            print(f"„{kdo}“: nic nechybí, nebo taková osoba mezi předky není.")
            return
    nadpisy = {1: "Známe rok i obec", 2: f"Rozmezí do {UZKE} let", 3: "Jen hrubý odhad"}
    for ur, nadpis in nadpisy.items():
        cast = [x for x in vse if x["uroven"] == ur]
        print(f"\n== {nadpis}: {len(cast)}" + (" (vypíše --vse)" if ur == 3 and cast and not kdo and "--vse" not in argv else ""))
        if ur == 3 and not kdo and "--vse" not in argv:
            continue
        for x in cast:
            jm = f"{P[x['k']]['n']} ({x['k']})" + (f" a {P[x['partner']]['n']} ({x['partner']})" if x["partner"] else "")
            dal = [f"kniha {x['kniha']['id']}: {x['kniha']['nazev'][:60]}"] if x["kniha"] else []
            dal += ["možná ještě na matričním úřadě"] * x["urad"] + ([f"deník #{', #'.join(x['denik'][-4:])}"] if x["denik"] else [])
            print(f"  {DRUHY[x['druh']][1]:<8} {jm}: {roky_text(x)}, {('asi ' if x['misto_asi'] else '') + x['misto'] if x['misto'] else 'obec neznáme'}"
                  + (f"  [{'; '.join(dal)}]" if dal else ""))


if __name__ == "__main__":
    main(sys.argv[1:])
