#!/usr/bin/env python3
"""Zajímavosti: rodinné vzorce, které se opakují přes generace, a kontrola stránky Zajímavosti. Pravidla: reference/pribehy.md.

  python3 -I tools/zajimavosti.py vzorce [slovo]   co se opakuje v jedné linii a co napříč rodinami (jen to s tím slovem v názvu)
  python3 -I tools/zajimavosti.py svatby           svatba kvůli dítěti (narozené do osmi měsíců) a dítě před svatbou; kde k výpočtu chybí den narození
  python3 -I tools/zajimavosti.py benjaminci       poslední dítě narozené dlouho po ostatních: po kolika letech a kolik bylo rodičům
  python3 -I tools/zajimavosti.py vyjimky          čím kdo v rodině vybočuje: dramata, tresty, neštěstí, krajní hodnoty
  python3 -I tools/zajimavosti.py rodiny [--vse | číslo]   neúplné rodiny: kde hledat další děti, úmrtí dětí a osud matky (reference/rozsireni.md)
  python3 -I tools/zajimavosti.py linie            co jde jen po mužích (příjmení, usedlost), jen po ženách (stěhování, věk u svatby) a kde se větve spojily
  python3 -I tools/zajimavosti.py kontrola         výběr na webu: délka, počet, opakování příběhů a vyprávění

Rodový vzorec = aspoň tři generace po sobě v jedné linii, nebo víc případů u jednoho páru. Stejný osud v různých rodinách je „osud, který se
opakoval“, o rodu nic neříká. Počítají se přímí předci, u dětí i vlastní sourozenci ze SIDE. Náhoda se srovnává s lidmi ze stejné doby.
Je to výpočet z dat: každý případ ověř v zápisu.
Potraty matriky nezapisovaly, dohledat jdou jen mrtvě narozené děti (většinou až od konce 18. století).
"""
import json, os, re, sys, unicodedata
from datetime import date, timedelta

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TOOLS)
from chronologie import NEJISTE_STAVY, udalosti, zastupna  # noqa: E402
from co_najit import misto  # noqa: E402
from datumy import MAX, MIN, Datum, fakt, najdi  # noqa: E402

ROOT = os.environ.get("RODOKMEN_PROJEKT") or os.path.dirname(TOOLS)
DATA = os.path.join(ROOT, "data")
NEJVIC_VYBER, NEJVIC_SLOV, NEJVIC_SLOV_VZOREC = 40, 45, 80
VZORCE, OSUDY = "Vzorce v rodině", "Osudy, které se opakovaly"   # témata, která jsou na webu první (web/src/lib/osoba.js)
NA_CESTE = 245   # dní od svatby; dřív narozené dítě bylo při svatbě na cestě
BENJAMINEK = 6   # let od předposledního dítěte, a aspoň dvakrát tolik, co mezi ostatními
NEJMIN_DOBA, NEJMIN_PRIPADU = 10, 5  # pod tím se srovnání s náhodou nepočítá
RODINNE = ("Mrtvě", "Nejméně dvě", "Víc nemanželských", "Dvojčata")   # případy u jednoho páru rodičů
MESICE = {m: i for i, m in enumerate("ledna února března dubna května června července srpna září října listopadu prosince".split(), 1)}
MESIC = {m: i for i, m in enumerate("leden únor březen duben květen červen červenec srpen září říjen listopad prosinec".split(), 1)}
REMESLA = {"kovář": r"kovář", "mlynář": r"mlynář", "krejčí": r"krejč[ío]", "švec": r"švec|ševc|obuvník", "tkadlec": r"tkad|soukeník", "tesař": r"tesař",
           "truhlář": r"truhlář", "zedník": r"zedn", "učitel": r"učitel|kantor", "rychtář": r"rychtář", "pastýř a ovčák": r"pastýř|pastuch|ovčák|slouh",
           "řezník": r"řezn", "pekař": r"pekař", "bednář": r"bednář", "kolář": r"kolář", "hrnčíř": r"hrnčíř", "hostinský": r"hostinsk|šenkýř|krčmář",
           "myslivec a hajný": r"mysliv|hajný|lesník|fořt", "železničář": r"železni|dráh|strojvedouc", "horník": r"horník|havíř",
           "sedlák": r"sedlák|rolník|láník", "chalupník a domkář": r"chalupník|domkář", "podruh a nádeník": r"podruh|nádeník"}
PRICINY = {"tuberkulóza a souchotiny": r"tuberkul|souchot|úbyt[ěe]|phthis|lungens", "mrtvice": r"mrtvic|schlag", "srdce": r"srd[ce]|herz",
           "vodnatelnost": r"vodnatel|otok|wasser", "zápal plic": r"zápal\w* plic|zánět\w* plic|lungenentz", "porod": r"porod|šestineděl|omladnic",
           "rakovina": r"rakovin|karcinom|nádor", "cholera": r"choler", "neštovice": r"neštovic", "úraz": r"úraz|usmýk|spad[ln]|zabit|utopi|blesk"}
DRAMATA = {"násilná smrt nebo neštěstí": r"utopil|utonu|zabit|zabil|vražd|usmýk|usmrc|přeje[lt]|zmrzl[ao]?\b|blesk|postřel|zastřel|uhoře|otráv|smrteln\w* úraz|nešťastn\w* náhod|padl\w* (?:v bit|na front|u )",
           "sebevražda": r"sebevra|oběsil|vzal\w* si život", "vězení, soud a útěk": r"vězen|vězn|žalář|odsouzen|trestn|zločin|krádež|zběh|dezert|uprchl|hledán\w* polici",
           "požár a zkáza domu": r"vyhoře|požár|dražb|exekuc", "rozpad rodiny": r"rozveden|rozvod|rozluk|opustil\w* (?:rodin|žen|muž|dět|manžel)|nalezen[ec]c",
           "válka": r"zajat|zajet|raněn|legi[íeo]|koncentra|nezvěstn"}
MRTVE = re.compile(r"mrtvě\s+(?:se\s+)?naro|mrtvoroz|narozen\w* mrtv|potrat", re.I)
KRATCE = re.compile(r"(?:zemřel\w*|žil\w*|umřel\w*)[^.;]{0,25}?\b(\w+)\s+(hodin|dn[íiůy]|dní|týdn|neděl|měsíc)", re.I)
MANZELSKE = re.compile(r"legitim\w+ fili|\bmanželsk(?:á|ý|é) (?:dcera|syn|dítě)|manželského původu", re.I)   # u křtu před (druhou) svatbou rodičů
SOUROZENEC = re.compile(r"\b(sest[rř]|brat[rř]|sourozen|dvojč)", re.I)
NEVLASTNI = re.compile(r"nevlastn|polorod|nejspíš|pravděpodob|možn|otčím|bratranec|sestřenic|\(\?\)", re.I)


def nacti(data=DATA):
    ns = {}
    with open(os.path.join(data, "osoby.py"), encoding="utf-8-sig") as f:
        exec(f.read(), ns)
    return ns.get("P", {}), ns.get("SAME", {}), ns.get("SIDE", []), ns.get("LINES", {})


def zapisy(data=DATA):
    """Křty ze zaznamy.json: {klíč: (datum, název)}, jen s datem aspoň na měsíc."""
    try:
        with open(os.path.join(data, "zaznamy.json"), encoding="utf-8-sig") as f:
            return {r["klic"]: (d, str(r.get("nazev", ""))) for r in json.load(f) if r.get("druh") == "N" for d in [datum_zapisu(r.get("datum"))] if d}
    except (OSError, ValueError, KeyError, TypeError):
        return {}


def datum_zapisu(t):
    """„5. 1. 1744“, „1744-01-05“ nebo „leden 1744“ → Datum, jinak None."""
    t = str(t or "").strip()
    a = re.fullmatch(r"(\d{1,2})\. ?(\d{1,2})\. ?(\d{4})", t)
    b = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", t)
    c = re.fullmatch(r"(\w+) (\d{4})", t)
    try:
        if a or b:
            od = do = date(int(a[3]), int(a[2]), int(a[1])) if a else date(int(b[1]), int(b[2]), int(b[3]))
        elif c and c[1].lower() in MESIC:
            m, rok = MESIC[c[1].lower()], int(c[2])
            od, do = date(rok, m, 1), date(rok + m // 12, m % 12 + 1, 1) - timedelta(days=1)
        else:
            return None
    except ValueError:
        return None
    return Datum(od, do, False, t, od.year)


def cislem(t):
    """„5. ledna 1820“ → „5. 1. 1820“."""
    return re.sub(r"(\d{1,2}\.)\s*(%s)\s+(\d{4})" % "|".join(MESICE), lambda m: f"{m[1]} {MESICE[m[2]]}. {m[3]}", t)


def narozeni_side(s):
    """Narození příbuzného ze SIDE: datum z textu, jinak rok ze jména. „Bratr Jana (* 1866). Narozen 19. 4. 1853“ → 19. 4. 1853."""
    n = s.get("n", "")
    ze_jmena = None if re.search(r"×|svatb|provd|†", n) and "*" not in n else najdi(n)     # „Jan (svatba 1770)“ není rok narození
    # datum v závorce patří někomu jinému: „bratr Jana (* 1866)“, „(manžel Petr, * 1943)“
    t = re.sub(r"\([^)]*\*[^)]*\)", "", cislem(str(s.get("t", ""))))
    m = re.search(r"(?:\*|\b[Kk]řest|\b(?:[Pp]ok|[Kk])řtěn\w*|\b[Nn]arozen\w*)\s*(?=\d)", t)
    d = najdi(t[m.end():m.end() + 14]) if m else None
    if d and ze_jmena and MIN not in (d.od, ze_jmena.od) and MAX not in (d.do, ze_jmena.do) and abs(d.od.year - ze_jmena.od.year) > 2 and not ze_jmena.od <= d.od <= ze_jmena.do:
        return ze_jmena                       # v textu je dřív datum jiného člověka
    return d or ze_jmena


def den(d):
    return d.od if d and d.od == d.do else None


def mezera(a, b):
    """Nejmenší a největší možný počet let mezi dvěma daty, nebo None."""
    if not a or not b or MIN in (a.od, b.od) or MAX in (a.do, b.do):
        return None
    return (b.od - a.do).days / 365.25, (b.do - a.od).days / 365.25


class Rodina:
    def __init__(self, P, SAME=None, SIDE=(), krty=None):
        self.P, self.SAME, self.krty = P, SAME or {}, krty or {}
        self.lide = [k for k in sorted(k for k in P if isinstance(k, int)) if k not in self.SAME and not zastupna(P[k])]
        self.u = {k: udalosti(P, k) for k in self.lide}
        self.deti, self.dvojcata = {k: [] for k in self.lide}, {}
        self.side = {}
        self.bok, self.mrtve, self.male, self.nemanz = {k: [] for k in self.lide}, {}, {}, {}
        for s in SIDE:
            k, t = self.SAME.get(s.get("k"), s.get("k")), cislem(str(s.get("t", "")))
            self.side.setdefault(k, []).append(s)
            if k in self.bok:
                self.bok[k].append((s.get("n", "?"), t))
                if SOUROZENEC.search(t[:60]) and re.search(r"nemanžel|otce? (?:kněz |farář )?nezaps|syn (?:tehdy )?svobodné|dcera (?:tehdy )?svobodné", t, re.I):
                    self.nemanz.setdefault(k, []).append(s.get("n", "?"))
            if k not in self.deti or re.match(r"\W*(?:synov|neteř|strýc|tet[ay]\b|švag|zeť|sestřen|bratran)", t, re.I) or not SOUROZENEC.search(t[:60]) or NEVLASTNI.search(t[:90] + s.get("n", "")):
                continue
            d = narozeni_side(s)
            smrt = re.search(r"†\s*(?=\d)", t)
            um = najdi(t[smrt.end():smrt.end() + 14]) if smrt else None
            if MRTVE.search(t):
                self.mrtve.setdefault(k, []).append(s.get("n", "?"))
            elif KRATCE.search(t) or d and um and den(um) and den(d) and 0 <= (den(um) - den(d)).days < 366:
                self.male.setdefault(k, []).append(s.get("n", "?"))
            if d:
                self.deti[k].append((s.get("n", "?") + ("" if s.get("r") else " [bez zápisu]"), d))
            if re.search(r"\bdvojč", t[:200], re.I):
                self.dvojcata[k] = s.get("n", "?")

    def rok(self, k):
        """Rok narození i přibližný; neznámý se odhadne podle dítěte (o 30 let dřív)."""
        d = self.u[k]["narozeni"] if k in self.u else None
        if d and d.od != MIN and d.do != MAX and d.do.year - d.od.year <= 30:
            return (d.od.year + d.do.year) // 2
        return self.rok(k // 2) - 30 if k > 1 and k // 2 in self.u and self.rok(k // 2) else None

    def j(self, k):
        return self.SAME.get(k, k)

    def rodice(self, k):
        return [r for r in (self.j(2 * k), self.j(2 * k + 1)) if r in self.u]

    def jmeno(self, k):
        p = self.P[k]
        return f"{p['n']} ({k}{', ' + p['y'] if p.get('y') else ''})" + (" [vazba nejistá]" if p.get("st") in NEJISTE_STAVY else "")

    def deti_paru(self, k):
        """Děti rodičů osoby k i s ní: vlastní sourozenci, příbuzní zapsaní jako „syn Víta a Ludmily“ a děti z faktu rodiče „děti: Jan 1820“."""
        out = [(self.P[k]["n"], self.u[k]["narozeni"])] + self.deti[k]
        kmen = lambda r: self.P[r]["n"].split()[0][:3].lower()
        rod = self.rodice(k)
        if len(rod) == 2:
            for s in self.side.get(k, []):
                t = str(s.get("t", ""))[:220]
                m = re.search(r"\b(?:syn|dcera|dítě|děti)\b(.*)", t, re.I | re.S)
                if m and not any(n.split(" [")[0] == s.get("n") for n, _ in out) and not re.search(r"nevlastn|polorod|z prvního|z druhého", t, re.I) and re.search(rf"\b{kmen(rod[0])}\w*\b[^.]{{0,40}}\ba\s+{kmen(rod[1])}", m[1], re.I):
                    out.append((s.get("n", "?"), narozeni_side(s)))
        out = [(n, d) for n, d in out if d and d.od != MIN and d.do != MAX]
        for r in rod:                         # dítě narozené po smrti rodiče patří do jiného manželství (otec: do 300 dní může být jeho)
            um = self.u[r]["umrti"]
            if um and um.do != MAX:
                out = [(n, d) for n, d in out if (d.od - um.do).days <= (0 if r % 2 else 300)]
        for r in rod:
            f = next((x for x in self.P[r].get("f", []) if isinstance(x, str) and re.match(r"děti[^:]*:", x)), None)
            if f and svateb(self.P[r]) == 1:
                for n, rok in re.findall(r"([^\W\d_]+) (\d{4})", f.split(":", 1)[1]):
                    if not n[0].isupper() or any(s.get("n", "").startswith(n[:3]) and rok in s.get("n", "") + str(s.get("t", "")) and re.search(r"nevlastn|polorod", str(s.get("t", "")), re.I) for s in self.side.get(k, [])):
                        continue
                    if not any(n[:3].lower() == x.split()[0][:3].lower() and d.od.year <= int(rok) <= d.do.year for x, d in out):
                        out.append((f"{n} (* {rok})", najdi(rok)))
        return [(n, self.upresni(n, d, k, rod)) for n, d in out]

    def upresni(self, n, d, k, rod):
        """Známe-li jen rok narození, vezme přesnější datum z jediného křtu téhož jména a příjmení v zápisech rodiny."""
        if den(d) or not self.krty:
            return d
        kmen = re.sub(r"(?<=^..)[ae]$", "", n.split()[0].lower())[:3]     # „Ema“ je v názvu „Křest Emy …“
        klice = {r for x in [self.P[k], *(self.P[r] for r in rod), *self.side.get(k, [])] for r in x.get("r") or []}
        prijmeni = {self.P[r]["n"].split()[-1].strip("()?")[:3].lower() for r in rod if len(self.P[r]["n"].split()) > 1}
        kand = {(z[0].od, z[0].do): z[0] for z in (self.krty.get(r) for r in klice) if z and d.od <= z[0].od and z[0].do <= d.do
                and re.search(rf"\b{re.escape(kmen)}", z[1].split("(")[0].lower()) and any(len(x) == 3 and x in z[1].lower() for x in prijmeni)}
        return next(iter(kand.values())) if len(kand) == 1 else d

    def snatek(self, k):
        """Den svatby rodičů osoby k, jen když je u jednoho z nich jediný sňatek nebo sedí příjmení partnera."""
        o, m = self.j(2 * k), self.j(2 * k + 1)
        for a, b in ((o, m), (m, o)):
            if a not in self.u:
                continue
            sn = [(f, x[1]) for f in self.P[a].get("f", []) for x in [fakt(f)] if x and x[0] == "×" and x[1]]
            prijmeni = (self.P.get(b, {}).get("n", "").split() or [""])[-1].strip("()?")[:4]
            sedi = [d for f, d in sn if len(prijmeni) == 4 and prijmeni in f] or ([sn[0][1]] if sn and svateb(self.P[a]) == 1 else [])
            if sedi and den(sedi[0]):
                return den(sedi[0])
        return None


CIZI = re.compile(r"\([^)]*\)|„[^“”]*[“”]|\b(?:syn|dcer|manžel|vdov|otc|otec|matk|bratr|sestr|kmot|svěd|tchán|zeť|zet|švagr|soused|pán|u|od|po|s|se)\w{0,3}\b[^;]*", re.I)
BEZNE = ("sedlák", "chalupník", "podruh", "Narodili", "Jméno")   # běžný stav, výrazný až po pěti generacích


def svateb(p):
    """Kolik různých svateb má osoba. Táž svatba bývá ve faktech dvakrát (z matriky a z vývodu), proto podle roku a pořadí."""
    x = [f.strip() for f in p.get("f", []) if isinstance(f, str) and re.match(r"\s*(\d\.\s*)?×", f)]
    roky = {m[0] for f in x for m in [re.search(r"\b1[4-9]\d\d\b|\b20\d\d\b", f[:45])] if m}
    por = [int(m[1]) for f in x for m in [re.match(r"(\d)\.\s*×", f)] if m]
    return max([len(roky), 1 if x else 0, *por])


def fakty(p):
    """Fakta o osobě samé (ne okolnosti zápisu, rodiče, děti ani zmínky o jiných lidech)."""
    return [CIZI.sub(" ", f) for f in p.get("f", []) if isinstance(f, str) and not re.match(r"(okolnosti|v zápis|syn|dcera|děti|manžel|vdov|otec|matka|kmot|svěd|bratr|sestr|sourozen)", f.strip(), re.I)]


def drama(R, k, rx, jen_sourozenci=False):
    """[(kdo, úryvek)] z faktů osoby a jejích příbuzných v SIDE."""
    out = []
    for kdo, t in [("", f) for f in R.P[k].get("f", []) if isinstance(f, str) and not re.match(r"\s*(okolnosti|v zápis)", f)] + [
            b for b in R.bok[k] if not jen_sourozenci or SOUROZENEC.search(b[1][:60])]:
        m = re.search(rf"[^.;|]{{0,60}}(?:{rx})[^.;|]{{0,60}}", t, re.I)
        if m:
            out.append((kdo, (f"{kdo}: " if kdo else "") + " ".join(m[0].split())))
    return out


def vyjimky(R):
    """[(název, [řádky])]: dramata po druzích a krajní hodnoty v rodině."""
    out = []
    for nazev, rx in DRAMATA.items():
        x = [f"{R.jmeno(k)}: {d[1]}" for k in R.lide for d in drama(R, k, rx)]
        out.append((nazev[0].upper() + nazev[1:], x))
    let = {k: mezera(R.u[k]["narozeni"], R.u[k]["umrti"]) for k in R.lide}
    nej = lambda f, n=3: [f"{R.jmeno(k)}: {t}" for _, k, t in sorted(f, reverse=True)[:n]]
    out.append(("Nejvyšší věk", nej([(v[0], k, f"nejméně {int(v[0])} let") for k, v in let.items() if v and 0 < v[0] < 110])))
    vek = [(k, r, mezera(R.u[r]["narozeni"], R.u[k]["narozeni"])) for k in R.lide for r in R.rodice(k)]
    vek = [(k, r, v[0]) for k, r, v in vek if v and v[1] - v[0] < 2.1 and v[0] > 0]
    out.append(("Nejmladší matky", nej([(-v, r, f"{int(v)} let u narození: {R.P[k]['n']}") for k, r, v in vek if r % 2])))
    out.append(("Nejstarší otcové", nej([(v, r, f"{int(v)} let u narození: {R.P[k]['n']}") for k, r, v in vek if not r % 2])))
    out.append(("Nejvíc známých dětí v rodině", nej([(len(d) + 1, k, f"nejméně {len(d) + 1} dětí rodičů této osoby") for k, d in R.deti.items() if len(d) >= 5])))
    sn = {k: svateb(R.P[k]) for k in R.lide}
    out.append(("Nejvíc svateb", nej([(n, k, f"{n} svatby") for k, n in sn.items() if n >= 3])))
    return [(n, x) for n, x in out if x]


def svatba_a_dite(R):
    """(na_ceste, pred, mozna, posuzovatelní): první známé dítě páru proti svatbě, {k: (dní, kdo, svatba)}; k = dítě v přímé linii.
    mozna = narození známe jen na rok nebo měsíc a svatba kvůli dítěti se tím nevylučuje: {k: (kdo, svatba, mez, podíl dní před mezí)}."""
    na_ceste, pred, mozna, posuz = {}, {}, {}, set()
    for k in R.lide:
        s = R.snatek(k)
        deti = R.deti_paru(k) if s else []
        dny = sorted((den(d), n) for n, d in deti if den(d))
        dni = (dny[0][0] - s).days if dny else None
        if dni is not None and dni > -5000:
            posuz.add(k)
            if 0 <= dni < NA_CESTE:
                na_ceste[k] = (dni, dny[0][1], s)
            elif dni < 0 and not MANZELSKE.search(o_diteti(R, k, dny[0][1])):
                pred[k] = (dni, dny[0][1], s)
        if k not in na_ceste and k not in pred:
            for n, d in deti:                 # známe jen měsíc, ale celý je dost brzy po svatbě
                if not den(d) and (d.od - s).days >= 0 and (d.do - s).days < NA_CESTE:
                    na_ceste[k] = ((d.do - s).days, n + " nejvýš", s)
                    posuz.add(k)
                    break
        if k not in na_ceste and k not in pred:
            for n, d in deti:
                if not den(d) and (d.do - d.od).days < 366 and (d.od - s).days < NA_CESTE and (d.do - s).days >= 0:
                    mez = s + timedelta(days=NA_CESTE)
                    mozna[k] = (n, s, mez, (mez - max(d.od, s)).days / ((d.do - d.od).days + 1))
                    break
    return na_ceste, pred, mozna, posuz


def konce_manzelstvi(R, k):
    """[(den, čím)]: kdy osobě skončilo manželství (úmrtí partnera nebo rozvod), jen s celým datem."""
    out = {}
    def pridej(text, cim):
        m = re.match(r"\D{0,60}?(\d{1,2}\. ?\d{1,2}\. ?\d{4})", cislem(text))
        d = den(datum_zapisu(m[1])) if m else None
        if d:
            out.setdefault(d, cim)
    for f in R.P[k].get("f", []):
        if not isinstance(f, str):
            continue
        for rx, cim in ((r"\bovdověla?\b", "ovdovění"), (r"\brozveden\w*|\brozvod\w*", "rozvod")):
            m = re.search(rx, f, re.I)
            if m:
                pridej(f[m.end():], cim)
        if re.match(r"(?:první|druh[áý]|třetí) (?:žena|muž|manžel)", f, re.I) and (m := re.search(r"†|zemřela?\b", f)):
            pridej(f[m.end():], "ovdovění")
    for s in R.side.get(k, []):
        t = str(s.get("t", ""))
        if re.match(r"(?:první|druh[áý]|třetí|čtvrt[áý]) (?:žena|muž|manžel)", t, re.I) and (m := re.search(r"†|\b[Zz]emřela?\b|\b[Pp]ohřbili \w+", t)):
            pridej(t[m.end():], "ovdovění")
    u = R.u.get(R.j(k ^ 1)) if k > 1 else None
    if u and den(u["umrti"]):
        out.setdefault(den(u["umrti"]), "ovdovění")
    return sorted(out.items())


def mezi_vztahy(R):
    """(poceti, rychle, po_otci, bez_data): dítě počaté, dokud trval předchozí vztah; nová svatba do dvou měsíců po ovdovění;
    dítě narozené po smrti otce; kdo se rozvedl a den neznáme. Počítá se jen z celých dat."""
    poceti, rychle, po_otci, bez_data = {}, {}, {}, []
    for k in R.lide:
        konce = konce_manzelstvi(R, k)
        svatby = {den(x[1]) for f in R.P[k].get("f", []) for x in [fakt(f)] if x and x[0] == "×" and x[1] and den(x[1])}
        for s in R.side.get(k, []):
            m = re.match(r"(?:první|druh[áý]|třetí|čtvrt[áý]) (?:žena|muž|manžel)[^×]*?(?:×|[Ss]vatba|[Vv]zali se|[Vv]dávala se)\s*(\d{1,2}\. ?\d{1,2}\. ?\d{4})", cislem(str(s.get("t", ""))), re.I)
            if m and den(datum_zapisu(m[1])):
                svatby.add(den(datum_zapisu(m[1])))
        for s in svatby:
            e = max((x for x in konce if x[0] <= s), default=None)
            if e and e[1] == "ovdovění" and (s - e[0]).days <= 61:
                rychle[k, s] = (s - e[0]).days
        rozvod = [f for f in R.P[k].get("f", []) if isinstance(f, str) and re.search(r"\brozveden", f, re.I)]
        if len(rozvod) > sum(c == "rozvod" for _, c in konce):
            bez_data.append(k)
    videne = set()
    for k in R.lide:
        rod = tuple(R.rodice(k))
        if len(rod) < 2 or rod in videne:
            continue
        videne.add(rod)
        deti, s = sorted((den(d), n) for n, d in R.deti_paru(k) if den(d)), R.snatek(k)
        for r in rod if s and deti else ():
            e = max((x for x in konce_manzelstvi(R, r) if x[0] <= s), default=None)
            if e and -730 < (deti[0][0] - e[0]).days < NA_CESTE:   # mnohem starší dítě je z předchozího manželství
                poceti[k, r] = (*deti[0], *e, s)
        um = den(R.u[rod[0]]["umrti"]) if not rod[0] % 2 else None
        vsechny = {n: den(d) for n, d in R.deti_paru(k) + R.deti[k] if d and den(d)}
        for n, d in vsechny.items() if um else ():
            if 0 < (d - um).days <= 3650:     # víc než 300 dní: otcem je někdo jiný, nebo je chyba v datech
                po_otci[k, n] = (d - um).days
    return poceti, rychle, po_otci, bez_data


def o_diteti(R, k, kdo):
    """Všechno, co data píšou o dítěti jménem kdo z rodiny předka k."""
    texty = [f for f in R.P[k].get("f", []) if isinstance(f, str)] if kdo == R.P[k]["n"] else []
    return "\n".join(texty + [str(s.get("t", "")) for s in R.side.get(k, []) if s.get("n") == kdo.split(" [")[0]])


def otcovstvi(R, k, kdo):
    """Co data říkají o otci dítěte narozeného před svatbou: úryvek o uznání nebo zapsání otce, jinak „“."""
    for t in o_diteti(R, k, kdo).split("\n"):
        m = re.search(r"(?:[^\s;]+ ){0,8}[^\s;]*(?:legitim|uznal|otcovstv|za otce|přihlásil (?:k|při)|otec (?:neuveden|nezaps|neznám)|nemanžel)[^;]{0,60}(?!\w)", t, re.I)
        if m:
            return " ".join(m[0].split())
    return ""


def vypis_mezi_vztahy(R):
    poceti, rychle, po_otci, bez_data = mezi_vztahy(R)
    datum = lambda d: f"{d.day}. {d.month}. {d.year}"
    print(f"\n# DÍTĚ POČATÉ ZA PŘEDCHOZÍHO VZTAHU: {len(poceti)}×")
    for (k, r), (d, n, e, cim, s) in poceti.items():
        print(f"   {R.jmeno(r)}: {cim} {datum(e)}, svatba {datum(s)}, dítě {n} {datum(d)}, tedy {(d - e).days} dní po konci předchozího vztahu")
    print(f"\n# NOVÁ SVATBA DO DVOU MĚSÍCŮ PO OVDOVĚNÍ: {len(rychle)}×")
    for (k, s), dni in sorted(rychle.items(), key=lambda x: x[1]):
        print(f"   {R.jmeno(k)}: {datum(s)}, {dni} dní po úmrtí partnera")
    print(f"\n# DÍTĚ NAROZENÉ PO SMRTI OTCE: {len(po_otci)}×")
    for (k, n), dni in po_otci.items():
        print(f"   {' a '.join(R.P[r]['n'] for r in R.rodice(k))} (děti předka {k}): {n}, {dni} dní po otcově smrti" + (" – otcem je někdo jiný, nebo je chyba v datech" if dni > 300 else ""))
    if bez_data:
        print("\n# ROZVOD BEZ DATA: " + ", ".join(R.jmeno(k) for k in bez_data) + "\n   Den bývá v dodatečném záznamu u první svatby a v dokladech k druhé (sbírka listin matričního úřadu).")


def benjaminci(R):
    """({k: (kdo, let od předchozího, předchozí, kolikáté, [(rodič, věk)])}, posuzovatelní): poslední známé dítě dlouho po ostatních."""
    out, posuz, videne = {}, set(), {}
    for k in R.lide:
        rod = tuple(R.rodice(k))
        if len(rod) < 2:
            continue
        if rod in videne:                     # další předek z téže rodiny
            if videne[rod] in posuz:
                posuz.add(k)
            if videne[rod] in out:
                out[k] = out[videne[rod]]
            continue
        videne[rod] = k
        deti = sorted((x for x in R.deti_paru(k) if (x[1].do - x[1].od).days < 366 and ", " not in x[0].split("(")[0]), key=lambda x: (x[1].od, x[1].do))
        if len(deti) < 3:
            continue
        posuz.add(k)
        po = [max(0, mezera(a[1], b[1])[0]) for a, b in zip(deti, deti[1:])]
        if po[-1] >= BENJAMINEK and po[-1] >= 2 * max(po[:-1]):
            vek = [(r, mezera(R.u[r]["narozeni"], deti[-1][1])) for r in rod]
            matka = next((v[0] for r, v in vek if r % 2 and v), None)
            if matka is not None and matka >= 50 or matka is None and mezera(deti[0][1], deti[-1][1])[0] > 27:
                continue                      # to už není dítě téže matky, ale chyba nebo jiný člověk
            out[k] = (deti[-1][0], int(po[-1]), deti[-2][0], len(deti), [(r, int(v[0])) for r, v in vek if v and v[1] - v[0] < 2.1])
    return out, posuz


def vypis_benjaminci(R):
    f, posuz = benjaminci(R)
    rodin = {tuple(R.rodice(k)): k for k in sorted(f, reverse=True)}.values()
    print(f"# BENJAMÍNCI: {len(rodin)}× z {len({tuple(R.rodice(k)) for k in posuz})} rodin, kde známe aspoň tři děti s rokem narození")
    for k in sorted(rodin, key=lambda k: -f[k][1]):
        kdo, let, pred, n, vek = f[k]
        print(f"   {' a '.join(R.P[r]['n'] for r in R.rodice(k))} (děti předka {k}): {kdo}, {n}. známé dítě, nejméně {let} let po předchozím ({pred})"
              + "".join(f"; {'matce' if r % 2 else 'otci'} bylo {v}" for r, v in vek))
    print("\nMezeru může dělat i dítě, které ještě neznáme, nebo zemřelé či mrtvě narozené: projdi v matrice roky mezi oběma dětmi, než to napíšeš.")


def vypis_svatby(R):
    na_ceste, pred, mozna, posuz = svatba_a_dite(R)
    par = lambda k: " a ".join(R.P[r]["n"] for r in R.rodice(k)) or f"rodiče: {R.jmeno(k)}"
    datum = lambda d: f"{d.day}. {d.month}. {d.year}"
    sklonuj = lambda n, par, moc: f"{n} {par if n < 5 else moc}"
    kdy = lambda dni: "v den svatby" if dni == 0 else f"{dni} dní po svatbě" if dni < 14 else sklonuj(round(dni / 7), 'týdny', 'týdnů') + " po svatbě"
    rodin = lambda f: {tuple(R.rodice(k)) or k: k for k in f}.values()     # sourozenci v přímé linii = jedna rodina
    print(f"# SVATBA KVŮLI DÍTĚTI: {len(rodin(na_ceste))}× z {len(rodin(posuz))} párů, u kterých známe den svatby i narození")
    for k in sorted(rodin(na_ceste), key=lambda k: na_ceste[k][2]):
        dni, kdo, s = na_ceste[k]
        print(f"   {datum(s)} {par(k)} (děti předka {k}): {kdo} {kdy(dni)}")
    print(f"\n# DÍTĚ PŘED SVATBOU RODIČŮ: {len(rodin(pred))}×")
    for k in sorted(rodin(pred), key=lambda k: pred[k][2]):
        dni, kdo, s = pred[k]
        print(f"   {datum(s)} {par(k)} (děti předka {k}): {kdo} {sklonuj(-dni // 365, 'roky', 'let') if dni <= -730 else sklonuj(-dni // 30, 'měsíce', 'měsíců') if dni <= -60 else f'{-dni} dní'} před svatbou; "
              + (f"o otci: „{o}“" if (o := otcovstvi(R, k, kdo)) else "kdo se hlásil za otce, v datech není: ověř v křtu (poznámka o uznání nebo legitimaci)"))
    # čím víc dní roku vychází před hranici, tím spíš to platí; pod třetinou nestojí za hledání
    nadeje = {k: v for k, v in mozna.items() if v[3] >= 1 / 3}
    if nadeje:
        print(f"\n# MOŽNÁ TAKÉ: {len(rodin(nadeje))}× – známe jen rok narození. Od nejnadějnějších; den doplň z křtu nebo se zeptej rodiny")
        for k in sorted(rodin(nadeje), key=lambda k: -mozna[k][3]):
            kdo, s, mez, _ = mozna[k]
            print(f"   {datum(s)} {par(k)} (děti předka {k}): {kdo}, platí při narození před {datum(mez)}")
    vypis_mezi_vztahy(R)
    print("\nPrvní známé dítě nemusí být první. Osm měsíců je opatrná hranice, dítě mohlo přijít i předčasně. Nemanželské děti a řady přes generace: vzorce svatb."
          "\nPiš, co je v zápisech, ne proč se vzali. U lidí z posledních 100 let se nejdřív zeptej uživatele (reference/soukromi.md).")


def vzorce(R):
    """[(název, {k: popis}, posuzovatelní | None, přenos)]; k je dítě nebo osoba. přenos = přes koho se řada počítá: „oba“, „stejné pohlaví“."""
    P, u, out = R.P, R.u, []

    def pridej(nazev, f, e=None, prenos="oba"):
        if len(f) >= 2:
            out.append((nazev, f, e, prenos))

    na_ceste, driv, _, e_sv = svatba_a_dite(R)
    brzy = {k: f"{kdo} {dni} dní po svatbě rodičů" for k, (dni, kdo, _) in na_ceste.items()}
    pred = {k: f"{kdo} {-dni} dní před svatbou rodičů" for k, (dni, kdo, _) in driv.items()}
    for k in R.lide:
        vlastni = " | ".join(f for f in P[k].get("f", []) if isinstance(f, str) and re.match(r"\s*(\*|nemanž|legitim)", f))
        if re.search(r"nemanž|legitim|otec neuveden", vlastni) or zastupna(P.get(2 * k, {"n": "x"})):
            pred.setdefault(k, "nemanželské dítě nebo otec nezapsán")
            e_sv.add(k)
    for k in R.lide:
        porod = next((f for r in R.rodice(k) for f in P[r].get("f", []) if isinstance(f, str) and re.search(r"porodil\w*[^;]*nemanžel|nemanželsk\w+ (?:dcer|syn|dět|dít)", f)
                      and not re.match(r"\s*(?:\*|nemanž|\d{4} kmot|kmot|okolnosti|křt)", f)), None)
        if k not in pred and (k in R.nemanz or porod):
            pred[k] = f"v rodině nemanželské dítě: {', '.join(R.nemanz.get(k, [])) or porod[:70]}"
    pridej("Dítě před svatbou, na cestě při svatbě nebo bez zapsaného otce", {**brzy, **pred}, e_sv)

    ben, e_b = benjaminci(R)
    pridej("Benjamínek, poslední dítě dlouho po ostatních", {k: f"{x[0]} {x[1]} let po předchozím" for k, x in ben.items()}, e_b)

    pohrobci, e_p = {}, set()
    for k in R.lide:
        o = R.j(2 * k)
        um = u[o]["umrti"] if o in u else None
        if um and den(um):
            e_p.add(k)
            po = [(n, (den(d) - den(um)).days) for n, d in [(P[k]["n"], u[k]["narozeni"])] + R.deti[k] if den(d) and 0 < (den(d) - den(um)).days <= 300]
            if po:
                pohrobci[k] = f"{po[0][0]} {po[0][1]} dní po smrti otce"
        if k not in pohrobci:
            t = [("", f) for f in P[k].get("f", []) if isinstance(f, str) and re.match(r"\s*(\*|naroz|pohrob)", f)] + [b for b in R.bok[k] if SOUROZENEC.search(b[1][:60])]
            slovo = next((n or P[k]["n"] for n, f in t if re.search(r"pohrob[ek]|posth?um|narozen\w* po smrti otce|po otcově smrti", f, re.I)), None)
            if slovo:
                pohrobci[k] = f"{slovo}: podle zápisu narozeno po smrti otce"
    pridej("Dítě narozené po smrti otce", pohrobci, e_p)

    ztrata, e_z, rozdil, e_r, mlada, stary, e_v = {}, set(), {}, set(), {}, {}, set()
    for k in R.lide:
        b, zname = u[k]["narozeni"], 0
        for r in R.rodice(k):
            m = mezera(b, u[r]["umrti"])
            zname += bool(m)
            if m and m[1] < 15 and m[0] > -1:
                co = "otce" if r % 2 == 0 else "matku"
                ztrata[k] = (ztrata[k] + " i " if k in ztrata else "ztratil " if k % 2 == 0 else "ztratila " if k > 1 else "přišel nebo přišla o rodiče: ") + (f"{co} před narozením" if m[1] <= 0 else f"{co} v prvním roce" if m[1] < 1.1 else f"{co} v {max(1, int(m[0]))} letech")
            v = mezera(u[r]["narozeni"], b)
            if v and v[0] > 0:
                e_v.add(k)
                if r % 2 and v[1] < 20.5:
                    mlada[k] = f"matce bylo {int(v[0])}"
                if not r % 2 and v[0] >= 50:
                    stary[k] = f"otci bylo {int(v[0])}"
        if zname == 2:
            e_z.add(k)
        if len(R.rodice(k)) == 2:
            o, m = R.rodice(k)
            v = mezera(u[o]["narozeni"], u[m]["narozeni"])
            if v:
                e_r.add(k)
                if min(abs(v[0]), abs(v[1])) >= 12 and v[0] * v[1] > 0:
                    rozdil[k] = f"{'otec' if v[0] > 0 else 'matka'} rodiny starší o {int(min(abs(v[0]), abs(v[1])))} let"
    pridej("Dítě, které brzy ztratilo rodiče (do 15 let)", ztrata, e_z)
    pridej("Velký věkový rozdíl rodičů (od 12 let)", rozdil, e_r)
    pridej("Matka do dvaceti let", mlada, e_v)
    pridej("Otec po padesátce", stary, e_v)

    pridej("Mrtvě narozené děti", {k: ", ".join(n) for k, n in R.mrtve.items()})
    pridej("Víc nemanželských dětí v jedné rodině", {k: ", ".join(n) for k, n in R.nemanz.items() if len(n) >= 2})
    pridej("Nejméně dvě děti zemřelé do roka", {k: f"{len(n)}: " + ", ".join(n)[:80] for k, n in R.male.items() if len(n) >= 2})
    for nazev, rx in DRAMATA.items():
        pridej(f"Drama: {nazev}", {k: d[0][1] for k in R.lide for d in [drama(R, k, rx, True)] if d})

    znovu = {}
    for k in R.lide:
        n = svateb(P[k])
        if n >= 2:
            znovu[k] = f"{n} svatby"
    pridej("Druhá a další svatba", znovu, {k for k in R.lide if svateb(P[k])})

    vek80, e80 = {}, set()
    for k in R.lide:
        m = mezera(u[k]["narozeni"], u[k]["umrti"])
        if m and m[0] > 0:
            e80.add(k)
            if m[0] >= 80:
                vek80[k] = f"{int(m[0])} let"
    pridej("Dožili se osmdesátky", vek80, e80)

    dvoj = {k: R.dvojcata[k] for k in R.dvojcata}
    for k in R.lide:
        dny = [den(d) for _, d in [("", u[k]["narozeni"])] + R.deti[k] if den(d)]
        if len(dny) > len(set(dny)) and R.deti[k]:
            dvoj.setdefault(k, "dvě děti narozené v jeden den (nebo totéž dítě zapsané dvakrát)")
    pridej("Dvojčata", dvoj)

    krestni = lambda k: P[k]["n"].split()[0]
    jm, e_j = {}, set()
    for k in R.lide:
        r = R.j(2 * k + (0 if k % 2 == 0 else 1))
        if k > 1 and r in u:
            e_j.add(k)
            if krestni(k) == krestni(r) and len(krestni(k)) > 2:
                jm[k] = f"{krestni(k)} po {'otci' if k % 2 == 0 else 'matce'}"
    pridej("Jméno po otci nebo matce", jm, e_j, "stejné pohlaví")

    obec = {}
    for k in R.lide:
        for f in P[k].get("f", []):
            if isinstance(f, str) and f.strip().startswith("*") and misto(f):
                obec[k] = misto(f)
                break
    ob, e_o = {}, set()
    for k in obec:
        r = [x for x in R.rodice(k) if x in obec]
        if r:
            e_o.add(k)
            if any(obec[x][:5] == obec[k][:5] for x in r):
                ob[k] = obec[k]
    pridej("Narodili se tam, kde rodič", ob, e_o)

    for nazev, rx in REMESLA.items():
        pridej(f"Řemeslo a stav: {nazev}", {k: nazev for k in R.lide if k % 2 == 0 and any(re.search(rx, f, re.I) for f in fakty(P[k]) if not re.match(r"\s*[*×]", f))},
               None, "stejné pohlaví")
    zemreli = {}
    for k in R.lide:
        t = " | ".join(f for f in P[k].get("f", []) if isinstance(f, str) and re.search(r"příčin", f))
        if t:
            zemreli[k] = t[t.index("příčin"):]
    for nazev, rx in PRICINY.items():
        pridej(f"Příčina smrti: {nazev}", {k: zemreli[k][:70] for k in zemreli if re.search(rx, zemreli[k], re.I)}, set(zemreli))
    return out


def rady(R, f, prenos):
    """Nepřerušené řady rodič → dítě, od nejstaršího, nejdelší první; kratší část delší řady se nevypisuje."""
    def cesty(k):
        kam = [r for r in (R.rodice(k) if prenos == "oba" else [R.j(2 * k + k % 2)]) if r in f]
        return [[k] + c for r in kam for c in cesty(r)] or [[k]]
    out = []
    for k in sorted(f):
        out += [r for r in cesty(k) if len(r) >= 2 and not any(set(r) <= set(x) for x in out)]
    return sorted((r[::-1] for r in out), key=len, reverse=True)


def sila(R, f, e, prenos):
    """(dvojic rodič–dítě, kolik by jich vyšlo náhodou | None = nelze posoudit). Každý se srovnává jen s lidmi narozenými do 40 let
    od něj: co bylo ve své době běžné, nemá vypadat jako rodinný vzorec."""
    par = lambda k: [r for r in (R.rodice(k) if prenos == "oba" else [R.j(2 * k + k % 2)])]
    if not e:
        return sum(1 for k in f for r in par(k) if r in f), None
    je = sum(1 for k in f for r in par(k) if r in f and k in e and r in e)
    podil = {}
    for k in e:
        doba = [x for x in e if R.rok(k) and R.rok(x) and abs(R.rok(x) - R.rok(k)) <= 40]
        if len(doba) >= NEJMIN_DOBA:
            podil[k] = sum(1 for x in doba if x in f) / len(doba)
    dvojic = [(k, r) for k in e for r in par(k) if r in e]
    zname = [podil[k] * podil[r] for k, r in dvojic if k in podil and r in podil]
    if len(set(f) & e) < NEJMIN_PRIPADU or len(zname) < .7 * len(dvojic) or not zname:
        return je, None
    return je, sum(zname) * len(dvojic) / len(zname)


def linie(R, r, e, f):
    """(„po otci“ | „po matce“ | „smíšená“, [lidé celé linie], u kolika údaj známe | None) pro řadu r od nejstaršího."""
    druhy = {k % 2 for k in r[:-1]}
    if len(druhy) > 1:
        return "smíšená (střídavě po otci a po matce)", list(r), None
    m, cela = druhy.pop(), list(r)
    while R.j(2 * cela[0] + m) in R.u:
        cela.insert(0, R.j(2 * cela[0] + m))
    while cela[-1] > 1 and cela[-1] % 2 == m and cela[-1] // 2 in R.u:
        cela.append(cela[-1] // 2)
    return "po matce" if m else "po otci", cela, sum(1 for k in cela if k in e or k in f) if e else None


def vetev(k):
    while k > 7:
        k //= 2
    return k if k > 3 else None


OSUD = re.compile(r"†|×|zemřel|umřel|žil[ao]? (?:jen|\w+ (?:dn|týd|měs|hod))|pohřb|oženil|provdal|vdal|manžel|svatb|sňat|výměnk|děti ", re.I)
VEREJNE = 1915                       # mladší rodiny: matriky nebývají veřejné a mohou žít


def neuplne(R):
    """[(body, k, {deti, vzorec, hledat})] pro rodiče osoby k; vyšší body = hledání se spíš vyplatí."""
    vzor = {}
    for nazev, f, _, prenos in vzorce(R):
        if nazev.startswith(("Dítě", "Mrtvě", "Nejméně dvě", "Dvojčata", "Příčina", "Drama: nás", "Drama: seb")):
            for r in rady(R, f, prenos):
                for k in r:
                    vzor.setdefault(k, set()).add(nazev)
    out = []
    for k in R.lide:
        rod = R.rodice(k)
        if not rod:
            continue
        u = R.u
        deti = [(R.P[k]["n"], u[k]["narozeni"])] + R.deti[k]
        rok = lambda d: d.od.year if d and d.od != MIN and d.do != MAX and d.do.year - d.od.year <= 1 else None
        roky = {rok(d) for _, d in deti} - {None}
        for r in rod:                # „děti: Marie 1797, Anna 1804“ u rodiče s jedinou svatbou
            if svateb(R.P[r]) < 2:
                for f in R.P[r].get("f", []):
                    if isinstance(f, str) and re.match(r"\s*(známé )?děti\b", f, re.I):
                        roky |= {int(x) for x in re.findall(r"(?<![†–\d-])\b(1[5-9]\d\d)\b", f)}
        if not roky or max(roky) > VEREJNE:
            continue
        matka = next((r for r in rod if r % 2), None)
        # vnoučata a jmenovci z faktu „děti“ pryč: jen roky, kdy matka mohla rodit
        nm, stred = rok(u[matka]["narozeni"]) if matka else None, rok(u[k]["narozeni"])
        roky = sorted(x for x in roky if (not nm or nm + 14 <= x <= nm + 50) and (not stred or abs(x - stred) <= 28))
        body, co = 0, []
        konec = [x + 1 for r in rod for x in [rok(u[r]["umrti"])] if x] + ([nm + 48] if nm else [])   # po smrti rodiče už děti nejsou
        if not roky:
            continue
        s = R.snatek(k)
        if s and 0 <= roky[0] - s.year <= 30 and roky[0] - s.year >= 3:
            co.append(f"první známé dítě dlouho po svatbě ({s.year} → {roky[0]}): křty a úmrtí {s.year}–{roky[0]}")
            body += 2
        for a, b in zip(roky, roky[1:]):
            if 4 <= b - a <= 15:
                co.append(f"mezera {a}–{b}: křty i kniha zemřelých")
                body += 1 + (b - a >= 5)
        if len(roky) == 1:
            co.append(f"známé je jediné dítě ({roky[0]}): křty sourozenců asi {s.year if s and s.year <= roky[0] else roky[0] - 10}–{max(roky[0], min([roky[0] + 12] + konec))}")
            body += 1
        um = u[matka]["umrti"] if matka else None
        if um and den(um):
            for n, d in deti:
                if den(d) and 0 <= (den(um) - den(d)).days <= 60:
                    co.insert(0, f"matka zemřela {(den(um) - den(d)).days} dní po narození ({n}): přečti příčinu a osud dítěte")
                    body += 3
        elif matka and not um:
            co.append("úmrtí matky neznáme")
            body += len(roky) > 1
        bez = [n for n, t in R.bok[k] if SOUROZENEC.search(t[:60]) and not NEVLASTNI.search(t[:90] + n) and not OSUD.search(t)]
        if bez:
            co.append(f"neznámý osud: {', '.join(bez[:5])}" + (f" a dalších {len(bez) - 5}" if len(bez) > 5 else "") + " – kniha zemřelých, hlavně prvních pět let")
            body += min(3, len(bez))
        # známé jsou i roky sourozenců bez přesného data a vlastní děti osoby k (poznámka prarodičů mluví i o vnoučatech)
        znam = {x for z in (k, k // 2) for t in [str(R.P.get(z, {}).get("y", ""))] + [n + " " + t for n, t in R.bok.get(z, [])] for x in re.findall(r"\b1[5-9]\d\d\b", t)} | {str(x) for x in roky}
        for r in [k] + rod:
            m = re.search(r"\b(?:děti|sourozenci)\b([^|]{0,400})", str(R.P[r].get("note") or ""), re.I)
            if m and len({x for x in re.findall(r"\b1[5-9]\d\d\b", m[1]) if abs(int(x) - (stred or int(x))) <= 28} - znam) >= 2:
                co.append(f"poznámka u osoby {r} vyjmenovává další děti, výpočet je nevidí: ověř je a přidej do SIDE")
        vz = set().union(*(vzor.get(x, set()) for x in [k] + rod))
        nejiste = any(R.P[x].get("st") in NEJISTE_STAVY for x in [k] + rod)
        if co:
            out.append((body + 4 * bool(vz) + (roky[-1] >= 1784) - 3 * nejiste, k, dict(deti=roky, vzorec=sorted(vz), hledat=co, rodice=rod)))
    return sorted(out, key=lambda x: (-x[0], x[1]))


def vypis_rodiny(R, argv):
    vse = neuplne(R)
    cislo = next((int(a) for a in argv if a.isdigit()), None)
    ukaz = [x for x in vse if cislo in [x[1]] + x[2]["rodice"]] if cislo else vse if "--vse" in argv else vse[:12]
    for _, k, x in ukaz:
        obec = next((o for z in [k] + x["rodice"] for f in R.P[z].get("f", []) if isinstance(f, str) and f.strip()[:1] in "*×" for o in [misto(f)] if o), "")
        print(f"\n## {' a '.join(R.jmeno(r) for r in x['rodice'])}" + (f", {obec}" if obec else ""))
        print(f"   dítě v přímé linii: {R.P[k]['n']} ({k}); známá narození: {', '.join(map(str, x['deti']))}")
        if x["vzorec"]:
            print(f"   rýsuje se tu vzorec: {'; '.join(x['vzorec'])}")
        for c in x["hledat"]:
            print(f"   - {c}")
    if not ukaz:
        print("Nic k hledání." if not cislo else f"U rodiny s číslem {cislo} nic nechybí, nebo je mladší než {VEREJNE}.")
    print(f"\nNeúplných rodin {len(vse)}, vypsáno {len(ukaz)}, nahoře ty, kde se hledání nejspíš vyplatí. Mezera je jen náznak, ne důkaz.")


def vypis(R, hledej=""):
    """Tři oddíly: rodové vzorce (jedna linie, aspoň tři generace), případy v jedné rodině a u rodiče i dítěte, osudy napříč rodinami."""
    rodove, blizke, osudy = [], [], []
    for nazev, f, e, prenos in vzorce(R):
        if hledej.lower() not in nazev.lower():
            continue
        r, (je, nahoda) = rady(R, f, prenos), sila(R, f, e, prenos)
        dlouhe = [x for x in r if len(x) >= (5 if any(b in nazev for b in BEZNE) else 3)]
        if any(b in nazev for b in BEZNE) and nahoda is not None and je <= 1.2 * nahoda:
            dlouhe = []          # „narodili se tam, kde rodič“: běžné, žádný vzorec
        srovnani = "" if not e else (f"dvojic rodič–dítě {je}, podle doby by jich náhodou vyšlo {nahoda:.1f}" + (", tedy ne víc než běžně" if je <= 1.2 * nahoda else "")
                                     if nahoda is not None else f"dvojic rodič–dítě {je}, jestli je to víc než náhoda, nelze posoudit (málo údajů)")
        for x in dlouhe:
            druh, cela, zname = linie(R, x, e, f)
            v_linii = sum(1 for k in cela if k in f)
            rodove.append((nazev[:7] == "Řemeslo", -len(x), nazev, [f"linie {druh}: {len(x)} {'generace' if len(x) < 5 else 'generací'} po sobě"
                          + (f"; v celé linii {len(cela)} lidí, údaj známe u {zname}, platí u {v_linii}" if zname is not None else f"; v celé linii {len(cela)} lidí, platí u {v_linii}" if druh[:2] == "po" else "")]
                          + [f"  {R.jmeno(k)}: {f[k]}" for k in x] + ([srovnani] if srovnani else [])
                          + (["pozor, řada stojí na nejisté vazbě"] if any(R.P[k].get("st") in NEJISTE_STAVY for k in x) else [])))
        v_rade = {k for x in dlouhe for k in x}
        if nazev.startswith(RODINNE):
            blizke += [(nazev, f"jedna rodina: rodiče osoby {R.jmeno(k)}: {t}") for k, t in f.items() if k not in v_rade]
            continue
        if not nazev.startswith("Řemeslo") and not any(b in nazev for b in BEZNE):
            blizke += [(nazev, "rodič i dítě: " + " → ".join(f"{R.jmeno(k)}: {f[k]}" for k in x)) for x in r if len(x) == 2]
        sami = [k for k in f if k not in v_rade]
        if len(sami) >= 3:
            vetve = {}
            for k in sami:
                vetve[vetev(k)] = vetve.get(vetev(k), 0) + 1
            podil = f"{len(f)}×" + (f" z {len(e)} posouditelných ({100 * len(set(f) & e) // max(1, len(e))} %)" if e else "")
            osudy.append((nazev[:7] == "Řemeslo" or any(b in nazev for b in BEZNE), -len(f), f"{nazev}: {podil}",
                          "; ".join(f"{R.jmeno(k)}: {f[k][:70]}" for k in sorted(sami)[:4]) + ("; …" if len(sami) > 4 else "")
                          + "\n   podle prarodičů: " + ", ".join(f"{R.P[k]['n'] if k in R.P else '?'} {n}" for k, n in sorted(((k, n) for k, n in vetve.items() if k), key=lambda x: -x[1]))))
    if not (rodove or blizke or osudy):
        print("Žádný vzorec. Buď je dat zatím málo, nebo doplň data narození, sňatků a úmrtí a sourozence (SIDE).")
        return
    print("# RODOVÉ VZORCE – jedna linie, aspoň tři generace po sobě (téma „%s“)" % VZORCE)
    for _, _, nazev, radky in sorted(rodove, key=lambda x: x[:3]):
        print(f"\n## {nazev}\n" + "\n".join("   " + r for r in radky))
    if not rodove:
        print("\nZatím žádný. Doplň úplné rodiny: zajimavosti.py rodiny")
    print("\n\n# V JEDNÉ RODINĚ A U RODIČE I DÍTĚTE – víc případů u jednoho páru je také vzorec; dvě generace ještě ne")
    for nazev, t in blizke[:40]:
        print(f"   {nazev}: {t}")
    print("\n\n# OSUDY, KTERÉ SE OPAKOVALY – různé rodiny, o rodu nic neříkají (téma „%s“)" % OSUDY)
    for *_, nazev, t in sorted(osudy, key=lambda x: x[:3]):
        print(f"\n## {nazev}\n   {t}")
    if not R.mrtve and not hledej:
        print("\nMrtvě narozené děti v datech nejsou. To neznamená, že nebyly: projdi knihy zemřelých v letech, kdy páru chybí dítě,"
              " a doplň je do SIDE („Bratr …, mrtvě narozen …“).")
    print("\nKaždý případ ověř v zápisu. Řada po sobě nedokazuje dědičnost ani příčinu: napiš, co se opakovalo, ne proč. Větve s víc zápisy mají i víc nálezů.")


def ciste_linie(R, zena):
    """Nejdelší řady jen z otce na syna (zena=0) nebo jen z matky na dceru (1), od nejmladšího; aspoň tři lidé."""
    out = []
    for k in R.lide:
        if k == 1 or k % 2 != zena or (k > 3 and (k // 2) % 2 == zena and k // 2 in R.u):
            continue
        r = [k]
        while R.j(2 * r[-1] + zena) in R.u and R.j(2 * r[-1] + zena) not in r:
            r.append(R.j(2 * r[-1] + zena))
        if len(r) >= 3:
            out.append(r)
    return sorted(out, key=len, reverse=True)


def prijmeni(p):
    """Příjmení bez diakritiky a rozdílů psaní (Zejdl = Seidl), nebo „“, když chybí."""
    n = re.sub(r"\(.*?\)|,.*|\s(?:zvan[ýá]|řečen[ýá]|jinak|také|z|ze)\s.*|\s(?:starší|mladší|st\.|ml\.)", " ", p["n"]).split()
    if len(n) < 2 or not n[-1][:1].isupper():
        return ""
    t = "".join(c for c in unicodedata.normalize("NFD", n[-1].lower()) if not unicodedata.combining(c))
    for a, b in (("ei", "ej"), ("y", "i"), ("ss", "s"), ("tz", "c"), ("w", "v"), ("th", "t"), ("ck", "k"), ("z", "s")):
        t = t.replace(a, b)
    return t


def zmeny_prijmeni(R):
    """[(syn, otec)], kde syn nese jiné příjmení: jméno po usedlosti, po matce, nebo chyba ve vazbě."""
    x = [(k, R.j(2 * k)) for k in R.lide if k > 1 and k % 2 == 0 and R.j(2 * k) in R.u]
    return [(k, o) for k, o in x if prijmeni(R.P[k]) and prijmeni(R.P[o]) and prijmeni(R.P[k])[:3] != prijmeni(R.P[o])[:3]]


def podobnost(dvojice):
    """Korelace dvojic čísel (1 = jdou spolu, 0 = nesouvisí)."""
    n = len(dvojice)
    a, b = (sum(x[i] for x in dvojice) / n for i in (0, 1))
    return sum((x - a) * (y - b) for x, y in dvojice) / (sum((x - a) ** 2 for x, _ in dvojice) * sum((y - b) ** 2 for _, y in dvojice)) ** .5


def vypis_linie(R):
    obec = {}
    for k in R.lide:
        obec[k] = next((misto(f) for f in R.P[k].get("f", []) if isinstance(f, str) and f.strip().startswith("*") and misto(f)), None)
    stejna = lambda a, b: obec[a][:5].lower() == obec[b][:5].lower()

    def stred(m):
        return sum(m) / 2 if m and m[1] - m[0] < 2.1 else None

    def u_svatby(k):
        x = [d[1] for f in R.P[k].get("f", []) if isinstance(f, str) and re.match(r"\s*(1\.\s*)?×", f) for d in [fakt(f)] if d and d[1]]
        v = stred(mezera(R.u[k]["narozeni"], x[0])) if x else None
        return v if v and 13 < v < 80 else None

    print("Po mužích se v rodině předávalo příjmení a často i usedlost, po ženách ne: ty se přivdávaly jinam. Tělesně jde jen po mužích chromozom Y\n"
          "a jen po ženách mitochondriální DNA; matriky ale ukazují zapsané rodiče, ne pokrevní původ. Nic z toho nevysvětluje povahu ani osud.\n")
    for zena, nazev in ((0, "Z OTCE NA SYNA"), (1, "Z MATKY NA DCERU")):
        print(f"# {nazev}")
        for r in ciste_linie(R, zena)[:6]:
            nejiste = sum(1 for k in r if R.P[k].get("st") in NEJISTE_STAVY)
            print(f"\n## {len(r)} {'generace' if len(r) < 5 else 'generací'}: {R.jmeno(r[-1])} … {R.jmeno(r[0])}" + (f"; nejistých vazeb {nejiste}" if nejiste else ""))
            if zena:
                p = {prijmeni(R.P[k]) for k in r} - {""}
                print(f"   příjmení: {len(p)} různých u {sum(1 for k in r if prijmeni(R.P[k]))} žen")
            print("   narozeni: " + " → ".join(obec[k] or "?" for k in r[::-1]))
            v = [(k, u_svatby(k)) for k in r[::-1]]
            if sum(1 for _, x in v if x) >= 3:
                print("   věk u první svatby: " + ", ".join(f"{R.P[k]['n'].split()[0]} {int(x)}" for k, x in v if x))
        print()
    print("# KDE SE PŘÍJMENÍ PO MUŽÍCH ZMĚNILO (po usedlosti, po matce, jinak psané, nebo chyba ve vazbě: ověř, i kdo ho změnil, mohl to být už otec)")
    for k, o in zmeny_prijmeni(R):
        print(f"   {R.jmeno(o)} → {R.jmeno(k)}")
    print("\n# ZŮSTALI, NEBO ODEŠLI (narozeni ve stejné obci jako rodič téhož pohlaví)")
    for zena, kdo in ((0, "synové po otci"), (1, "dcery po matce")):
        x = [stejna(k, r) for k in R.lide if k > 1 and k % 2 == zena for r in [R.j(2 * k + zena)] if r in R.u and obec[k] and obec[r]]
        if len(x) >= NEJMIN_DOBA:
            print(f"   {kdo}: {sum(x)} z {len(x)} ({100 * sum(x) // len(x)} %)")
    for zena, kdo in ((0, "muži"), (1, "ženy")):
        x = sorted(v for k in R.lide if k % 2 == zena for v in [u_svatby(k)] if v)
        if len(x) >= NEJMIN_DOBA:
            print(f"   {kdo}: věk u první svatby nejčastěji kolem {int(x[len(x) // 2])} let (z {len(x)} lidí)")
    spojeni = sorted({v for k, v in R.SAME.items() if v in R.u and k // 2 not in R.SAME})
    print("\n# KDE SE VĚTVE SPOJILY (předek dvěma cestami: potomci si byli příbuzní)")
    for v in spojeni:
        if v % 2 and v - 1 in spojeni:
            continue   # manželka předka z předchozího řádku
        print(f"   {R.jmeno(v)}, podruhé jako číslo {', '.join(str(k) for k, x in R.SAME.items() if x == v)}")
    if not spojeni:
        print("   zatím nikde")
    print("\nDědí se délka života? Dvojice stejného pohlaví (1 = úplně, 0 = vůbec):")
    for zena, kdo in ((0, "otec a syn"), (1, "matka a dcera")):
        vek = lambda k: (lambda v: v if v and v >= 20 else None)(stred(mezera(R.u[k]["narozeni"], R.u[k]["umrti"])))
        x = [(vek(r), vek(k)) for k in R.lide if k > 1 and k % 2 == zena for r in [R.j(2 * k + zena)] if r in R.u]
        x = [a for a in x if None not in a]
        if len(x) >= 20 and len({a for a, _ in x}) > 1 and len({b for _, b in x}) > 1:
            print(f"   {kdo}: {podobnost(x):.2f} (z {len(x)} dvojic)")
        else:
            print(f"   {kdo}: nelze posoudit, jen {len(x)} dvojic")


def oddily(text):
    """[(nadpis, téma, text, řádky řady)] ze zajimavosti.md. Bez řádku „Téma:“ není zajímavost ve výběru na webu."""
    text = re.sub(r"<!--.*?-->", "", text.replace("\r\n", "\n"), flags=re.S)
    out = []
    for o in re.split(r"(?m)^## ", text)[1:]:
        nadpis, _, telo = o.partition("\n")
        t = re.search(r"(?m)^Téma:\s*(.+?)\s*$", telo)
        rada = re.search(r"(?m)^Řada:\s*(.+?)\s*$", telo)
        out.append((nadpis.strip(), t[1] if t else "", re.sub(r"(?m)^(?:Téma|Řada|Zápisy|Zdroj):.*$", "", telo).strip(), rada[1] if rada else ""))
    return out


def cisty(t):
    return re.sub(r"\]\([^)]*\)|[\[*]", "", t)


def kmeny(t):
    return {w[:5] for w in re.findall(r"[^\W\d_]{5,}", cisty(t).lower())}


def kontrola(zaj, pribehy, vypraveni, slugy, deti=None):
    """Připomínky. pribehy = {soubor: text}, vypraveni = {slug: text}, slugy = známé osoby, deti = {slug: [slugy dětí]} (site.json)."""
    out, vyber = [], [z for z in zaj if z[1]]
    osoby = lambda t: re.findall(r"/osoba/([^/)\s]+)", t)
    if not vyber and len(zaj) > NEJVIC_VYBER:
        out.append(f"{len(zaj)} zajímavostí a žádná nemá řádek „Téma:“, na webu jsou všechny. Udělej výběr nejvýš {NEJVIC_VYBER} (reference/pribehy.md).")
    if len(vyber) > NEJVIC_VYBER:
        out.append(f"ve výběru je {len(vyber)} zajímavostí, nejvýš {NEJVIC_VYBER}. Slabším smaž řádek „Téma:“, zůstanou na stránce Všechny zajímavosti a u osoby.")
    if vyber and len(zaj) > NEJVIC_VYBER and not any(z[1] == VZORCE for z in vyber):
        out.append(f"výběr nemá žádný rodinný vzorec: python3 -I tools/zajimavosti.py vzorce")
    videne = set()
    for nadpis, tema, text, rada in zaj:
        if nadpis in videne:
            out.append(f"„{nadpis}“ je v souboru dvakrát")
        videne.add(nadpis)
        o, k = osoby(text), kmeny(text)
        for s in [x.split("|")[0].strip() for x in rada.split(";") if x.strip()]:
            if slugy and s not in slugy:
                out.append(f"„{nadpis}“: v řadě je neznámá osoba {s}")
        if not vyber:
            continue
        if tema:
            slov, nej = len(cisty(text).split()), NEJVIC_SLOV_VZOREC if tema in (VZORCE, OSUDY) else NEJVIC_SLOV
            lide_rady = [x.split("|")[0].strip() for x in rada.split(";") if x.strip()]
            if tema == VZORCE and deti is not None and len(lide_rady) != 1 and (
                    len(lide_rady) < 3 or any(b not in deti.get(a, []) for a, b in zip(lide_rady, lide_rady[1:]))):
                out.append(f"„{nadpis}“ není rodový vzorec: v „Řadě“ mají být aspoň tři generace po sobě, nebo jeden rodič, u kterého se to stalo víckrát. "
                           f"Různé rodiny patří do tématu „{OSUDY}“, dvě generace k osobám.")
            if slov > nej:
                out.append(f"„{nadpis}“ má {slov} slov, zkrať na {nej}")
            if "/pribehy/" not in text:
                # po oddílech: v celém dlouhém příběhu by se našla běžná slova skoro vždy
                pro = [f for f, t in pribehy.items() if any(len(k & kmeny(cast)) >= (.3 if len(set(o) & set(osoby(cast))) >= 2 else .6) * len(k)
                                                            for cast in re.split(r"(?m)^#+ ", t)) and (k or len(set(o) & set(osoby(t))) >= 2)]
                if pro:
                    out.append(f"„{nadpis}“ se nejspíš kryje s příběhem {pro[0]}: odkaž na něj, nebo zajímavost z výběru vyřaď")
        elif not o:
            out.append(f"„{nadpis}“ nemá téma ani osobu, je jen na stránce Všechny zajímavosti. Patří-li k někomu, připoj ji k osobě nebo příběhu.")
        elif k and len(k & kmeny(vypraveni.get(o[0], ""))) >= .5 * len(k):
            out.append(f"„{nadpis}“ opakuje vyprávění osoby {o[0]}: co chybí, doplň do vyprávění a zajímavost smaž")
    return out


def main(argv):
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8", errors="replace")
    if not argv or argv[0] not in ("vzorce", "svatby", "benjaminci", "vyjimky", "rodiny", "linie", "kontrola"):
        print(__doc__.strip())
        return 0 if not argv or argv[0] in ("-h", "--help") else 2
    if argv[0] == "vzorce":
        P, SAME, SIDE, _ = nacti()
        vypis(Rodina(P, SAME, SIDE, zapisy()), " ".join(argv[1:]))
        return 0
    if argv[0] == "svatby":
        P, SAME, SIDE, _ = nacti()
        vypis_svatby(Rodina(P, SAME, SIDE, zapisy()))
        return 0
    if argv[0] == "benjaminci":
        P, SAME, SIDE, _ = nacti()
        vypis_benjaminci(Rodina(P, SAME, SIDE, zapisy()))
        return 0
    if argv[0] == "linie":
        P, SAME, SIDE, _ = nacti()
        vypis_linie(Rodina(P, SAME, SIDE, zapisy()))
        return 0
    if argv[0] == "rodiny":
        P, SAME, SIDE, _ = nacti()
        vypis_rodiny(Rodina(P, SAME, SIDE, zapisy()), argv[1:])
        return 0
    if argv[0] == "vyjimky":
        P, SAME, SIDE, _ = nacti()
        for nazev, x in vyjimky(Rodina(P, SAME, SIDE, zapisy())):
            print(f"\n## {nazev}: {len(x)}\n" + "\n".join("   " + r for r in x[:25]) + (f"\n   … a dalších {len(x) - 25}" if len(x) > 25 else ""))
        print("\nÚryvky vybírá nástroj podle slov, čti celý fakt a zápis. Silné drama patří do příběhu, na stránku Zajímavosti jen návnada.")
        return 0
    cti = lambda *c: open(os.path.join(*c), encoding="utf-8-sig").read() if os.path.exists(os.path.join(*c)) else ""
    lide = json.loads(cti(ROOT, "web", "src", "data", "site.json") or "{}").get("people", {})
    pribehy = {f: cti(DATA, f) for f in sorted(os.listdir(DATA)) if re.fullmatch(r"pribeh.*\.md", f)}
    zaj = oddily(cti(DATA, "zajimavosti.md"))
    chyby = kontrola(zaj, pribehy, {s: p.get("story") or "" for s, p in lide.items()}, set(lide), {s: p.get("children") or [] for s, p in lide.items()} if lide else None)
    for c in chyby:
        print("POZOR:", c)
    print(f"Zajímavostí {len(zaj)}, ve výběru {sum(1 for z in zaj if z[1])}, připomínek {len(chyby)}.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
