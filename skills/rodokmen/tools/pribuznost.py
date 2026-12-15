#!/usr/bin/env python3
"""Příbuzenství manželů v rodokmenu: u každého páru předků najde nejbližšího společného předka (i přes SAME).

K čemu: dispens v oddacím zápisu uvádí stupeň příbuzenství snoubenců; tady je vidět, jaký stupeň dává strom.
Domněnku „tihle dva jsou tatáž osoba“ jde vyzkoušet předem, bez zápisu do dat (--pridej).
Převzato z forku borisbosiak/rodokmen-skill (MIT), upraveno. Data jen čte, pracuje s jedním stromem.

Použití (z kořene projektu):  python3 -I tools/pribuznost.py [--max 4] [--pridej 350=140] [--odeber 350] [--osoby soubor]
  --max      nejvyšší vypisovaný stupeň (výchozí 4 = do tohoto stupně se od roku 1215 obvykle žádalo o dispens)
  --pridej   na zkoušku: osoba 350 je tatáž jako 140 (jako SAME; lze opakovat)
  --odeber   na zkoušku: zruš alias SAME u osoby 350 (lze opakovat)

Stupeň = počet generací ke společnému předkovi po delší straně (církevní počítání): sourozenci 1, bratranci 2.
Při nestejných stranách se vypíšou obě („3. a 2. stupeň“).
"""
import argparse, os, runpy, sys

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

ROOT = os.environ.get("RODOKMEN_PROJEKT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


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


def alias(text):
    a, _, b = text.partition("=")
    if not (a.strip().isdigit() and b.strip().isdigit()):
        raise argparse.ArgumentTypeError("čekám tvar 350=140")
    return int(a), int(b)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--osoby", default=os.path.join(ROOT, "data", "osoby.py"))
    ap.add_argument("--max", type=int, default=4)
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
        nalez = pary(P, SAME, a.max)
    except ValueError as e:
        sys.exit(str(e))

    def jmeno(n):
        return f"{P.get(n, {}).get('n') or '?'} ({n})"
    for k, f, m, delsi, kratsi, kdo in nalez:
        stupen = f"{delsi}. stupeň" if delsi == kratsi else f"{delsi}. a {kratsi}. stupeň"
        print(f"{jmeno(f)} × {jmeno(m)}: {stupen}, společní předci: {', '.join(map(jmeno, kdo))}")
    print(f"Příbuzných párů do {a.max}. stupně: {len(nalez)}" + (" (na zkoušku, data beze změny)" if a.pridej or a.odeber else ""))


if __name__ == "__main__":
    main()
