#!/usr/bin/env python3
"""Co rodiny prožily spolu: podklad pro Zajímavosti a Osudy (reference/pribehy.md). Jen čte data projektu, každý případ ověř v zápisu.

  python3 -I tools/spolu.py             všechno
  python3 -I tools/spolu.py znali       kmotr nebo svědek z rodiny budoucího partnera: rodiny se znaly už před svatbou
  python3 -I tools/spolu.py dozili      kdo se dožil pravnoučat a komu při narození žili všichni čtyři prarodiče
  python3 -I tools/spolu.py umrti       dvě a víc úmrtí v jedné rodině do 60 dnů
  python3 -I tools/spolu.py vdovstvi    nejdelší vdovství bez další známé svatby
"""
import json, os, re, sys
from datetime import timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zajimavosti as z  # noqa: E402
from datumy import MAX, MIN, fakt, najdi  # noqa: E402

PO_SOBE = 60          # dní mezi úmrtími v rodině
PREDEM = 60           # nejvýš let před svatbou, dál už jde spíš o jmenovce
VDOVSTVI = 30         # let
KMOTR = re.compile(r"\b(?:kmot[rř]|svěd[ek]|družb|držel)\w*[^.;]*", re.I)


# „* 1. 1. 1770 Lhota; kmotr …“ nebo „kmotři: …“; ne „kmotr Anny, dcery …“ ani „kmotři dcery: …“
KRTU = re.compile(r"^(?:\*|(?:po)?křt[ěe]n).*\bkmot[rř]|^kmot\w+(?: při křtu)?:", re.I)


def nacti_zapisy(data):
    """{klíč: (datum, druh, název, shrnutí)}"""
    try:
        with open(os.path.join(data, "zaznamy.json"), encoding="utf-8-sig") as f:
            return {r["klic"]: (z.datum_zapisu(r.get("datum")), r.get("druh"), str(r.get("nazev") or ""), str(r.get("shrnuti") or "")) for r in json.load(f)}
    except (OSError, ValueError, KeyError, TypeError):
        return {}


def _kmen(slovo):
    """Začátek jména společný pro pády i přechýlení: „Nováková“, „Novákem“ → „novák“; „Josefa“ → „josef“."""
    s = slovo.strip("()?.,").lower()
    k = re.sub(r"(?:ov[áéou]\w*|sk[ýáé]|ck[ýáé]|ová|[aeyiíýáou])$", "", s)
    return k if len(k) >= 3 else s


def _zac(jmeno):
    """Začátek křestního jména, který drží i v pádech: „Eva“, „Evy“ → „ev“, „Josef“ → „jos“."""
    s = (re.findall(r"\w+", jmeno) or ["?"])[0].lower()
    return s[:2] if len(s) <= 3 else s[:3]


def _jmeno(p):
    """(kmen křestního, kmen příjmení) nebo None, když je příjmení neznámé nebo krátké."""
    if not z.prijmeni(p):
        return None
    n = re.sub(r"\(.*?\)|,.*|\s(?:zvan[ýá]|řečen[ýá]|jinak|také|z|ze)\s.*|\s(?:starší|mladší|st\.|ml\.)", " ", p["n"]).split()
    k = _kmen(n[-1])
    return (_kmen(n[0])[:4], k) if len(k) >= 4 else None


def predci(R, k, gen):
    """Osoba a její předci do `gen` generací."""
    out, ted = [k], [k]
    for _ in range(gen):
        ted = [r for x in ted for r in R.rodice(x)]
        out += ted
    return list(dict.fromkeys(out))


def pary(R):
    """{(otec, matka): dítě ve stromu}, každý pár jednou."""
    return {tuple(r): k for k in reversed(R.lide) for r in [R.rodice(k)] if len(r) == 2}


def znali(R, zaz):
    """[(let před svatbou, (a, b), klíč zápisu, úryvek, známý člověk)]: v zápisu rodiny a je za kmotra nebo svědka někdo z rodiny b."""
    out = []
    for (o, m), k in pary(R).items():
        sv = R.snatek(k)
        nar = R.u[k]["narozeni"]
        konec = sv or (nar.od - timedelta(days=300) if nar and nar.od != MIN else None)
        if not konec:
            continue
        for a, b in ((o, m), (m, o)):
            ja, jb = _jmeno(R.P[a]), _jmeno(R.P[b])
            if not jb or ja and ja[1][:4] == jb[1][:4]:
                continue
            rodina_b = {n for x in predci(R, b, 2) for n in [_jmeno(R.P[x])] + [_jmeno(s) for s in R.side.get(x, [])] if n and n[1] == jb[1]}
            klice = {r for x in predci(R, a, 2) for q in [R.P[x], *R.side.get(x, [])] for r in q.get("r") or []}
            zapisy = [(r, *zaz[r]) for r in sorted(klice) if r in zaz]
            # kmotři vlastního křtu bývají jen ve faktech osoby, ne ve shrnutí zápisu
            for x in predci(R, a, 2):
                nar, ma = R.u[x]["narozeni"], [zaz[r] for r in R.P[x].get("r") or [] if r in zaz]
                kmotri = "; ".join(f for f in R.P[x].get("f", []) if isinstance(f, str) and KRTU.search(f))
                if kmotri and nar and not any(e[1] == "N" and e[0] and abs(e[0].do.year - nar.do.year) <= 1 and KMOTR.search(e[3]) for e in ma):
                    zapisy.append((f"křest osoby {x}, kmotři z faktů", nar, "N", "", kmotri))
            for r, d, druh, nazev, text in zapisy:
                if not d or druh not in ("N", "O") or MIN == d.od or not 180 <= (konec - d.do).days <= PREDEM * 365.25 or jb[1] in nazev.lower():
                    continue
                for u in KMOTR.finditer(text):
                    n = re.search(rf"(\w+)\s+{re.escape(jb[1])}\w{{0,4}}\b", u[0], re.I)
                    if n and n[1][0].isupper():
                        znamy = any(n[1].lower().startswith(x[0][:3]) for x in rodina_b)
                        out.append((int((konec - d.do).days / 365.25), (a, b), r, " ".join(u[0].split())[:140], znamy))
                        break
    return sorted(out, key=lambda x: (not x[4], -x[0]))


def dozili(R):
    """({pradědeček nebo prababička: [pravnouče]}, [kdo měl při narození všechny čtyři prarodiče], u kolika to víme)."""
    prav, ctyri, vime = {}, [], 0
    for k in R.lide:
        nar = R.u[k]["narozeni"]
        if not nar or nar.do == MAX or nar.od == MIN:
            continue
        zil = lambda x: bool(R.u[x]["umrti"]) and R.u[x]["umrti"].od > nar.do
        gen = [[k]]
        for _ in range(4):
            gen.append([r for x in gen[-1] for r in R.rodice(x)])
        for g in (3, 4):
            for x in dict.fromkeys(gen[g]):
                if zil(x):
                    prav.setdefault(x, []).append(k)
        if len(gen[2]) == 4 and all(R.u[x]["umrti"] for x in gen[2]):
            vime += 1
            if all(zil(x) for x in gen[2]):
                ctyri.append(k)
    return prav, ctyri, vime


def umrti_rodiny(R, k, zaz):
    """[(den, kdo)]: rodiče osoby k, ona sama a její vlastní sourozenci. Den z faktů, jinak ze zápisů o úmrtí u rodičů a sourozenců."""
    rod = R.rodice(k)
    out = [(z.den(R.u[x]["umrti"]), R.P[x]["n"]) for x in [*rod, k] if R.u[x]["umrti"]]
    klice = [(r, None) for x in rod for r in R.P[x].get("r") or []]
    for s in R.side.get(k, []):
        t, n = re.sub(r"\([^)]*\)", "", z.cislem(str(s.get("t", "")))), s.get("n", "?")
        if not z.SOUROZENEC.search(t[:60]) or z.NEVLASTNI.search(t[:90] + n) or re.search(r", | a ", n.split("(")[0]):
            continue                          # nevlastní, nebo víc dětí v jedné položce
        m = re.search(r"(?:†|\b[Zz]emřel[ao]?|\b[Pp]ohřben[ao]?)\s*(?=\d)", t)
        out.append((z.den(najdi(t[m.end():m.end() + 14])) if m else None, n))
        klice += [(r, _zac(n)) for r in s.get("r") or []]
    out = [x for x in out if x[0]]
    rodne = {n[1] for x in rod for n in [_jmeno(R.P[x])] if n}
    for r, jm in dict(reversed(klice)).items():
        d, druh, nazev, _ = zaz.get(r, (None, "", "", ""))
        slova = [w.lower() for w in re.findall(r"\w+", nazev.split("(")[0]) if w[0].isupper()]
        if druh != "Z" or not z.den(d) or not any(w.startswith(p) for w in slova for p in rodne) or jm and not any(w.startswith(jm) for w in slova):
            continue
        # týž člověk: den úmrtí a den pohřbu se o pár dní liší
        if not any(d.od == x[0] or x[1][0] != "„" and abs((d.od - x[0]).days) <= 5 and any(w.startswith(_zac(x[1])) for w in slova) for x in out):
            out.append((d.od, f"„{nazev}“"))
    return sorted(set(out))


def po_sobe(R, zaz):
    """[(dní, [(den, kdo)], k)]: nejvíc úmrtí jedné rodiny, která od prvního do posledního dělí nejvýš PO_SOBE dní."""
    out = []
    for k in pary(R).values():
        v = umrti_rodiny(R, k, zaz)
        nej = max(([w for w in v[i:] if (w[0] - v[i][0]).days <= PO_SOBE] for i in range(len(v))), key=len, default=[])
        if len(nej) > 1:
            out.append(((nej[-1][0] - nej[0][0]).days, nej, k))
    return sorted(out, key=lambda x: (-len(x[1]), x[0]))


def vdovstvi(R):
    """[(let, kdo zůstal, po kom, věk při ovdovění)] bez další známé svatby."""
    out = []
    for o, m in pary(R):
        for a, b in ((o, m), (m, o)):
            v = z.mezera(R.u[a]["umrti"], R.u[b]["umrti"])
            if not v or v[0] < VDOVSTVI:
                continue
            # i „2× 1. 1. 1807“, „2. manželství × 1. 1. 1807“
            svatby = [re.sub(r"^\s*\d\.?\s*(?:manželství:?\s*)?(?=[×⚭])", "", f) for f in R.P[b].get("f", []) if isinstance(f, str)]
            po = R.u[a]["umrti"].do.year
            if any(int(r) >= po for f in svatby if re.search(r"(?:druh|třet|další|2\.|3\.)\w*\s+(?:svatb|manžel|sňat)|(?:podruhé|potřetí|znovu)\s+(?:se\s+)?(?:ožen|vdal|provd)", f, re.I) for r in re.findall(r"\b\d{4}\b", f)):
                continue                      # „druhá svatba 1. 1. 1807“, slovy
            dalsi = [d for f in svatby for x in [fakt(f)] if x and x[0] == "×" and x[1] for d in [x[1]] if d.do > R.u[a]["umrti"].od]
            if not dalsi:
                vek = z.mezera(R.u[b]["narozeni"], R.u[a]["umrti"])
                out.append((int(v[0]), b, a, int(vek[0]) if vek and vek[1] - vek[0] < 2.1 else None))
    return sorted(out, reverse=True, key=lambda x: x[0])


def main(argv):
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8", errors="replace")
    co = argv[0] if argv else ""
    if co not in ("", "znali", "dozili", "umrti", "vdovstvi"):
        print(__doc__.strip())
        return 0 if co in ("-h", "--help") else 2
    P, SAME, SIDE, _ = z.nacti()
    R, zaz = z.Rodina(P, SAME, SIDE, z.zapisy()), nacti_zapisy(z.DATA)
    d = lambda x: f"{x.day}. {x.month}. {x.year}"
    if co in ("", "znali"):
        x = znali(R, zaz)
        print(f"# RODINY SE ZNALY PŘED SVATBOU: {len({tuple(sorted(i[1])) for i in x})} párů")
        videne = {}
        for let, (a, b), r, text, znamy in x:
            videne.setdefault((a, b) if a % 2 == 0 else (b, a), []).append((let, r, text, znamy, a))
        for (a, b), v in videne.items():
            print(f"   {R.jmeno(a)} × {R.jmeno(b)}")
            for let, r, text, znamy, u in v[:12]:
                print(f"      {f'{let} let' if let else 'méně než rok'} předem v rodině {'ženicha' if u == a else 'nevěsty'}, {r}: {text}{'  [jméno sedí na známého příbuzného]' if znamy else ''}")
        print("Stejné příjmení ještě není stejná rodina, obce nástroj neporovnává: ověř obec, čp. a stav. Samotný svědek z vedlejšího statku je slabý, silné je, když se to opakuje nebo jde o rodiče či sourozence.")
    if co in ("", "dozili"):
        prav, ctyri, vime = dozili(R)
        print(f"\n# DOŽILI SE PRAVNOUČAT: {len(prav)}")
        for x, v in sorted(prav.items(), key=lambda i: -len(i[1])):
            print(f"   {R.jmeno(x)}: " + ", ".join(R.jmeno(k) for k in v))
        print(f"# PŘI NAROZENÍ ŽILI VŠICHNI ČTYŘI PRARODIČE: {len(ctyri)} z {vime}, u kterých to víme")
        for k in ctyri:
            print(f"   {R.jmeno(k)}")
        print("Počítají se jen přímí předci; další vnoučata a pravnoučata mohli mít v jiných větvích.")
    if co in ("", "umrti"):
        x = po_sobe(R, zaz)
        print(f"\n# VÍC ÚMRTÍ V RODINĚ DO {PO_SOBE} DNŮ: {len(x)} rodin")
        for dni, v, k in x:
            print(f"   {' a '.join(R.P[r]['n'] for r in R.rodice(k))} (rodiče předka {k}), {dni} dní: " + ", ".join(f"{kdo} {d(kdy)}" for kdy, kdo in v))
        print("Příčinu a epidemii hledej v zápisech a na sousedních stránkách matriky, z dat samotných neplyne.")
    if co in ("", "vdovstvi"):
        x = vdovstvi(R)
        print(f"\n# VDOVSTVÍ {VDOVSTVI} A VÍC LET: {len(x)}")
        for let, b, a, vek in x[:12]:
            print(f"   {R.jmeno(b)}: nejméně {let} let po smrti partnera ({R.P[a]['n']})" + (f", ovdověl{'a' if b % 2 else ''} ve věku {vek} let" if vek else ""))
        print("Další svatbu jsme jen nenašli. Než to napíšeš, podívej se, jestli je v zápisu o úmrtí vdova nebo vdovec po tomto partnerovi.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
