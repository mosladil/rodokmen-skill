"""Testy mapky na stránce osoby v tools/export_web.py (mapka_osoby, muze_zit).

Z kořene repozitáře:
  python3 -I tests/mapa/test_mapka_osoby.py
  (Windows: python -I -X utf8 tests/mapa/test_mapka_osoby.py)
Údaje jsou vymyšlené, nic se nestahuje. Mapka se ukáže od dvou míst, proto má každý případ navíc narození v Humpolci.
"""
import importlib.util, os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
spec = importlib.util.spec_from_file_location("export_web", os.path.join(REPO, "skills", "rodokmen", "tools", "export_web.py"))
ew = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ew)

MISTA = {"Humpolec": "Humpol", "Holice": "Holic", "Ostřetín": "Ostřetín", "Chlum": r"Chlum(?:u|ě)?\b",
         "Hradec": "Hrad(?:ec|ci)", "Nový Hradec": "Nov(?:ý|ém) Hrad(?:ec|ci)"}
GEO = [(dict(name=n, slug=ew.slugify(n), lat=50 + i / 10, lon=15.0), re.compile(rx)) for i, (n, rx) in enumerate(MISTA.items())]
vysledky = []


def ok(nazev, podminka, detail=""):
    vysledky.append(bool(podminka))
    print(("OK   " if podminka else "CHYBA"), nazev, "" if podminka else detail)


def mapka(*fakty, muz=True):
    return sorted(f"{p['t']}:{p['name']}" for p in ew.mapka_osoby(fakty, muz, GEO))


for nazev, fakty, cekam in [
    ("druhy údajů", ["sedlák v Ostřetíně č. 7", "× 1880 Chlum, Marie Nová", "† 1910 Holice"],
     ["death:Holice", "home:Ostřetín", "marriage:Chlum"]),
    ("povolání s dvojtečkou", ["povolání: kovář v Holicích (1784)"], ["home:Holice"]),
    ("pohřeb jinde než úmrtí", ["† 3. 4. 1850 Ostřetín; pohřben 5. 4. u sv. Víta v Holicích"], ["death:Ostřetín", "grave:Holice"]),
    ("pohřeb v neznámé obci", ["† 1682, pohřben 14. 2. 1682 v Kotěhůlkách, z Holic"], []),
    ("pohřben odkud, ne kde", ["pohřben 15. 10. 1705 z Holic, 70 let"], []),
    ("urna", ["urna uložena 5. 5. 1931 v rodinném hrobě, Holice"], ["grave:Holice"]),
    ("obec svědka", ["1782 při druhém sňatku chalupník; svědek Jan Novák z Holic"], []),
    ("ženich dcery", ["dcera Anna se 1777 provdala v Ostřetíně za Jana Nováka z Holic"], []),
    ("úmrtí dítěte", ["19. 11. 1783 zemřel syn Václav, 6 let; Holice č. 75"], []),
    ("další věta o cizí svatbě", ["1745 svatba jako mládenec s Annou Novou; poddaná do Holic"], []),
    ("původ nevěsty", ["× 1880 Marie Nová z Ostřetína"], []),
    ("vlastní původ", ["z Holic č. 13"], ["home:Holice"]),
    ("údaj o rodičích", ["sedlák v Ostřetíně, syn Karla, sedláka v Holicích", "otec Karel z Holic"], ["home:Ostřetín"]),
    ("středník v závorce", ["podučitel v Ostřetíně (Seznam 1855: Jan; asi Holice)"], ["home:Ostřetín"]),
    ("jeho žáci", ["1859 jeho žáky zkoušel v Holicích děkan"], []),
    ("vyloučená možnost", ["vyloučeno: Jan Novák z Holic není jeho otec"], []),
    ("panství a fara", ["chalupník v Ostřetíně, panství Holice", "bydlel v osadě (fara Holice)"], ["home:Ostřetín"]),
    ("delší název vyhrává", ["sedlák v Novém Hradci"], ["home:Nový Hradec"]),
    ("přívlastek", ["sedlák v Chlumu u Holic"], ["home:Chlum"]),
    ("pořadí a jistota", ["2× 1880 Holice, Marie Nová", "nejspíš † 1890 Ostřetín"], ["death:Ostřetín", "marriage:Holice"]),
    ("sňatek uprostřed údaje", ["z Ostřetína čp. 1, × 1800 Holice, Anna"], ["home:Ostřetín", "marriage:Holice"]),
    ("sňatek syna", ["syn Jan, × 1800 Holice"], []),
    ("dva sňatky", ["× 1. 1800 Holice, Marie; × 2. 1810 Chlum, Anna"], ["marriage:Chlum", "marriage:Holice"]),
    ("podruhé", ["podruhé × 1700 Holice, Marie"], ["marriage:Holice"]),
    ("slovy", ["zemřel 1850 v Holicích"], ["death:Holice"]),
    ("smrt příbuzného slovy", ["zemřela mu manželka 1850 v Holicích"], []),
    ("křest vnuka", ["křest vnuka 1800 v Holicích"], []),
    ("příjmení podle obce", ["podruh u Jana Chlumského v Ostřetíně"], ["home:Ostřetín"]),
    ("služba nevěsty", ["× Marie Nová, děvečka v Holicích"], []),
    ("stejné místo jen jednou", ["sedlák v Holicích", "1800 rychtář v Holicích"], ["home:Holice"]),
]:
    v, cekam = mapka("* 1850 Humpolec (fara Holice), syn Karla z Ostřetína", *fakty), sorted(cekam + ["birth:Humpolec"]) if cekam else []
    ok(nazev, v == cekam, f"{v} místo {cekam}")
ok("bydliště manžela u ženy", mapka("* 1850 Humpolec", "× Jan Nový, kovář v Holicích", muz=False) == ["birth:Humpolec", "home:Holice"])
ok("jediné místo mapku nemá", mapka("* 1850 Humpolec", "sedlák v Humpolci") == [])

for nazev, y, fakty, gen, cekam in [
    ("mladší 100 let bez úmrtí", "* 1960", [], 1, True), ("starší 100 let", "* 1880", [], 3, False),
    ("zemřelý podle roků", "1930–2001", [], 2, False), ("zemřelý podle údaje", "* 1960", ["† 2020 Holice"], 1, False),
    ("nejistý rok narození", "* 1950–1955", [], 1, True), ("asi a rozmezí", "* asi 1950–1955", [], 1, True),
    ("život za hvězdičkou", "* 1930–2001", [], 1, False), ("zemřel příbuzný", "* 1960", ["zemřel jí manžel 2020"], 1, True),
    ("zemřelá slovy", "* 1960", ["Zemřela 2020 v Holicích"], 1, False),
    ("prarodič bez roku", "", [], 2, True), ("vzdálený předek bez roku", "", [], 6, False),
]:
    v = ew.muze_zit(dict(y=y, facts=fakty, gen=gen), 2026)
    ok(nazev, v is cekam, v)

for n, cekam in [("Jan (* 1950–1955)", True), ("Jan (* 1930–2001)", False), ("Jan (1930–2001)", False)]:
    ok("příbuzný " + n, ew.zije_pribuzny(dict(n=n), 2026) is cekam)

print(f"{sum(vysledky)}/{len(vysledky)}")
sys.exit(not all(vysledky))
