"""Test portafontium.py scitani-rada (týž dům ve všech sčítáních) – offline, get() nahrazen vymyšlenými stránkami.

Z kořene repozitáře:
  python3 -I tests/portafontium/test_scitani_rada.py skills/rodokmen/tools
"""
import contextlib, io, os, sys, tempfile

os.environ["RODOKMEN_PROJEKT"] = tempfile.mkdtemp(prefix="pf_scitani_")   # mezipaměť stránek mimo repozitář
TOOLS = os.path.abspath(sys.argv[1])
sys.path.insert(0, TOOLS)
import portafontium as pf  # noqa: E402

vysledky = []


def check(nazev, ok, detail=""):
    vysledky.append(bool(ok))
    print(f"[{'OK ' if ok else 'CHYBA'}] {nazev}{'' if ok else '  ' + str(detail)[:600]}", flush=True)


ADRESY = []
ID = {"1880": 100, "1900": 300}


def fake_get(url, binary=False):
    ADRESY.append(url)
    for rok, i in ID.items():
        if url.endswith(f"/census/soap-xx/{rok}/dolni-novakov/cp007"):
            soused = f'<a href="/iipimage/{i + 1}/soap-xx_1_census-{rok}-dolni-novakov-cp008_0010"></a>'
            return (f'<div data-iip-path="census/soap-xx/census-{rok}-okres/dolni-novakov/cp007"></div>' + soused
                    + "".join(f'<a href="/iipimage/{i}/soap-xx_1_census-{rok}-dolni-novakov-cp007_00{n}0"></a>'
                              for n in (1, 2, 3)))
    sys.exit(f"Porta fontium: stránka nenalezena (404): {url}")


pf.get = fake_get
check("název obce → část adresy", pf.slug("Dolní Nováková Lhota") == "dolni-novakova-lhota")

out = io.StringIO()
with contextlib.redirect_stdout(out):
    pf.scitani_rada("soap-xx", "Dolní Novákov", "7")
radky = out.getvalue().splitlines()
check("řádek za každý ročník", [r.split(" |")[0] for r in radky] == list(pf.ROKY_SCITANI), radky)
check("1880 najde stránku domu (ne souseda)", "1880 | iipimage/100 | snímků: 3" in out.getvalue(), radky)
check("1900 najde stránku domu", "1900 | iipimage/300" in out.getvalue(), radky)
check("chybějící ročník = „není“", "1890 | není" in radky, radky)
check("adresa s čp. na tři číslice", any(u.endswith("/census/soap-xx/1880/dolni-novakov/cp007") for u in ADRESY), ADRESY)

try:
    with contextlib.redirect_stdout(io.StringIO()):
        pf.scitani_rada("soap-xx", "Horní Novákov", "7")
    check("nenalezený dům skončí chybou", False)
except SystemExit as e:
    check("nenalezený dům skončí chybou s radou", "nenalezen" in str(e), e)

print(f"\n{sum(vysledky)}/{len(vysledky)} v pořádku")
sys.exit(0 if all(vysledky) else 1)
