"""pribehy_kontrola.podoba a kresba.py. Spuštění: python3 -I tests/pribehy/test_podoba.py"""
import os, sys, tempfile
import xml.dom.minidom as xml

KOREN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "skills", "rodokmen")
sys.path.insert(0, os.path.join(KOREN, "tools"))
import kresba
from pribehy_kontrola import podoba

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
print("Podoba příběhů a kresby: OK")
