"""kontrola.py: zastaralé texty na úvodu webu. Spuštění: python3 tests/uvod/test_kontrola.py"""
import json, os, shutil, subprocess, sys, tempfile

NASTROJ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "skills", "rodokmen", "tools", "kontrola.py")
P = {1: dict(n="Petr Novák", y="1980", st="fam", f=[]), 2: dict(n="Jan Novák", y="1950", st="fam", f=[]),
     4: dict(n="Karel Novák", y="asi 1850 – 1910", st="doc", f=[]), 8: dict(n="Matěj Novotný", y="~1810 – 1880", st="prob", f=[]),
     16: dict(n="Vít Starý", y="† 1790", st="prob", f=[]), 3: dict(n="matka neuvedena", y="", st="unk", f=[])}


def kontrola(web):
    tmp = tempfile.mkdtemp(prefix="kontrola_uvod_")
    try:
        os.makedirs(os.path.join(tmp, "data")), os.makedirs(os.path.join(tmp, "tools"))
        for jmeno, text in (("osoby.py", f"P = {P!r}\n"), ("web.json", json.dumps(web, ensure_ascii=False))):
            with open(os.path.join(tmp, "data", jmeno), "w", encoding="utf-8") as f:
                f.write(text)
        shutil.copy(NASTROJ, os.path.join(tmp, "tools"))
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", os.path.join(tmp, "tools", "kontrola.py")], capture_output=True, text=True, encoding="utf-8")
        assert not r.stderr, r.stderr
        return [x for x in r.stdout.splitlines() if "na úvodu je" in x]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


uvod = lambda *t: {"uvod": {"nadpis": "", "odstavce": list(t)}}
spatne = kontrola(uvod("Byli to kováři. Nejstarší známý předek je Josef Dvořák z Luže."))
assert len(spatne) == 1 and "Matěj Novotný" in spatne[0] and "Karel Novák" in spatne[0], spatne
assert len(kontrola({"zajimavosti_na_uvodu": [{"nadpis": "Nejstarší předek", "text": "Sedlák Josef Dvořák."}]})) == 1
assert len(kontrola(uvod("Známe 260 předků."))) == 1
for dobre in ("Nejstarší předek je Matěj Novotný.", "Nejstarší doložený předek je Karel Novák.", "Známe 4 předků.", "Nejstarší syn zdědil grunt."):
    assert not kontrola(uvod(dobre)), dobre
assert not kontrola({})
print("Kontrola úvodu: OK")
