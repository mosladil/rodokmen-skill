"""co_najit.py: co chybí, odhad let a obce, kniha, žijící. Vymyšlené údaje.
Spuštění: python3 -I tests/co_najit/test_co_najit.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "skills", "rodokmen", "tools"))
from co_najit import misto, roky_text, seznam, uzsi

J = {"Jan", "Eva"}
for f, m in [("* 19. 1. 1861 Lhota č. 34, syn Jana", "Lhota"), ("× 1807 fara Horní Ves, Eva Malá", "Horní Ves"), ("* (křest) 2. 2. 1712 Ves nad Labem čp. 2", "Ves nad Labem"),
             ("× 1792 Jan Malý", ""), ("* asi 1790 (1810 20 let)", ""), ("× asi 1745, Eva Malá", ""), ("† 1720 Dobrá jako vdovec", "Dobrá"), ("† 3. 4. 1901", ""),
             ("† před 3. 4. 1782 (u svatby dcery Evy uveden jako zemřelý)", ""), ("× 21. (?) 11. 1741 Lhota (fara Dobrá)", "Lhota")]:
    assert misto(f, J) == m, (f, misto(f, J))
assert misto("× 1792 Jan nad Vodou", J, {"Jan nad Vodou": 1}) == "Jan nad Vodou"
assert uzsi((1700, None), (None, 1750), (1800, 1810)) == (1700, 1750)

P = {
    1: dict(n="Petr Malý", y="* 1980", st="fam", f=[], r=[], note="Žijící – údaje jen základní."),
    2: dict(n="Karel Malý", y="* 1955", st="fam", f=["* 1955 Lhota"], r=[]),                       # bez úmrtí, mohl by žít
    3: dict(n="Jana Bílá", y="1958–2010", st="fam", f=["* 1. 2. 1958 Lhota", "† 2010 Lhota"], r=[]),
    4: dict(n="Jan Malý", y="1890–1950", st="doc", f=["* 5. 5. 1890 Lhota č. 1", "× 3. 2. 1920 Lhota, Eva Nová", "† 1950 Lhota (zápis 1950)"], r=["k_jan", "k_dite"]),
    5: dict(n="Eva Nová", y="asi 1895 – 1960", st="prob", f=["× 3. 2. 1920 Lhota, Jan Malý", "† 1960"], r=["k_dite"], nehledat={"umrti": "kniha shořela"}),
    8: dict(n="Josef Malý", y="", st="mh", f=[], r=["k_jan"]),
    9: dict(n="matka neuvedena", y="", st="unk", f=[], r=[]),
}
zaz = [dict(klic="k_jan", druh="N", datum="5. 5. 1890", nazev="Křest", svazek="n1"), dict(klic="k_dite", druh="N", datum="7. 7. 1922", nazev="Křest dítěte", svazek="n1")]
sv = {"n1": dict(svazek="N Lhota 1880–1925"), "o1": dict(svazek="Oddaní Lhota 1900–1949", url="https://example.org/"), "o2": dict(svazek="Oddaní Lhotka 1900–1930")}
v = {(x["k"], x["druh"]): x for x in seznam(P, zaznamy=zaz, svazky=sv, letos=2026, denik=[("7", "hledán Jana Malého, Lhota")])}
assert not {k for k, _ in v} & {1, 2, 9}, "žijící, možná žijící a zástupná osoba"
assert (4, "narozeni") not in v and (4, "umrti") not in v, "má zápis (klíč, nebo „(zápis …)“ u faktu)"
s = v[4, "snatek"]
assert (s["partner"], s["od"], s["do"], s["misto"], s["uroven"], s["kniha"]["id"], s["urad"], s["denik"]) == (5, 1920, 1920, "Lhota", 1, "o1", False, ["7"])
assert (5, "snatek") not in v and (5, "umrti") not in v, "sňatek jednou za pár, nehledat platí"
n = v[5, "narozeni"]   # zápis dítěte se nepočítá jako vlastní; obec odhadem
assert (n["od"], n["do"], n["misto"], n["misto_asi"], n["uroven"]) == (1890, 1900, "Lhota", True, 2) and n["kniha"]["id"] == "n1", n
j = v[8, "narozeni"]
assert (j["od"], j["do"], j["uroven"]) == (1830, 1872, 3) and roky_text(j) == "1830–1872"
assert v[3, "umrti"]["urad"] and v[3, "umrti"]["uroven"] == 1
u = [x["uroven"] for x in seznam(P, zaznamy=zaz, svazky=sv, letos=2026)]
assert u == sorted(u)
print("Co ještě najít: OK")
