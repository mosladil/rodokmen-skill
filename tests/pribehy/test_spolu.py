"""spolu.py: rodiny, které se znaly před svatbou, pravnoučata, úmrtí po sobě, vdovství. Vymyšlené osoby. Spuštění: python3 -I tests/pribehy/test_spolu.py"""
import os, sys
from datetime import date

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "skills", "rodokmen", "tools"))
import spolu as s, zajimavosti as z

o = lambda n, *f, **k: dict(n=n, f=list(f), st="doc", **k)
P = {1: o("Jan Koudelný", "* 5. 5. 1800 Lhota"),
     2: o("Josef Koudelný", "* 1. 3. 1770 Lhota", "× 1. 9. 1799 Lhota, Eva Brázdová", "† 1. 2. 1805 Lhota", r=["krest_josef"]),
     3: o("Eva Brázdová", "* 5. 5. 1775 Ves", "† 2. 2. 1845 Lhota"),
     4: o("Karel Koudelný", "* 1. 1. 1740 Lhota", "† 1. 1. 1801 Lhota"), 5: o("Anna Nováčková", "* 1. 1. 1745 Ves", "† 20. 1. 1801 Lhota"),
     6: o("Matěj Brázda", "* 1. 1. 1745 Ves", "† 3. 3. 1810 Ves"), 7: o("Marie Horová", "* 1. 1. 1750 Ves", "† 4. 4. 1811 Ves"),
     8: o("Vít Koudelný", "* 1. 1. 1715 Lhota", "† 1. 1. 1802 Lhota")}
SIDE = [{"k": 2, "n": "Ema Koudelná", "t": "Sestra Josefa.", "r": ["umrti_ema"]}, {"k": 2, "n": "Ota a Ida Koudelní", "t": "Sourozenci Josefa, † 5. 1. 1801."}]
Z = {"krest_josef": (z.datum_zapisu("1. 3. 1770"), "N", "Křest Josefa Koudelného (1770)", "Kmotr Matěj Brázda, sedlák; svědek Petr Hora."),
     "umrti_ema": (z.datum_zapisu("10. 2. 1801"), "Z", "Úmrtí malé Emy Koudelné (1801)", "")}
R = z.Rodina(P, {}, SIDE)
x = s.znali(R, Z)
assert [(i[0], i[1], i[2], i[4]) for i in x] == [(29, (2, 3), "krest_josef", True)], x
assert not s.znali(R, {"krest_josef": (*Z["krest_josef"][:3], "Matěj Brázda bydlel vedle. Kmotr Petr Hora.")})   # zmínka mimo kmotry
BEZ = {"krest_josef": (*Z["krest_josef"][:3], "Otec Karel Koudelný.")}      # kmotři jen ve faktech, a to vlastního křtu
for fakt, n in (("kmotři: Matěj Brázda, sedlák", 1), ("* 1. 3. 1770 Lhota; kmotr Matěj Brázda", 1), ("kmotři dcery Evy: Matěj Brázda", 0), ("kmotr Matěje Brázdy", 0)):
    assert len(s.znali(z.Rodina({**P, 2: dict(P[2], f=P[2]["f"] + [fakt])}, {}, SIDE), BEZ)) == n, fakt
prav, ctyri, vime = s.dozili(R)
assert prav == {8: [1]} and ctyri == [1] and vime == 1, (prav, ctyri, vime)
dni, kdo, k = s.po_sobe(R, Z)[0]
assert (dni, k, [d for d, _ in kdo]) == (40, 2, [date(1801, 1, 1), date(1801, 1, 20), date(1801, 2, 10)]), (dni, kdo)
assert s.vdovstvi(R) == [(40, 3, 2, 29)], s.vdovstvi(R)
for svatba in ("× 1. 1. 1807 Lhota, Petr Hora", "2× 1. 1. 1807 Lhota", "2. manželství × 1. 1. 1807 Lhota", "2. × 1. 1. 1807 Lhota", "druhá svatba 1. 1. 1807 Lhota", "podruhé se vdala 1807"):
    P[3] = dict(P[3], f=P[3]["f"][:2] + [svatba])
    assert s.vdovstvi(z.Rodina(P, {}, SIDE)) == [], svatba
print("Spolu: OK")
