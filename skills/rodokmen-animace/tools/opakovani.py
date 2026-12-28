"""Místa k přečtení v textu vypravěče: python3 -I opakovani.py <vypravec.txt>. Nic nezakazuje, refrén a pointa zůstanou."""
import re, sys
from collections import Counter

DRUHY = {
    "vzdálenost": r"pěšky|kilometr|hodin\w* (?:cesty|chůze)|daleko",
    "letopočet": r"\b(?:rok|roku|roce) (?:tisíc|sedmnáct|osmnáct|devatenáct|šestnáct|patnáct|dva tisíce)",
    "věk": r"\bje (?:mu|jí) \w+|\b(?:mu|jí|\w+ovi) (?:je|jsou|bylo|byly) \w+ (?:let|roky)|\w+(?:letý|letá|leté)\b",
    "příbuzenství": r"\b(?:tatín|mamin|bratr|sestr|strýc|strýč|tet|děd|babič|vnuk|vnuč|syn(?!ov\w*sk)|dcer)\w*",
}

text = open(sys.argv[1], encoding="utf-8").read()
vety = [v for v in re.split(r"(?<=[.!?“])\s+", text) if v.strip()]
for druh, vyraz in DRUHY.items():
    nalezy = [v.strip() for v in vety if re.search(vyraz, v, re.I)]
    print(f"{druh}: {len(nalezy)} vět")
    for v in nalezy:
        print(f"  {v}")
obraty, zacatky = Counter(), Counter()
for v in vety:
    s = re.findall(r"\w+", v.lower())
    obraty.update({" ".join(s[i:i + 3]) for i in range(len(s) - 2)})
    zacatky.update([" ".join(s[:2])] if len(s) > 2 else [])
for nadpis, citac, mez in (("Opakované obraty", obraty, 2), ("Stejné začátky vět", zacatky, 2)):
    print(f"{nadpis} (aspoň {mez}×):")
    for obrat, pocet in citac.most_common():
        if pocet >= mez:
            print(f"  {obrat}: {pocet}×")
