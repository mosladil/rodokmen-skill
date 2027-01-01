"""kontrola.py: obce, které si výrazy v mista.json pletou, a víceslovné obce ve skloňovaném tvaru. Vymyšlené osoby.
Spuštění: python3 -I tests/mapa/test_zamene_obci.py"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "skills", "rodokmen", "tools"))
from kontrola import vyraz_obce, zamene_obce  # noqa: E402

for nazev, tvary, ne in (
    ("Dlouhá Lhota", ("Dlouhá Lhota", "v Dlouhé Lhotě", "z Dlouhé Lhoty"), ("Dlouhý Újezd", "Lhota")),
    ("Lhota pod Horou", ("Lhota pod Horou", "ve Lhotě pod Horou"), ("Lhota", "Lhotka pod Horou")),
    ("Nová Ves", ("Nová Ves", "v Nové Vsi", "do Nové Vsi"), ("Nové Veselí",)),
    ("Starý Hradec", ("ve Starém Hradci", "ze Starého Hradce"), ("Starý Hrad",)),
    ("Dolní Lipky", ("v Dolních Lipkách", "z Dolních Lipek"), ()),
    ("Zadní Hora", ("v Zadní Hoře", "ze Zadních Hor"), ()),
    ("Bílý Dvůr", ("z Bílého Dvora", "v Bílém Dvoře"), ()),
    ("Lípová, okres Xov", ("v Lípové", "Lípová"), ("Lípovník", "lípovský")),
    ("Ruda nad Řekou", ("z Rudy nad Řekou",), ("Ruda",)),
    ("Bílé Vody", ("v Bílých Vodách", "z Bílých Vod"), ("Bílý Dvůr",)),
    ("Hradec Nový", ("v Hradci Novém", "u Hradce Nového"), ()),
):
    rx = re.compile(vyraz_obce(nazev))
    for t in tvary:
        assert rx.search(t), (nazev, t, rx.pattern)
    for t in ne:
        assert not rx.search(t), (nazev, t, rx.pattern)
assert vyraz_obce("Holice") == "Holic"

bod = dict(lat=50.0, lon=15.0)
M = {"Lípa": dict(bod, re="Líp"), "Lípanec": dict(bod, re="Lípan"), "Lhota pod Horou": dict(bod, re=r"Lhota\ pod\ Horou"),
     "Hora": dict(bod, re=r"\bHor[ay]"), "Újezd u Lípy": dict(bod, re="Újezd[aě]? u Lípy")}
P = {8: dict(f=["* 1800 Lípanec čp. 3"]), 9: dict(f=["* 1805 Lípa"]), 10: dict(f=["sedlák ve Lhotě pod Horou"]), 11: dict(f=["z Újezda u Lípy"])}
dvojice, nechycene = zamene_obce(P, M)
assert dvojice == {("Lípa", "Lípanec"): {8: "Lípanec"}}, dvojice
assert nechycene == {"Lhota pod Horou": {10: "Lhotě pod Horou"}}, nechycene
P[12] = dict(f=["fara Lhoty pod Horou"])
assert zamene_obce(P, M)[1] == nechycene, "fara není bydliště"
M["Lípa"]["re"], M["Lhota pod Horou"]["re"] = "Líp(?!an)", vyraz_obce("Lhota pod Horou")
assert zamene_obce(P, M) == ({}, {})
print("Záměny obcí: OK")
