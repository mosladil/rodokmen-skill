"""pokryti.py: co je z knihy přečtené, podle deníku. Vymyšlená data. Spuštění: python3 -I tests/pokryti/test_pokryti.py"""
import json, os, shutil, subprocess, sys, tempfile

T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "skills", "rodokmen", "tools", "pokryti.py")
RADKY = [
    ("SOA Xov, Lhotka 02, křty", "sn. 10–20 (I 1700 – V 1710), čteno po celých stranách", "Novák"),
    ("Lhotka 02 (portál)", "sn. 18–30 (1709–1720); orientačně", "Dvořák"),
    ("SOA Xov, Lhotka 02", "sn. 36–40 (1725–1730)", "Král"),
    ("SOA Xov, Lhotka 02", "sn. 33 – s dokladem", "Křest Jana Nováka"),
    ("SOA Xov, Lhotka 02", "zbývá sn. 50–60", "Král"),
    ("SOA Xov, Lhotka 02", "sn. 61–65 nečteny", "Král"),
    ("SOA Xov, Lhotka 11 (křty) a 13 (zemřelí)", "11: sn. 5–9, 12–14 celé; 13: sn. 40–45", "Malý"),
    ("SOA Xov, Lhotka 11 a 13", "sn. 70–80", "Malý"),
    ("ZA Dol, N Ves 1773–1806 (Xx I 2)", "snímky 164–188 (I 1784 – 1786), každá strana", "Hrubý"),
    ("SOA Xov, Horní Ves 04 a Lhotka 02, oddaní", "Horní Ves 04 sn. 3–8 celé; Lhotka 02 sn. 90–95 celé", "Pokorný"),
]
tmp = tempfile.mkdtemp(prefix="pokryti_")
try:
    os.makedirs(os.path.join(tmp, "data"))
    with open(os.path.join(tmp, "data", "research_log.md"), "w", encoding="utf-8") as f:
        f.write("| # | datum | zdroj | rozsah | hledáno | výsledek | citace |\n|---|---|---|---|---|---|---|\n"
                + "".join(f"| {i} | 2026-01-01 | {z} | {r} | {h} | NENALEZENO | |\n" for i, (z, r, h) in enumerate(RADKY, 1)))
    with open(os.path.join(tmp, "data", "svazky.json"), "w", encoding="utf-8") as f:
        json.dump({"xov_lhotka-02": {"svazek": "Lhotka 02, Matrika narozených"}}, f)
    with open(os.path.join(tmp, "data", "mapy_svazku.json"), "w", encoding="utf-8") as f:
        json.dump({"xov_lhotka-02": {"proslo": [{"od": 100, "do": 104, "co": "Novák", "datum": "2026-01-02"}]}}, f)

    def spust(*a):
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", T, *a], capture_output=True, text=True, encoding="utf-8",
                           env=dict(os.environ, RODOKMEN_PROJEKT=tmp))
        assert not r.stderr or r.returncode == 1, r.stderr
        return r.returncode, r.stdout

    _, o = spust("Lhotka 02")
    assert "  celé: 10–20, 90–95\n" in o and "neuvedeno: 21–30, 36–40, 100–104\n" in o, o
    assert "  mezery: 31–35, 41–89, 96–99\n" in o, o          # ověření jednoho zápisu (33) a nečtené rozsahy se nepočítají
    assert "víckrát (počet snímků): 3, nejvíc 2× (18–20)" in o and "Nepřiřazené" not in o, o
    assert spust("xov_lhotka-02")[1] == o                      # id svazku = totéž
    kod, o = spust("Lhotka 02", "25-38")
    assert kod == 1 and "ještě nečteno 31–35\n" in o and "#2" in o and "#3" in o and "#1 " not in o, o
    assert spust("Lhotka 02", "50-60")[0] == 0
    _, o = spust("Lhotka")
    assert "Lhotka 11\n  celé: 5–9, 12–14\n" in o and "Lhotka 13\n" in o and "40–45" in o and "Horní Ves" not in o, o
    assert o.rstrip().endswith("Nepřiřazené řádky deníku (víc knih najednou): #8"), o
    assert "164–188" in spust("Xx I 2")[1]                     # signatura, která není v data/svazky.json
    assert "není žádný rozsah" in spust("Neznámá 99")[1]
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print("Pokrytí: OK")
