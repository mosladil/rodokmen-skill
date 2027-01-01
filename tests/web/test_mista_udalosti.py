"""Obec narození a úmrtí z textu faktů (export_web.place_events); z ní počítá mapa i Statistiky. Vymyšlené osoby a obce.
Spuštění: python3 -I tests/web/test_mista_udalosti.py"""
import importlib.util
import os
import sys

TOOLS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "skills", "rodokmen", "tools")
sys.path.insert(0, TOOLS)
spec = importlib.util.spec_from_file_location("export_web", os.path.join(TOOLS, "export_web.py"))
ew = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ew)
MISTA = {"Telč": {"re": r"\bTelč[ei]?\b"}, "Lhota": {"re": "Lhot"}, "Července": {"re": "Červen"}, "Pohřebačka": {"re": "Pohřebač"}}
PLACES = [dict(name=n, slug=ew.slugify(n)) for n in MISTA]


def obce(*fakty):
    return [(e["t"], e["pl"]) + (("okoli",) if e.get("okoli") else ()) for e in ew.place_events({"a": dict(slug="a", sex="F", facts=list(fakty))}, PLACES, MISTA)]


for fakty, cekam in (
    (["* 7. 7. 1777 Telč, křest 8. 7."], [("birth", "telc")]),                       # název končí českou hláskou
    (["† 9. 9. 1799 Telč, asi 50 let, pohřben 11. 9."], [("death", "telc")]),
    (["† 1788 Nikde, asi 33 let; pohřben 5. 5. v Lhotě"], [("death", "lhota", "okoli")]),                      # hřbitov není místo úmrtí
    (["† 8. 8. 1788, farnost Lhota, tkadlec"], [("death", "lhota", "okoli")]), (["* 1750 Nikde čp. 1, fara Lhota"], [("birth", "lhota", "okoli")]),
    (["† mezi červencem 1755 a zářím 1757"], []),                                       # měsíc není obec
    (["* 1750 Pohřebačka čp. 2"], [("birth", "pohrebacka")]),
    (["* 1750 Rusek u Telče"], []),                                                     # Telč je jen upřesnění
    (["* 1630", "sedlák v Telči", "1664 kmotr v Lhotě"], [("residence", "telc")]),      # bydliště bez roku se neztratí
    (["* 1682", "otec zemřel 1657", "sedlák v Telči", "1706 šafář"], [("residence", "telc")]),
    (["* 1630 Telč", "sedlák v Telči"], [("birth", "telc")]),
    (["* únor 1758 na panství Rusek, pokřtěn 1758 Lhota"], []),                         # kostel nenahradí neznámou obec narození
    (["nevěsta z č. 54 v Telči", "× 1750 Lhota (nevěsta z Telče č. 54)"], [("marriage", "lhota"), ("residence", "telc")]),
    (["1706 šafář", "sedlák v Telči (psán Nowak)"], [("residence", "telc")]),
    (["kovář v Telči, poddaný panství Lhota (1737, 1739)"], [("residence", "telc")]),  # rok stojí až u panství
    (["1750 sedlák v Rusku u Telče"], []), (["1750 sedlák v Telči, fara Lhota"], [("residence", "telc")]),
    (["svědci na svatbě 1743: Jan z Telče; Anna, dcera Josefa ze Lhoty"], []),          # výčet cizích lidí i za středníkem
    (["kmotři 1750: Jan z Telče; × 1770 Lhota, Anna"], [("residence", "lhota")]),       # vlastní sňatek ve stejném údaji platí
    (["křtěn 3. 3. 1750 v Telči, ze Lhoty"], [("residence", "lhota")]),                 # doma je Lhota, v Telči kostel
    (["křtěn 3. 3. 1750 v Telči"], [("residence", "telc")]),
    (["× 3. 2. 1760 Lhota, farní kostel"], [("marriage", "lhota")]),
):
    assert obce(*fakty) == cekam, (fakty, obce(*fakty))
e = ew.place_events({"a": dict(slug="a", sex="M", facts=["* 1682", "otec zemřel 1657", "sedlák v Telči", "1706 šafář"])}, PLACES, MISTA)
for cizi in ("pohřben u kostela v Telči", "křest Telč, křtil farář", "manželka Dorota Nová z Telče", "manželka Anna, rozená v Telči"):
    assert not ew.place_events({"a": dict(slug="a", sex="M", facts=["1706 šafář", cizi])}, PLACES, MISTA), cizi
for cizi in ("rodiče: Jan Nový, šenkýř (1766 hospodský) v Telči", "1750 křest: otec Václav, syn Josefa a Marie rozené Malé z Telče"):
    assert not ew.place_events({"a": dict(slug="a", sex="M", facts=[cizi])}, PLACES, MISTA), cizi
assert not ew.place_events({"a": dict(slug="a", sex="M", facts=["1706 šafář", "nejspíš syn Pavla Nového z Telče"])}, PLACES, MISTA)
assert not ew.place_events({"a": dict(slug="a", sex="M", facts=["křest 1750; matka Anna, dcera Jana, chalupníka z Telče"])}, PLACES, MISTA)
e = ew.place_events({"a": dict(slug="a", sex="M", facts=["kolem roku 1800 v Telči, tkadlec (zápis o úmrtí 1879)"])}, PLACES, MISTA)
assert [x["y"] for x in e] == [1800], e
e = ew.place_events({"a": dict(slug="a", sex="M", facts=["* 1682", "otec zemřel 1657", "sedlák v Telči", "1706 šafář"])}, PLACES, MISTA)
assert [(x["y"], x["asi"]) for x in e] == [(1706, True)], e
ZEMREL = ["* 1700 Lhota", "† 1769 Lhota", "1801 uveden jako zemřelý otec Kláry: hostinský v Telči"]
rada = lambda fakta: [(x["pl"], x["y"], x.get("asi", False)) for x in ew.place_events({"a": dict(slug="a", sex="M", facts=fakta)}, PLACES, MISTA) if x["t"] == "residence"]
assert [(m, a) for m, _, a in rada(ZEMREL)] == [("telc", True)], rada(ZEMREL)                 # rok po smrti neplatí, obec ano
assert rada(ZEMREL + ["1750 hostinský v Telči"]) == [("telc", 1750, False)], rada(ZEMREL + ["1750 hostinský v Telči"])
assert rada(["1664 v Telči", "1701 naposled doložen v Telči"]) == [("telc", 1664, False), ("telc", 1701, False)]   # „žil 1701“ není narození
assert [(m, a) for m, _, a in rada(["† před 3. 3. 1733", "1734 uveden jako zemřelý sedlák v Telči"])] == [("telc", True)]
assert [(m, a) for m, _, a in rada(["† 3. (?) 4. 1725 Lhota", "1735 uveden jako sedlák v Telči"])] == [("telc", True)]
assert not rada(["† 1744 Lhota", "zpopelněna 1744, urna uložena v rodinném hrobě, Telč"])
assert not rada(["1950 bytem Lhotecká 12"])   # ulice není obec
assert rada(["† po 1750", "1760 kovář v Telči"]) == [("telc", 1760, False)]
print("Obce narození a úmrtí: OK")
