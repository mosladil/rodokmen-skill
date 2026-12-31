"""Adresy osob v export_web.py: nová osoba nesmí převzít adresu starší. Spuštění: python3 -I tests/web/test_adresy.py"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "skills", "rodokmen", "tools"))
from export_web import adresy_osob as a

assert a({3: "dorota", 9: "dorota", 4: "jan-1700", 5: ""}, {}) == {3: "dorota", 9: "dorota-9", 4: "jan-1700", 5: "-5"}
assert a({3: "dorota", 9: "dorota"}, {"dorota": 9}) == {3: "dorota-3", 9: "dorota"}          # 9 tu byla dřív
assert a({3: "dorota", 9: "dorota-1650"}, {"dorota": 9}) == {3: "dorota", 9: "dorota-1650"}   # 9 už se jmenuje jinak
print("Adresy: OK")
