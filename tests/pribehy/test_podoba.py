"""pribehy_kontrola.podoba a kresba.py. Spuštění: python3 -I tests/pribehy/test_podoba.py"""
import os, sys, tempfile
import xml.dom.minidom as xml

KOREN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "skills", "rodokmen")
sys.path.insert(0, os.path.join(KOREN, "tools"))
import kresba
from pribehy_kontrola import podoba, jednotvarnost

with tempfile.TemporaryDirectory() as d:
    open(os.path.join(d, "a.svg"), "w").close()
    hl = "---\ntitle: X\nobrazek: a.svg\n---\n"
    fig = '<figure class="pribeh-foto"><img src="/img/ilustrace/{}" alt="x" /><figcaption>{}</figcaption></figure>\n'
    assert podoba(hl + "Na jaře 1835 se vdala.\n" + fig.format("a.svg", "Zápis 3. 5. 1835"), d) == []
    assert "nemá kresbu" in podoba("---\ntitle: X\n---\nText", d)[0]
    assert podoba("---\nobrazek: \"b.svg\"\n---\n", d) == ["obrázek data/ilustrace/b.svg chybí"]
    assert "popisek" in podoba(hl + fig.format("a.svg", " "), d)[0]
    data = "Dne 3. května 1835 se vdala. " * 5
    assert "5 přesných dat" in podoba(hl + data, d)[0]
    assert podoba(hl + data + "slovo " * 1500, d) == []                     # pár dat v delším příběhu nevadí
    assert podoba(hl + "\nZápisy: " + data, d) == []                        # řádky zdrojů se nepočítají
    assert "Rozděl" in podoba(hl + "slovo " * 2100, d)[0]

for nazev, f in kresba.DILY.items():
    xml.parseString(kresba.scena(f"{nazev} & <x>", f()))
for f in os.listdir(os.path.join(KOREN, "template", "ukazka", "ilustrace")):
    xml.parse(os.path.join(KOREN, "template", "ukazka", "ilustrace", f))

# rozvržení kreseb: sousedi, víc než třetina stejných a okna; stará kresba bez kompozice je předmět vpředu
s = lambda k, *d: kresba.scena("x", *d, kompozice=k)
assert jednotvarnost([("a", s("predmet")), ("b", s("shora")), ("c", s("predmet"))]) == []
assert jednotvarnost([("a", s("lide")), ("b", s("lide"))], rodu=1) == []   # příběh rodu a první krátký nestojí vedle sebe
assert "a a b" in jednotvarnost([("a", s("predmet")), ("b", "<svg>")])[0]
strida = [(str(i), s("predmet" if i % 2 else "rez")) for i in range(6)]
assert len(jednotvarnost(strida)) == 2 and "3 z 6" in jednotvarnost(strida)[0]
okno = kresba.za_oknem(500, 30, 300, 200)
assert "okna je na 2" in jednotvarnost([("a", s("predmet", okno)), ("b", s("lide")), ("c", s("detail", okno))])[0]
for k, d in {"silueta": kresba.silueta(kresba.dum(100, 200)), "shora": kresba.deska(),
             "rez": kresba.rez_domu(100, 330, 600, 200, (.5, "#fff", kresba.krava(0, 0)), (.5, "#eee")), "pruceli": kresba.ulice(300, (150, 120, "#fff", "#a00"))}.items():
    xml.parseString(s(k, d))
svg = kresba.scena("x", kresba.dum(100, 200), nebe="#ffe8c8")   # cizí obloha se převede na paletu, barvy se ztlumí
assert kresba.NEBE["pisek"] in svg and "#ffe8c8" not in svg and kresba.RED not in svg and kresba.INK in svg
assert kresba.NEBE["stena"] in kresba.scena("x", nebe="#8a5a3c") and kresba.NEBE["noc"] in kresba.scena("x", nebe="#56669c")
assert "obrysů" in jednotvarnost([("a", s("silueta")), ("b", s("lide")), ("c", s("silueta"))])[0]
print("Podoba příběhů a kresby: OK")
