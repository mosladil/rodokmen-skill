#!/usr/bin/env python3
"""Co už o tom víme: krátká odpověď ze všech dat projektu bez čtení celých souborů. Jen čte, nic nestahuje.

Použití (z kořene projektu):
  v_datech.py osoba 84 | "Jan Novák"   údaje, rodiče, děti, zápisy, příbuzní, řádky deníku a texty o osobě
  v_datech.py zapis <klíč nebo část>   zápis s přepisem a čí je
  v_datech.py misto Holice             předci a zápisy z obce (název z data/mista.json), řádky deníku
  v_datech.py denik 443-445,460        řádky deníku celé
  v_datech.py navrat                   stopy z data/k_navratu.md: čemu nastal čas, co čeká na uživatele, kde chybí údaj
  v_datech.py Holice mlynář [-n 30]    kde se vyskytují všechna slova: bez háčků, ve všech pádech; „přesná fráze“ v uvozovkách

Které snímky knihy jsou přečtené, řekne tools/precteno.py. Shoda jména v deníku a textech je vodítko, ne ztotožnění.
Nápad: rejstrik.py (Jiří Hájek, PR #203 originálu; fork mplisek), tady bez databáze.
"""
import datetime, glob, json, os, re, runpy, sys, unicodedata

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

ROOT = os.environ.get("RODOKMEN_PROJEKT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
STARSI = {"st", "ml", "starsi", "mladsi", "nejst", "nejml"}
NAJVYS = 15   # řádků jednoho druhu ve výpisu


def nacti(jmeno, vychozi):
    p = os.path.join(DATA, jmeno)
    if not os.path.exists(p):
        return vychozi
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def prosty(t):
    """Bez háčků a čárek, malými písmeny."""
    return "".join(c for c in unicodedata.normalize("NFD", t or "") if not unicodedata.combining(c)).lower()


def kmen(slovo):
    """Vzor pro všechny pády: Nováková → novak, Pešek → pese?k (Peška), Holice → holic."""
    w = re.sub(r"(?<=\w\w)ov(a|e|ou)$", "", prosty(slovo))
    if len(w) > 3 and w[-1] in "aeiouy":
        w = w[:-1]
    if len(w) >= 4 and re.search(r"[^aeiouy]e[kclnr]$", w):
        return re.escape(w[:-2]) + "e?" + w[-1]
    return re.escape(w)


def vzor_jmena(jmeno):
    """„Křestní (+ jedno slovo) Příjmení“ v libovolném pádu, nebo None."""
    slova = [s for s in re.findall(r"[^\W\d_]+", re.sub(r"\(.*?\)", "", jmeno or "")) if prosty(s) not in STARSI]
    if len(slova) < 2 or prosty(slova[0]) in ("otec", "matka", "neznamy", "neznama"):
        return None
    return re.compile(rf"\b{kmen(slova[0])}\w{{0,3}}\s+(?:\w+\.?\s+)?{kmen(slova[-1])}\w{{0,4}}\b")


def kratce(t, n=220):
    t = re.sub(r"\s+", " ", t or "").strip()
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + " …"


def okoli(t, m, n=200):
    """Text kolem shody; prosty() délku nemění jen u znaků bez rozkladu, proto poloha podílem a okraj navíc."""
    t = re.sub(r"\s+", " ", t)
    a = max(0, m.start() - n // 3)
    return ("… " if a else "") + kratce(t[a:], n)


class Data:
    def __init__(self):
        d = runpy.run_path(os.path.join(DATA, "osoby.py"))
        self.P, self.SIDE, self.SAME = d.get("P", {}), d.get("SIDE", []), d.get("SAME", {})
        self.ISSUES = d.get("ISSUES", [])
        self.zapisy = {z["klic"]: z for z in nacti("zaznamy.json", [])}
        self.prepisy, self.svazky = nacti("prepisy.json", {}), nacti("svazky.json", {})
        self.denik = self._denik()

    def _denik(self):
        """[(číslo, {sloupec: text})] podle hlavičky tabulky; svislá čára v textu je „\\|“."""
        p, hlava, out = os.path.join(DATA, "research_log.md"), None, []
        if not os.path.exists(p):
            return out
        with open(p, encoding="utf-8") as f:
            for r in f:
                if not r.startswith("|"):
                    continue
                b = [x.strip().replace("\\|", "|") for x in re.split(r"(?<!\\)\|", r.strip())[1:]]
                if b and not b[-1]:
                    b.pop()
                if b and b[0] == "#":
                    hlava = b
                elif hlava and b and re.match(r"\d+[a-z]?$", b[0]):
                    out.append((b[0], dict(zip(hlava, b[:len(hlava) - 1] + [" | ".join(b[len(hlava) - 1:])]))))
        return out

    def jmeno(self, k):
        p = self.P.get(k)
        return f"{k} {p.get('n')} ({p.get('y') or '?'})" if p else f"{k} neznáme"

    def cisla(self, k):
        """Všechna čísla téže osoby (SAME)."""
        k = self.SAME.get(k, k)
        return [k] + [a for a, b in self.SAME.items() if b == k]

    def ci(self, klic):
        return [self.jmeno(k) for k, p in self.P.items() if klic in p.get("r", [])] + \
               [f"{s.get('n')} (příbuzný k {s.get('k')})" for s in self.SIDE if klic in s.get("r", [])]

    def texty(self):
        """(soubor › nadpis, text) z markdownu v data/ po oddílech, bez deníku."""
        for p in sorted(glob.glob(os.path.join(DATA, "*.md"))):
            if os.path.basename(p) == "research_log.md":
                continue
            with open(p, encoding="utf-8") as f:
                casti = re.split(r"(?m)^#{1,4} +(.+)$", f.read())
            for nadpis, telo in [("", casti[0])] + list(zip(casti[1::2], casti[2::2])):
                if telo.strip() or nadpis:
                    yield f"{os.path.basename(p)}{' › ' + kratce(nadpis, 70) if nadpis else ''}", f"{nadpis}\n{telo}"


def radek_deniku(n, r):
    s = lambda *kl: next((r[k] for k in kl if r.get(k)), "")
    return f"ř. {n} ({s('datum')}) {kratce(s('zdroj'), 90)} | {kratce(s('hledáno', 'hledano'), 110)} → {kratce(s('výsledek', 'vysledek').replace('*', ''), 160)}"


def vypis(nadpis, radky, n=NAJVYS):
    if radky:
        print(f"{nadpis} ({len(radky)}{f', ukazuji posledních {n}' if len(radky) > n else ''}):")
        for r in radky[-n:]:
            print(f"  - {r}")


def zapis_kratce(d, klic):
    z = d.zapisy.get(klic)
    return f"{klic} ({z.get('datum')}): {kratce(z.get('nazev'), 110)}" if z else f"{klic} – v zaznamy.json není"


def osoba(d, dotaz):
    if dotaz.isdigit():
        kdo = [int(dotaz)] if int(dotaz) in d.P or int(dotaz) in d.SAME else []
    else:
        slova = [re.compile(r"\b" + kmen(s)) for s in re.findall(r"\w+", dotaz)]
        kdo = [k for k, p in d.P.items() if k not in d.SAME and all(s.search(prosty(p.get("n"))) for s in slova)]
        vypis("Příbuzní mimo předky", [f"{s.get('n')} (k {d.jmeno(s.get('k'))}): {kratce(s.get('t'), 160)}" for s in d.SIDE
                                      if all(x.search(prosty(s.get("n"))) for x in slova)])
    if len(kdo) > 4:
        vypis("Upřesni číslem", [d.jmeno(k) for k in kdo], 60)
        return bool(kdo)
    for k in kdo:
        cisla = d.cisla(k)
        k = cisla[0]
        p = d.P[k]
        print(f"## {d.jmeno(k)}, stav {p.get('st')}" + (f", totéž co {', '.join(map(str, cisla[1:]))}" if cisla[1:] else ""))
        print(f"Rodiče: {d.jmeno(2 * k)}; {d.jmeno(2 * k + 1)}" + "".join(f"\nDítě v linii: {d.jmeno(c // 2)}" for c in cisla if c > 1))
        for f in p.get("f", []):
            print(f"  · {f}")
        if p.get("note"):
            print(f"Poznámka: {kratce(p['note'], 600)}")
        r = [x for c in cisla for x in d.P.get(c, {}).get("r", [])]
        vypis("Zápisy", [zapis_kratce(d, x) for x in dict.fromkeys(r)], 40)
        vypis("Příbuzní", [f"{s.get('n')}: {kratce(s.get('t'), 130)}" for s in d.SIDE if s.get("k") in cisla], 40)
        rx = vzor_jmena(p.get("n"))
        if rx:
            jini = [d.jmeno(x) for x, q in d.P.items() if x not in cisla and x not in d.SAME and rx.search(prosty(q.get("n")))]
            if jini:
                print("Pozor, stejné jméno mají i: " + "; ".join(jini))
        jeho = [x for x in r if len(x) >= 8]
        vypis("Deník", [radek_deniku(n, q) for n, q in d.denik for t in [" ".join(q.values())]
                        if any(x in t for x in jeho) or rx and rx.search(prosty(t))])
        if rx:
            vypis("Otevřené otázky", [kratce(" – ".join(map(str, i)) if isinstance(i, (list, tuple)) else str(i)) for i in d.ISSUES
                                     if rx.search(prosty(str(i)))])
            vypis("Texty", [kde for kde, t in d.texty() if rx.search(prosty(t))])
        print()
    return bool(kdo)


def zapis(d, dotaz):
    kl = [dotaz] if dotaz in d.zapisy else [k for k in d.zapisy if dotaz in k]
    if len(kl) > 3:
        vypis("Upřesni klíč", [zapis_kratce(d, k) for k in kl], 40)
        return True
    for k in kl:
        z, sv = d.zapisy[k], d.svazky.get(d.zapisy[k].get("svazek"), {})
        print(f"## {zapis_kratce(d, k)}\nKniha: {sv.get('svazek') or z.get('svazek')} ({sv.get('archiv', '?')}), snímek {z.get('snimek')}"
              f"\n{z.get('odkaz') or 'bez odkazu'}\n{z.get('shrnuti') or ''}")
        p = d.prepisy.get(k) or {}
        print(f"Přepis: {p.get('orig')}\nPřeklad: {p.get('cs')}" if p else "Bez přepisu")
        print("Patří: " + ("; ".join(d.ci(k)) or "nikomu") + "\n")
    return bool(kl)


def misto(d, dotaz):
    m = {k: v for k, v in nacti("mista.json", {}).items() if prosty(dotaz) in prosty(k) and v.get("re")}
    for nazev, v in m.items():
        rx = re.compile(v["re"])
        print(f"## {nazev}")
        vypis("Předci", [d.jmeno(k) for k, p in d.P.items() if k not in d.SAME and any(rx.search(f) for f in p.get("f", []))], 60)
        vypis("Zápisy", [zapis_kratce(d, k) for k, z in sorted(d.zapisy.items(), key=lambda x: re.findall(r"\d{4}", x[1].get("datum") or "")[-1:])
                         if rx.search(f"{z.get('nazev')} {z.get('shrnuti')}")], 30)
        vypis("Deník", [radek_deniku(n, q) for n, q in d.denik if rx.search(" ".join(q.values()))])
        print()
    return bool(m)


def denik(d, dotaz):
    chci = set()
    for a, b in re.findall(r"(\d+)(?:\s*[-–]\s*(\d+))?", dotaz):
        chci |= set(range(int(a), int(b or a) + 1))
    radky = [(n, r) for n, r in d.denik if int(re.match(r"\d+", n)[0]) in chci]
    for n, r in radky:
        print("\n".join(f"{k}: {v}" for k, v in r.items()) + "\n")
    return bool(radky)


def navrat():
    """Stopy, které nešlo prověřit (reference/data.md → k_navratu.md). Datum = nejpozdější den ve sloupci Znovu."""
    p, hlava, radky = os.path.join(DATA, "k_navratu.md"), None, []
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            for r in f:
                b = [x.strip() for x in re.split(r"(?<!\\)\|", r.strip())[1:-1]]
                if not b or set("".join(b)) <= set("-: "):
                    continue
                if hlava is None:
                    hlava = b
                else:
                    radky.append(dict(zip(hlava, b)))
    if hlava and not {"Znovu", "Kdo"} <= set(hlava):
        print("data/k_navratu.md nemá sloupce Znovu a Kdo – uprav hlavičku podle reference/data.md.")
        return 1
    cas, clovek, ceka, neuplne = [], [], 0, []
    for r in radky:
        popis = " | ".join(kratce(x, 110) for x in list(r.values())[:4])
        dny = []
        for den, mes, rok in re.findall(r"(\d{1,2})\.\s*(\d{1,2})\.\s*(\d{4})", r["Znovu"]):
            try:
                dny.append(datetime.date(int(rok), int(mes), int(den)))
            except ValueError:
                pass
        if "?" in "".join(v for k, v in r.items() if k != "Deník"):
            neuplne.append(popis)
        if "uživatel" in r["Kdo"].lower():
            clovek.append(f"{popis} → {r['Znovu']}")
        elif dny and max(dny) <= datetime.date.today() and not re.match(r"(až|po)\b", r["Znovu"]):
            cas.append(popis)
        else:
            ceka += 1
    vypis("Nastal čas zkusit znovu", cas, 40)
    vypis("Čeká na uživatele", clovek, 40)
    vypis("Chybí údaj (?)", neuplne, 40)
    print(f"Celkem {len(radky)} stop, dál čeká {ceka}.")
    return 0


def hledej(d, dotaz, n):
    fraze = re.findall(r"[„\"“](.+?)[“\"”]", dotaz)
    zbytek = re.sub(r"[„\"“].+?[“\"”]", " ", dotaz)
    vzory = [re.compile(re.escape(prosty(f))) for f in fraze] + [re.compile(r"\b" + kmen(s)) for s in re.findall(r"\w+", zbytek)]
    if not vzory:
        return False

    def projdi(nadpis, polozky):
        out = []
        for kde, t in polozky:
            t = re.sub(r"\s+", " ", t)
            p = prosty(t)
            if all(v.search(p) for v in vzory):
                out.append(f"{kde}: {okoli(t, vzory[0].search(p))}")
        vypis(nadpis, out, n)
        return len(out)

    P = [(d.jmeno(k), "; ".join([p.get("n") or "", *p.get("f", []), p.get("note") or ""])) for k, p in d.P.items() if k not in d.SAME]
    celkem = projdi("Předci", P) + projdi("Příbuzní", [(f"k {s.get('k')}", f"{s.get('n')}: {s.get('t')}") for s in d.SIDE])
    celkem += projdi("Zápisy", [(k, " ".join(str(x or "") for x in (z.get("datum"), z.get("nazev"), z.get("shrnuti"), *(d.prepisy.get(k) or {}).values())))
                                for k, z in d.zapisy.items()])
    celkem += projdi("Knihy", [(k, " ".join(str(x) for x in v.values())) for k, v in d.svazky.items()])
    celkem += projdi("Deník", [(f"ř. {c} ({r.get('datum', '')})", " | ".join(list(r.values())[2:])) for c, r in d.denik])
    return celkem + projdi("Texty", d.texty())


def main(a):
    if not a or {"-h", "--help"} & set(a):
        print(__doc__)
        return 0
    if a == ["navrat"]:
        return navrat()
    n = NAJVYS
    if "-n" in a:
        i = a.index("-n")
        if i + 1 >= len(a) or not a[i + 1].isdigit():
            print("Za -n patří počet řádků.")
            return 2
        n, a = max(1, int(a[i + 1])), a[:i] + a[i + 2:]
    prikaz = {"osoba": osoba, "zapis": zapis, "misto": misto, "denik": denik}.get(a[0]) if len(a) > 1 else None
    d = Data()
    if not (prikaz(d, " ".join(a[1:])) if prikaz else hledej(d, " ".join(a), n)):
        print("V datech nic. Zkus jiný tvar jména nebo méně slov.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
