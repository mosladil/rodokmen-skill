#!/usr/bin/env python3
"""Byli rodiče některého předka pokrevně příbuzní? Hledá v jednom rodokmenu, data jen čte, na síť nejde.

Vypíše: 1. příbuzné páry, u kterých společného předka známe (i přes SAME), 2. páry, kde o příbuznosti mluví oddací zápis
a společného předka neznáme, 3. u kolika párů to nejde vyloučit. Chybějící dispens neznamená, že příbuzní nebyli.
Výpočet stupně převzat z forku borisbosiak/rodokmen-skill (MIT), upraveno.

Použití (z kořene projektu):  python3 -I tools/pribuznost.py [--max 4] [--prijmeni] [--pridej 350=140] [--odeber 350]
  --max       jen páry do tohoto stupně (výchozí všechny)
  --prijmeni  navíc páry se stejným příjmením předků v téže obci: jen stopa, kde by se společný předek dal hledat
  --pridej    na zkoušku: osoba 350 je tatáž jako 140 (jako SAME; lze opakovat)
  --odeber    na zkoušku: zruš alias SAME u osoby 350 (lze opakovat)
  --osoby     jiný soubor osoby.py (ostatní data se berou ze stejné složky)

Stupeň = počet generací ke společnému předkovi po delší straně (církevní počítání): sourozenci 1, bratranci 2.
Při nestejných stranách se vypíšou obě („3. a 2. stupeň“).
"""
import argparse, json, os, re, runpy, sys

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("RODOKMEN_PROJEKT") or os.path.dirname(TOOLS)


def pary(P, SAME, nejvys=4):
    """[(dítě, otec, matka, delší strana, kratší strana, [společní předci])]; ValueError, když je SAME v kruhu."""
    def hlavni(n):
        videno = set()
        while n in SAME:
            if n in videno:
                raise ValueError(f"SAME je v kruhu u osoby {n}")
            videno.add(n)
            n = SAME[n]
        return n

    hotovo, rozdelano = {}, set()

    def predci(n):
        n = hlavni(n)
        if n in hotovo:
            return hotovo[n]
        if n in rozdelano:
            raise ValueError(f"osoba {n} by byla svým vlastním předkem – takové ztotožnění není možné")
        rozdelano.add(n)
        res = {n: 0}
        for r in (2 * n, 2 * n + 1):
            if r in P or r in SAME:
                for x, g in predci(r).items():
                    res[x] = min(g + 1, res.get(x, g + 1))
        rozdelano.discard(n)
        hotovo[n] = res
        return res

    out = []
    for k in sorted(P):
        f, m = 2 * k, 2 * k + 1
        if k in SAME or not all(x in P or x in SAME for x in (f, m)):
            continue
        A, B = predci(f), predci(m)
        spolecni = {}
        for x in set(A) & set(B):
            spolecni.setdefault((max(A[x], B[x]), min(A[x], B[x])), []).append(x)
        if spolecni and min(spolecni)[0] <= nejvys:
            delsi, kratsi = min(spolecni)
            out.append((k, hlavni(f), hlavni(m), delsi, kratsi, sorted(spolecni[delsi, kratsi])))
    return out


def slovy(d, kr, kdo, f, m):
    """Jak by se to řeklo: delší a kratší strana, společní předci."""
    if (d, kr) == (1, 0):
        return "otec a dcera" if f in kdo else "syn a matka"
    if (d, kr) == (1, 1):
        return "sourozenci" if len(kdo) > 1 else "nevlastní sourozenci, známe jen jednoho společného rodiče"
    return {(2, 1): "strýc a neteř, nebo teta a synovec", (2, 2): "bratranec a sestřenice", (3, 2): "jeden je dítětem bratrance nebo sestřenice druhého",
            (3, 3): "bratranec a sestřenice z druhého kolene"}.get((d, kr), "")


# ---------- co říká oddací zápis
# dispens, který nebyl potřeba, a zkouška snoubenců na překážky o příbuznosti nic neříkají
NIC = re.compile(r"(?:sine|absque|ohne|bez) dispen[sz]\w*|nul+\w* (?:\w+ ){0,3}consan\w+|exam\w+ (?:\w+ )?circa impediment\w*", re.I)
KREV = re.compile(r"consan[gq][uv]i\w*|blutsverwan\w*|pokrevn\w+ příbuz\w*", re.I)
SVAGR = re.compile(r"affinit|verschwäger|švagrovství", re.I)
STUPEN = re.compile(r"(?:dispen[sz]|přátelstv|příbuzenstv)[^.]{0,60}(?:gradu|stupn)\w*", re.I)


def zminka(t):
    """Úryvek, ve kterém zápis mluví o pokrevním příbuzenství (nebo o dispenzi ve stupni bez udání druhu), jinak None."""
    t = t or ""
    u = NIC.sub(lambda x: " " * len(x[0]), t)          # stejná délka, ať úryvek cituje původní text
    m = KREV.search(u) or (None if SVAGR.search(u) else STUPEN.search(u))
    return m and " ".join(t[max(0, m.start() - 45):m.end() + 25].split())


def svatba(P, Z, T, f, m):
    """(rok, klíč, přepis) společného oddacího zápisu: rok musí být i ve faktu „×“, jinak by to mohla být svatba dítěte."""
    roky = [r for x in (f, m) for u in P[x].get("f", []) if re.match(r"[^\wá-ž]*(?:nejspíš )?(?:\d\.?)?\s*×", u) for r in re.findall(r"1[5-9]\d\d", u)[:1]]
    for k in P[f].get("r", []):
        if k in P[m].get("r", []) and Z.get(k, {}).get("druh") == "O" and any(r in Z[k].get("datum", "") for r in roky):
            return re.search(r"1[5-9]\d\d", Z[k]["datum"])[0], k, (T.get(k) or {}).get("orig") or ""
    return roky[0] if roky else "", None, ""


class Strom:
    def __init__(s, P, SAME):
        s.P, s.SAME = P, SAME

    def h(s, n):
        while n in s.SAME:
            n = s.SAME[n]
        return n

    def cesty(s, n):
        """{předek: nejkratší cesta od n k němu včetně obou konců}"""
        n = s.h(n)
        ven, rada = {n: (n,)}, [n]
        for x in rada:
            for r in (s.h(2 * x), s.h(2 * x + 1)):
                if r in s.P and r not in ven and s.P[r].get("st") != "unk":
                    ven[r] = ven[x] + (r,)
                    rada.append(r)
        return ven

    def uplne(s, n):
        """Do které generace nad n známe všechny předky."""
        g, vrstva = 0, [s.h(n)]
        while True:
            vrstva = [r for x in vrstva for r in (s.h(2 * x), s.h(2 * x + 1)) if r in s.P and s.P[r].get("st") != "unk"]
            if len(vrstva) < 2 ** (g + 1):
                return g
            g += 1


# ---------- stopa: stejné příjmení
def prijmeni(P, S):
    """{osoba: příjmení bez koncovky}; žena vedená jen pod příjmením muže ho nemá, rodné neznáme."""
    sys.path.insert(0, TOOLS)
    from zajimavosti import prijmeni as zaklad

    def kmen(n):
        # zaklad() dělá z „ck“ „k“, tady by tím Poláčková splynula s Polákovou
        t = zaklad({"n": n.replace("?", "").replace("čk", "čqk")}).replace("q", "")
        return re.sub(r"e([klcr])$", r"\1", re.sub(r"[aeiou]$", "", re.sub(r"ova$", "", t)))
    K = {n: kmen(p.get("n") or "") for n, p in P.items()}
    return {n: "" if n % 2 and n > 1 and k == K.get(S.h(n - 1)) != K.get(S.h(2 * n)) else k for n, k in K.items()}


def stopy(P, S, dvojice, mista, nejvys=4):
    """[(stupeň, otec, matka, nejstarší nositel u otce, u matky, obec)]: kdyby ti dva byli sourozenci."""
    K = prijmeni(P, S)
    rx = {j: re.compile(r"(?<!\w)(?:%s)" % m["re"]) for j, m in mista.items() if m.get("re")}
    obce = lambda nn: {j for n in nn for j, r in rx.items() if any(r.search(re.split(r"svědc|kmot|oddal|křtil", u)[0]) for u in P[n].get("f", []))}
    ven = []
    for f, m in dvojice:
        A, B = S.cesty(f), S.cesty(m)
        for k in {K[x] for x in A} & {K[x] for x in B} - {""}:
            a, b = [x for x in A if K[x] == k], [x for x in B if K[x] == k]
            da, db = (max(x, key=lambda n: len(c[n])) for x, c in ((a, A), (b, B)))
            st = max(len(A[da]), len(B[db]))
            spolu = obce(a) & obce(b)
            if st <= nejvys and spolu:
                ven.append((st, f, m, da, db, min(spolu)))
    return sorted(ven)


def alias(text):
    a, _, b = text.partition("=")
    if not (a.strip().isdigit() and b.strip().isdigit()):
        raise argparse.ArgumentTypeError("čekám tvar 350=140")
    return int(a), int(b)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--osoby", default=os.path.join(ROOT, "data", "osoby.py"))
    ap.add_argument("--max", type=int, default=99)
    ap.add_argument("--prijmeni", action="store_true")
    ap.add_argument("--pridej", type=alias, action="append", default=[])
    ap.add_argument("--odeber", type=int, action="append", default=[])
    a = ap.parse_args()
    ns = runpy.run_path(a.osoby)
    P, SAME = ns["P"], dict(ns.get("SAME", {}))
    for k in a.odeber:
        if SAME.pop(k, None) is None:
            sys.exit(f"osoba {k} v SAME není")
    for k, v in a.pridej:
        if v not in P and v not in SAME:
            sys.exit(f"osoba {v} v datech není")
        SAME[k] = v
    try:
        nalez = pary(P, SAME, 99)
    except ValueError as e:
        sys.exit(str(e))

    def data(soubor, jinak):
        c = os.path.join(os.path.dirname(os.path.abspath(a.osoby)), soubor)
        if not os.path.exists(c):
            return jinak
        with open(c, encoding="utf-8-sig") as f:
            return json.load(f)

    def jmeno(n):
        return f"{P.get(n, {}).get('n') or '?'} ({n})"
    Z, T, S = {z["klic"]: z for z in data("zaznamy.json", [])}, data("prepisy.json", {}), Strom(P, SAME)
    vsechny = {}                                     # (otec, matka): dítě, každý pár jednou
    for k in sorted(P):
        f, m = S.h(2 * k), S.h(2 * k + 1)
        if k not in SAME and f in P and m in P:
            vsechny.setdefault((f, m), k)

    znami = {(f, m): (d, kr, kdo) for _, f, m, d, kr, kdo in nalez}
    vypis = sorted((d, kr, f, m, kdo) for (f, m), (d, kr, kdo) in znami.items() if d <= a.max)
    print(f"Příbuzní rodiče, společného předka známe: {len(vypis)}" + (" (na zkoušku, data beze změny)" if a.pridej or a.odeber else ""))
    for d, kr, f, m, kdo in vypis:
        stupen = f"{d}. stupeň" if d == kr else f"{d}. a {kr}. stupeň"
        stupen += f" ({s})" if (s := slovy(d, kr, kdo, f, m)) else ""
        print(f"{jmeno(f)} × {jmeno(m)}: {stupen}, společní předci: {', '.join(map(jmeno, kdo))}")
        if (f, m) not in vsechny:
            continue
        rok, kl, t = svatba(P, Z, T, f, m)
        print(f"   rodiče předka {jmeno(vsechny[f, m])}; svatba {rok or '?'}, " + (f"zápis {kl}: " + (f"„…{z}…“" if (z := zminka(t)) else "o příbuznosti nemluví" if t else "bez přepisu") if kl else "zápis nemáme"))
        A, B = S.cesty(f), S.cesty(m)
        slabe = [n for x in kdo for n in A.get(x, ()) + B.get(x, ()) if P[n].get("st", "doc") != "doc"]
        if slabe:
            print("   jen pravděpodobné, nedoložené články: " + ", ".join(map(jmeno, dict.fromkeys(slabe))))

    hledat = [(f, m, k, *svatba(P, Z, T, f, m)) for (f, m), k in vsechny.items() if (f, m) not in znami]
    hledat = [x for x in hledat if zminka(x[5])]
    print(f"\nPříbuzní podle zápisu, společného předka neznáme: {len(hledat)}")
    for f, m, k, rok, kl, t in hledat:
        print(f"{jmeno(f)} × {jmeno(m)}, rodiče předka {jmeno(k)}; svatba {rok}, zápis {kl}: „…{zminka(t)}…“")

    zbyva = [p for p in vsechny if p not in znami and p not in {x[:2] for x in hledat}]
    jiste = sum(min(S.uplne(f), S.uplne(m)) >= 3 for f, m in zbyva)
    print(f"\nOstatních párů: {len(zbyva)}. Příbuznost do 3. stupně je vyloučená u {jiste}, u {len(zbyva) - jiste} neznáme všechny praprarodiče, takže nevíme.")

    if a.prijmeni:
        st = stopy(P, S, zbyva + [x[:2] for x in hledat], data("mista.json", {}))
        print(f"\nStejné příjmení v téže obci (jen stopa, nejvýš 4. stupeň): {len(st)}")
        for d, f, m, x, y, obec in st:
            print(f"{jmeno(f)} × {jmeno(m)}: {jmeno(x)} a {jmeno(y)}, {obec}; kdyby byli sourozenci, {d}. stupeň")


if __name__ == "__main__":
    main()
