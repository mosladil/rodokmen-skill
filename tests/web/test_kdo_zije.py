"""Kdo žije nebo by mohl žít: jediné pravidlo v export_web.py (zije), web a ostatní nástroje z něj jen čtou. Vymyšlené údaje.
Spuštění: python3 -I tests/web/test_kdo_zije.py"""
import os
import re
import sys
from pathlib import Path

KOREN = Path(__file__).resolve().parents[2] / "skills" / "rodokmen"
sys.path.insert(0, os.fspath(KOREN / "tools"))
import co_najit  # noqa: E402
import export_web as ew  # noqa: E402

LETOS = 2026
PRIPADY = (   # (čeká se, číslo osoby, y, fakta, poznámka)
    (True, 20, "* 1950", [], ""),
    (True, 20, "", ["* 3. 4. 1950 Lhota"], ""),
    (True, 20, "* 1950–1955", [], ""),                       # nejistý rok narození, ne úmrtí
    (True, 20, "* 1950–", [], ""),                           # pomlčka bez roku není úmrtí
    (True, 20, "", ["pokřtěn 4. 5. 1950 Lhota"], ""),        # narození známe jen ze křtu
    (True, 5, "", [], ""),                                   # rodiče a prarodiče i bez roku
    (True, 20, "1900", [], "Žijící – údaje jen základní."),
    (True, 20, "* 1950", [], "Podle sestry žijící."),
    (True, 20, "", ["* 5. 6. 1950 Lhota", "zemřela první manželka 1980"], ""),   # úmrtí někoho jiného
    (True, 20, "", ["* 5. 6. 1950 Lhota", "zemřel tchán 1990"], ""),
    (True, 20, "* 1950", ["zemřela žena 1980"], ""),
    (True, 20, "* 1950", ["zemřel mu otec 1980"], ""),
    (True, 20, "* 1950", ["* Lhota čp. 1034, 4. 5. 1950"], ""),                  # číslo domu není rok
    (True, 20, "", ["* Lhota č. p. 1034, 4. 5. 1950"], ""),
    (False, 20, "1850–1910", [], "Podle žijící vnučky."),    # o někom jiném
    (False, 20, "1920–1990", [], ""),
    (False, 20, "* 1950", ["† datum neznámé"], ""),
    (False, 20, "* 1950", ["zemřel 1990 Lhota"], ""),
    (False, 20, "* 1900", [], ""),                           # přes 110 let
    (False, 5, "", ["pokřtěn 4. 5. 1850 Lhota"], ""),
    (False, 20, "", [], ""),
)
for cekam, k, y, f, pozn in PRIPADY:
    assert ew.zije(dict(y=y, f=f, note=pozn), k, LETOS) is cekam, (k, y, f, pozn)
    P = {k: dict(n="Jan Novák", y=y, f=f, r=[], st="doc", note=pozn)}
    hledat = {x["k"] for x in co_najit.seznam(P, letos=LETOS)}
    assert not (cekam and hledat), ("žijící nepatří do Co najít", y, f, pozn)
assert co_najit.seznam({20: dict(n="Jan Novák", y="1850–1910", f=[], r=[], st="doc")}, letos=LETOS), "zemřelý bez zápisů v Co najít být má"

# nikde jinde se stáří ani poznámka „Žijící“ znovu neposuzují (rodiny.json má osoby mimo rodokmen, proto rozrod-graf.js;
# zivoty.js pozná skryté žijící i v datech ze starší verze exportu)
for soubor in [*(KOREN / "template/web/src").rglob("*"), KOREN / "tools/co_najit.py", KOREN / "tools/export_domy.py"]:
    if soubor.suffix in (".js", ".ts", ".astro", ".py") and soubor.name not in ("rozrod-graf.js", "zivoty.js"):
        text = soubor.read_text(encoding="utf-8")
        assert not re.search(r"(?:NOW|now|letos)\s*-\s*110|ZIVOT_LET\s*=|/\^?Žijící", text), soubor
print("Kdo žije: OK")
