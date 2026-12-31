"""zajimavosti.py: vzorce přes generace a kontrola výběru. Vymyšlené osoby. Spuštění: python3 -I tests/pribehy/test_zajimavosti.py"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "skills", "rodokmen", "tools"))
import zajimavosti as z

o = lambda n, *f, **k: dict(n=n, f=list(f), st="doc", **k)
P = {1: o("Jan Malý", "* 1. 1. 1900 Lhota"),
     2: o("Josef Malý", "* 1. 3. 1870 Lhota", "× 1. 9. 1899 Lhota, Eva Bílá", "povolání: kovář (1899)"),
     3: o("Eva Bílá", "* 5. 5. 1875 Ves", "† 2. 2. 1910 Lhota, příčina: souchotiny"),
     4: o("Karel Malý", "* 1. 1. 1840 Lhota", "× 1. 1. 1870 Lhota, Anna Nová", "† 1. 1. 1880 Lhota", "kovář"),
     5: o("Anna Nová", "* 1. 1. 1845 Ves", "× 1. 1. 1870 Lhota, Karel Malý", "× 1. 1. 1882 Lhota, Petr Starý"),
     8: o("Václav Malý", "* 1. 1. 1800 Lhota", "kovář ve Lhotě"),
     6: o("Jiří Bílý", "* 1. 1. 1850 Ves", "syn kováře Jiřího", "1858 zemřelý krejčí, otec Karla Bílého, kováře ve Vsi", "× 1. 1. 1874 Ves, Marie Horová"), 7: o("Marie Horová", "* 1. 1. 1855 Ves", "nemanželská dcera Rozálie Horové")}
SIDE = [{"k": 3, "n": "Emil Bílý", "r": ["krest_emil"], "t": "Starší bratr Evy, * 9. února 1874 Ves."}, {"k": 3, "n": "Ota Bílý", "t": "Nevlastní bratr, * 1. 1. 1860."},
        {"k": 2, "n": "Pavel Malý", "t": "Dvojče Josefa, * 1. 3. 1870."}, {"k": 1, "n": "Ida", "t": "Sestra Jana, * 1. 1. 1902 Lhota, † 5. 2. 1902."},
        {"k": 1, "n": "Aloisie", "t": "Sestra Jana, * 1. 1. 1904, žila tři dny."}, {"k": 1, "n": "dítě", "t": "Bratr Jana, mrtvě narozen 1. 1. 1906."},
        {"k": 3, "n": "hoch", "t": "Bratr Evy, mrtvě narozen 1. 1. 1880."}, {"k": 2, "n": "Vít Malý", "t": "Bratr Josefa, * 1868, utonul v rybníce."},
        {"k": 2, "n": "Jan Zmrzlý", "t": "Bratr Josefa, svědek Jan Zmrzlý."}]
R = z.Rodina(P, {}, SIDE)
v = {n: (f, e, p) for n, f, e, p in z.vzorce(R)}
f, e, p = v["Dítě před svatbou, na cestě při svatbě nebo bez zapsaného otce"]
assert set(f) == {1, 2, 3, 7}, f
assert "122 dní po" in f[1] and "Emil Bílý 39 dní po" in f[3] and "nemanželské" in f[7], f   # první dítě i ze sourozenců, ne z nevlastních
assert [len(r) for r in z.rady(R, f, p)] == [3, 2] and z.rady(R, f, p)[0] == [7, 3, 1]
assert set(v["Mrtvě narozené děti"][0]) == {1, 3} and R.male == {1: ["Ida", "Aloisie"]}, (v, R.male)
vy = dict(z.vyjimky(R))
assert len(vy["Násilná smrt nebo neštěstí"]) == 1 and "Vít Malý" in vy["Násilná smrt nebo neštěstí"][0], vy
W = {1: o("Jan", "* 1. 3. 1840 Lhota"), 2: o("Petr", "† 1. 1. 1840 Lhota"), 3: o("Eva"), 4: o("Vít", "† 5. 5. 1800 Ves"), 5: o("Anna")}
w = {n: f for n, f, *_ in z.vzorce(z.Rodina(W, {}, [{"k": 2, "n": "Ida", "t": "Sestra Petra, pohrobek."}]))}["Dítě narozené po smrti otce"]
assert set(w) == {1, 2} and "60 dní" in w[1], w
f, e, p = v["Dítě, které brzy ztratilo rodiče (do 15 let)"]
assert z.Rodina(P, {}, [dict(SIDE[0], r=[])]).deti[3][0][0] == "Emil Bílý [bez zápisu]"
assert "matku v 10" in f[1] and "ztratil otce v 9" in f[2], f
f, e, p = v["Řemeslo a stav: kovář"]
assert z.rady(R, f, p) == [[8, 4, 2]] and 6 not in f                       # syn kováře není kovář
assert z.sila(R, {1: "", 2: ""}, {1, 2, 3, 4}, "oba") == (1, None)             # málo údajů: nelze posoudit
L = {2 ** i: o(f"Muž {i}", f"* 1. 1. {1900 - 5 * i} Lhota") for i in range(12)}
RL = z.Rodina(L)
je, nahoda = z.sila(RL, {k: "" for k in list(L)[:6]}, set(L), "oba")
assert je == 5 and 1.5 < nahoda < 5, (je, nahoda)
assert z.linie(RL, [8, 4, 2], set(L), {8: "", 4: "", 2: ""})[0] == "po otci" and len(z.linie(RL, [8, 4, 2], set(L), {})[1]) == 12
assert z.linie(R, [7, 3, 1], set(), {})[0] == "po matce" and z.linie(R, [5, 2, 1], set(), {})[0].startswith("smíšená")
assert z.Rodina({1: o("Jan"), 2: dict(n="otec neuveden", f=[])}).lide == [1]

zaj = z.oddily("# Z\n<!-- x -->\n## A\nTéma: Vzorce v rodině\nŘada: jan-maly | x; nikdo | y\nText [Jan](/osoba/jan-maly/).\n## B\n" + "slovo " * 50
               + "\nTéma: Jména\n## C\nBez osoby.\n## D\nKovář Josef postavil kapličku nedaleko mlýna [Josef](/osoba/josef/).")
assert [(n, t) for n, t, _, _ in zaj] == [("A", "Vzorce v rodině"), ("B", "Jména"), ("C", ""), ("D", "")] and "Téma" not in zaj[0][2]
h = "\n".join(z.kontrola(zaj, {}, {"josef": "Kovář Josef postavil kapličku nedaleko mlýna."}, {"jan-maly", "josef"}))
assert all(x in h for x in ("neznámá osoba nikdo", "„B“ má 50 slov", "„C“ nemá téma ani osobu", "„D“ opakuje vyprávění")) and h.count("\n") == 3, h
assert z.kontrola([("X", "", "text", "")] * 31, {}, {}, set())[0].startswith("31 zajímavostí a žádná")
assert z.prijmeni({"n": "Jan Novák zvaný Mlynář"}) == z.prijmeni({"n": "Jan Novák starší"}) == "novak" and z.prijmeni({"n": "Jan Zejdl"}) == z.prijmeni({"n": "Jan Seidl"}) and z.prijmeni({"n": "Kateřina"}) == ""
assert z.ciste_linie(RL, 0) == [[2 ** i for i in range(1, 12)]] and z.ciste_linie(RL, 1) == []
RZ = z.Rodina({1: o("Jan Malý"), 2: o("Petr Malý"), 4: o("Josef Dlouhý"), 3: o("Anna Krátká")})
assert z.zmeny_prijmeni(RZ) == [(2, 4)]
assert round(z.podobnost([(1, 2), (2, 4), (3, 6)]), 3) == 1
D = {"a": ["b"], "b": ["c"]}
vz = lambda rada, tema=z.VZORCE: z.kontrola([("X", tema, "Text.", rada)], {}, {}, set(), D)
assert vz("a | x; b | y; c | z") == [] and vz("a | třikrát") == [] and vz("a; c", z.OSUDY) == []
assert "není rodový vzorec" in vz("a; b")[0] and "není rodový vzorec" in vz("a; c; b")[0] and "není rodový vzorec" in vz("")[0]
par = "[a](/osoba/a/) [b](/osoba/b/)"
assert "kryje s příběhem" in z.kontrola([("X", "Jména", par, "")], {"pribeh_x.md": par}, {}, set())[0]
assert z.kontrola([("X", "Jména", par + " [Víc](/pribehy/x/)", "")], {"pribeh_x.md": par}, {}, set()) == []
Q = {1: o("Jan Malý", "* 1. 1. 1840 Lhota"), 2: o("Josef Malý", "* 1. 1. 1800 Lhota", "× 1. 1. 1828 Lhota, Eva Bílá", "děti: Vít 1832, Jan 1840, vnuk 1875"),
     3: o("Eva Bílá", "* 1. 1. 1808 Ves", "† 20. 1. 1840 Lhota"), 4: o("Karel Malý"), 5: o("Anna Nová")}
n = z.neuplne(z.Rodina(Q, {}, [{"k": 1, "n": "Ida Malá", "t": "Sestra Jana, * 1. 1. 1834 Lhota."}, {"k": 1, "n": "Vít Malý", "t": "Bratr Jana, * 1. 1. 1832 Lhota, † 1833."}]))
assert n[0][1] == 1 and n[0][2]["deti"] == [1832, 1834, 1840], n                             # vnuk 1875 se nepočítá
h = " | ".join(n[0][2]["hledat"])
assert "matka zemřela 19 dní po narození (Jan Malý)" in h and "po svatbě (1828 → 1832)" in h and "mezera 1834–1840" in h and "neznámý osud: Ida Malá –" in h, h
Q[2]["note"] = "Podle rejstříku měl děti Ema 1829, Jan 1836 a Vít 1838."
assert any("poznámka u osoby 2" in c for c in z.neuplne(z.Rodina(Q))[0][2]["hledat"])
doplneno = [{"k": 1, "n": f"{j} Malý ({r})", "t": "Sourozenec Jana."} for j, r in (("Ema", 1829), ("Jan", 1836), ("Vít", 1838))]
assert not any("poznámka" in c for c in z.neuplne(z.Rodina(Q, {}, doplneno))[0][2]["hledat"])
Q[4], Q[5] = o("Karel Malý", "* 1. 1. 1770 Lhota", "† 1. 1. 1802 Lhota"), o("Anna Nová")
assert any("asi 1790–1803" in c for _, k, x in z.neuplne(z.Rodina(Q)) if k == 2 for c in x["hledat"])                        # otec zemřel 1802
assert not z.neuplne(z.Rodina({1: o("A", "* 1. 1. 1950"), 2: o("B"), 3: o("C")}))            # mladší rodiny ne
assert z.svateb(o("A", "× 1. 1. 1800 Ves, Eva", "× Eva")) == 1 and z.svateb(o("B", "1. × Eva", "2. × Anna")) == 2 and z.svateb(P[5]) == 2   # táž svatba dvakrát
S = z.Rodina({1: o("Jan Malý", "* 1948 Lhota"), 2: o("Josef Malý", "× 6. 12. 1947 Lhota, Eva Bílá"), 3: o("Eva Bílá", "* 1. 6. 1923 Ves"),
              4: o("Karel Malý"), 5: o("Anna Nová"), 6: o("Jiří Bílý", "× 1. 1. 1923 Ves, Marie Horová"), 7: o("Marie Horová", "* 1. 3. 1898 Ves"),
              14: o("Petr Hora", "× 1. 1. 1899 Ves, Ida Dlouhá"), 15: o("Ida Dlouhá")})
na_ceste, pred, mozna, posuz = z.svatba_a_dite(S)
assert na_ceste[3][0] == 151 and pred[7][0] < -300 and set(mozna) == {1} and str(mozna[1][2]) == "1948-08-07" and posuz == {3, 7}, (na_ceste, pred, mozna)
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()) as v:
    z.vypis_svatby(S)
assert "Jiří Bílý a Marie Horová (děti předka 3): Eva Bílá 22 týdnů po svatbě" in v.getvalue() and "platí při narození před 7. 8. 1948" in v.getvalue(), v.getvalue()
S = z.Rodina({1: o("Jan Malý", "* 1. 1. 1866 Lhota"), 2: o("Vít Malý", "× 5. 4. 1853 Lhota, Ludmila Bílá", "děti: Ema 1854, Josef 1853"), 3: o("Ludmila Bílá")}, {}, [
    {"k": 1, "n": "Josef Malý (* 1853)", "t": "Nejspíš bratr Jana (* 1866). Narozen 19. 4. 1853, syn kováře Víta Malého a Ludmily."},
    {"k": 1, "n": "Petr Malý (* 1841)", "t": "Nevlastní bratr Jana, syn Víta a Ludmily, * 1. 1. 1841."}])
assert [(n, str(d.od)) for n, d in S.deti_paru(1)] == [("Jan Malý", "1866-01-01"), ("Josef Malý (* 1853)", "1853-04-19"), ("Ema (* 1854)", "1854-01-01")], S.deti_paru(1)
assert z.svatba_a_dite(S)[0][1][0] == 14
S = z.Rodina({1: o("Jan Malý", "* 1. 1. 1936 Lhota"), 2: o("Vít Malý", "* 1900 Lhota"), 3: o("Ida Bílá", "* 1. 2. 1911 Lhota")}, {}, [
    {"k": 1, "n": "Ema Malá", "t": "Sestra Jana, * 1. 3. 1938 Lhota."}, {"k": 1, "n": "Iva Malá (* 1952)", "t": "Sestra Jana, provdaná Nová (manžel Petr Nový, * 1943)."}])
b, e = z.benjaminci(S)
assert e == {1} and b[1][0].startswith("Iva") and b[1][1] == 13 and b[1][3] == 3 and dict(b[1][4])[3] in (40, 41), b
assert z.narozeni_side({"n": "Jan Malý (svatba 1770)", "t": "Bratr Jiřího."}) is None and z.narozeni_side({"n": "Ota Malý (* 1780)", "t": "Bratr Jana. Syn Karel * 1. 1. 1805."}).rok == 1780
# první svatba bez dne se nesmí zaměnit s druhou; den nebo měsíc narození se vezme ze zápisu o křtu; nevlastní sestra z faktu „děti“ se nepočítá
P = {1: o("Jan Malý", "* 1. 2. 1743 Lhota"), 2: o("Vít Malý", "× listopad 1738 Lhota, Ida Bílá", "× 8. 11. 1748 Lhota, Eva Horová"), 3: o("Ida Dlouhá")}
assert z.Rodina(P).snatek(1) is None
P = {1: dict(o("Jan Malec", "* 1. 2. 1743 Lhota"), r=["a", "b"]), 2: o("Vít Malec", "× 5. 10. 1738 Lhota, Ida Bílá", "děti: Ema 1739, Ota 1731"), 3: o("Ida Bílá")}
side = [{"k": 1, "n": "Ota Malec (* 1731)", "t": "Nevlastní bratr Jana."}]
for kdy, dni, kdo in (("3. 1. 1739", 90, "Ema (* 1739)"), ("1739-01-03", 90, "Ema (* 1739)"), ("leden 1739", 118, "Ema (* 1739) nejvýš")):
    S = z.Rodina(P, {}, side, {"a": (z.datum_zapisu(kdy), "Křest Emy Malcové (1739)"), "b": (z.datum_zapisu("3. 3. 1739"), "Křest Emy Nové (1739)")})
    assert z.svatba_a_dite(S)[0][1][:2] == (dni, kdo) and not z.svatba_a_dite(S)[1], (kdy, z.svatba_a_dite(S))
# vztahy, které se překrývají: dítě brzy po rozvodu, rychlá nová svatba, dítě po smrti otce, uznání otcovství, rozvod bez data
P = {1: o("Jan Malec", "* 1. 6. 1851 Lhota"), 2: o("Vít Malec", "× 1. 3. 1851 Lhota, Ida Bílá", "† 1. 1. 1855 Lhota"), 3: o("Ida Bílá", "rozvedena 1. 2. 1851"),
     4: o("Petr Malec", "ovdověl 1. 5. 1820", "× 1. 6. 1820 Lhota, Eva Nová"), 5: o("Eva Nová", "poprvé provdaná Horová, rozvedená před rokem 1820")}
side = [{"k": 1, "n": "Ota Malec", "t": "Bratr Jana, * 1. 3. 1855 Lhota."}, {"k": 1, "n": "Ema Malcová", "t": "Sestra Jana, * 1. 3. 1857 Lhota."}, {"k": 1, "n": "Pavla", "t": "Sestra Jana, * 1. 3. 1850, otec ji uznal 5. 5. 1851."},
        {"k": 1, "n": "Karel Kos", "t": "Synovec Jana, syn jeho sestry Emy. * 1. 3. 1859 Lhota."}]
R = z.Rodina(P, {}, side[:2] + side[3:])
poceti, rychle, po_otci, bez_data = z.mezi_vztahy(R)
assert [(k, v[1], v[3]) for k, v in poceti.items()] == [((1, 3), "Jan Malec", "rozvod")], poceti
assert list(rychle.values()) == [31] and bez_data == [5], (rychle, bez_data)
assert po_otci == {(1, "Ota Malec [bez zápisu]"): 59, (1, "Ema Malcová [bez zápisu]"): 790}, po_otci
assert "uznal" in z.otcovstvi(z.Rodina(P, {}, side), 1, "Pavla [bez zápisu]") and not z.otcovstvi(R, 1, "Jan Malec")
for t, n in (("nemanželská dcera Idy", 1), ("v křtu „legitima filia“, rodiče byli oddáni dvakrát", 0)):
    P = {1: o("Eva Malcová", "* 1. 3. 1850 Lhota", t), 2: o("Vít Malec", "× 1. 3. 1851 Lhota, Ida Bílá"), 3: o("Ida Bílá")}
    assert len(z.svatba_a_dite(z.Rodina(P))[1]) == n, t
assert z.datum_zapisu("1739") is None and z.datum_zapisu("31. 2. 1739") is None
print("Zajímavosti: OK")
