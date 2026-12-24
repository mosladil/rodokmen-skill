"""Test tools/naslepo.py: příprava nic neoznačí za zkontrolované, --hotovo až po zprávě kontrolora, audit vynechá jen hotové.

Z kořene repozitáře:
  python3 -I tests/naslepo/test_naslepo.py skills/rodokmen/tools
  (Windows: python -I -X utf8 …)
Postaví dočasný projekt s vymyšlenou rodinou, nástroj pouští ze skillu přes RODOKMEN_PROJEKT. Nic nestahuje.
"""
import json, os, shutil, subprocess, sys, tempfile

TOOL = os.path.join(os.path.abspath(sys.argv[1]), "naslepo.py")
VYSLEDKY = []
# nejmenší hlavička JPEG s rozměry 40 × 20 – nástroj z obrázku čte jen je
JPEG = b"\xff\xd8\xff\xc0\x00\x0b\x08\x00\x14\x00\x28\x01\x01\x11\x00\xff\xd9"


def ma(nazev, ok, detail=""):
    VYSLEDKY.append(bool(ok))
    print(("OK  " if ok else "CHYBA ") + nazev + ("" if ok else f"\n    {detail}"))


tmp = tempfile.mkdtemp(prefix="naslepo_")
try:
    for d in ("data", "vyrezy", "zdroje", "pracovni"):
        os.makedirs(os.path.join(tmp, d))
    klice = ["a_krest", "b_umrti", "c_snatek"]

    def zapis(name, obsah):
        with open(os.path.join(tmp, "data", name), "w", encoding="utf-8") as f:
            f.write(obsah if isinstance(obsah, str) else json.dumps(obsah, ensure_ascii=False))

    zapis("osoby.py", "P = {4: dict(n='Jan Test', r=['a_krest', 'b_umrti']), 5: dict(n='Eva Testová', r=['c_snatek'])}\n")
    zapis("zaznamy.json", [dict(klic=k, druh=d) for k, d in zip(klice, "NZO")])
    zapis("prepisy.json", {"a_krest": {"orig": "Jan"}, "b_umrti": {"orig": "Jan"}, "c_snatek": {"orig": "Eva (?)"}})
    zapis("zvyrazneni.json", {"a_krest": {"boxes": [[0.1, 0.2, 0.9, 0.4]]}})
    for k in klice:
        with open(os.path.join(tmp, "vyrezy", k + ".jpg"), "wb") as f:
            f.write(JPEG)

    def spust(*args):
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", TOOL, *args], cwd=tmp, capture_output=True, text=True,
                           encoding="utf-8", env={**os.environ, "RODOKMEN_PROJEKT": tmp})
        return r.returncode, r.stdout + r.stderr

    def nacti(*cesta):
        with open(os.path.join(tmp, *cesta), encoding="utf-8") as f:
            return f.read()

    evidence = os.path.join(tmp, "data", "zkontrolovano.json")
    s1 = os.path.join("pracovni", "kontrola_1")
    rc, out = spust(s1, "a_krest", "b_umrti")
    seznam = nacti(s1, "naslepo", "seznam.md") if rc == 0 else ""
    ma("příprava přes RODOKMEN_PROJEKT: obrázky, klíč a seznam bez jmen", rc == 0 and json.loads(nacti(s1, "klic.json")) == {
        "001": "a_krest", "002": "b_umrti"} and "| 001 | narození/křest | 0.1,0.2,0.9,0.4 |" in seznam and "a_krest" not in seznam, out)
    ma("příprava nic neoznačí za zkontrolované", not os.path.exists(evidence))
    rc, out = spust(s1, "--hotovo")
    ma("--hotovo bez zprávy kontrolora odmítne", rc != 0 and "zprava.md" in out and not os.path.exists(evidence), out)
    rc, out = spust(os.path.join("pracovni", "kontrola_2"), "--audit", "9")
    ma("nedokončená kontrola neplatí za hotovou, „(?)“ jde první", rc == 0 and list(json.loads(
        nacti("pracovni", "kontrola_2", "klic.json")).values()) == ["c_snatek", "a_krest", "b_umrti"], out)
    os.makedirs(os.path.join(tmp, s1, "kontrolor"))
    with open(os.path.join(tmp, s1, "kontrolor", "zprava.md"), "w", encoding="utf-8") as f:
        f.write("hotovo\n")
    rc, out = spust(s1, "--hotovo")
    ma("--hotovo po zprávě zapíše evidenci", rc == 0 and json.loads(nacti("data", "zkontrolovano.json")) == {
        "a_krest": "kontrola_1", "b_umrti": "kontrola_1"}, out)
    rc, out = spust(os.path.join("pracovni", "kontrola_3"), "--audit", "9")
    ma("audit dokončené vynechá", rc == 0 and list(json.loads(
        nacti("pracovni", "kontrola_3", "klic.json")).values()) == ["c_snatek"], out)
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print(f"\n{sum(VYSLEDKY)}/{len(VYSLEDKY)} v pořádku")
sys.exit(0 if all(VYSLEDKY) else 1)
