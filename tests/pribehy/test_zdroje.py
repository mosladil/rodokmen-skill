"""zdroje_pribehu.py: zdroje pod příběhem. Spuštění: python3 -I tests/pribehy/test_zdroje.py"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "skills", "rodokmen", "tools"))
from zdroje_pribehu import rozeber

text, z = rozeber("""## Mlynář
Koupil [mlýn](/zdroj/lhota_grunt_1700/) a [znovu](/zdroj/lhota_grunt_1700/#prepis); <a href="/zdroj/lhota_mapa/">mapa</a>, viz [Jan](/osoba/jan-novak-1700/).

Zápisy: lhota_krest_jan_1700, lhota_grunt_1700
Zdroj: Kronika obce Lhota, s. 12

## Syn
Zdrojem obživy byl mlýn.
Prameny: [kniha](https://example.invalid/a)
""")
assert z == [{"zapis": "lhota_grunt_1700"}, {"zapis": "lhota_mapa"}, {"zapis": "lhota_krest_jan_1700"}, {"text": "Kronika obce Lhota, s. 12"},
             {"text": "[kniha](https://example.invalid/a)"}], z      # každý jednou, v pořadí výskytu
assert "Zápisy:" not in text and "Zdroj:" not in text and "Zdrojem obživy byl mlýn." in text and "(/zdroj/lhota_grunt_1700/)" in text
beze = "Text s [osobou](/osoba/jan-novak-1700/).\n"
assert rozeber(beze) == (beze, [])                                  # osoby se za zdroj nepočítají
print("Zdroje příběhů: OK")
