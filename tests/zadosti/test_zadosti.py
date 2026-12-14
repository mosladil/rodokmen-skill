"""Testy nástroje skills/rodokmen/tools/zadosti.py: evidence žádostí v data/zadosti.md -> kontrola, přehled, podklad webu.

Na dočasném projektu s data/zadosti.md (tabulky Otevřené / Odloženo / Uzavřené se sloupci Kanál a Čeká na, oddíl
Podrobnosti) ověří: načtení řádků a podrobností, druh žádosti podle sekce a stavu, blokování závislou žádostí a jeho
uvolnění po odpovědi, chyby (dvojí číslo, odkaz na neexistující žádost), upozornění na e-mail, telefon, odeslané
bez odpovědi > 30 dní a dvě otevřené žádosti na tutéž instituci, přehled (poslat hned / čeká na jinou odpověď) a podklad pro web bez e-mailů a s odkazy na osoby
(žijící bez jména). Starý formát tabulky (bez Kanálu a Čeká na) projde. Nic nestahuje, jen standardní knihovna.

Z kořene repozitáře:
  python3 -I tests/zadosti/test_zadosti.py
Na Windows `python -I -X utf8 tests/zadosti/test_zadosti.py`.
"""
import datetime, importlib.util, os, subprocess, sys, tempfile

KOREN = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NASTROJ = os.path.join(KOREN, "skills", "rodokmen", "tools", "zadosti.py")
spec = importlib.util.spec_from_file_location("zadosti", NASTROJ)
Z = importlib.util.module_from_spec(spec)
spec.loader.exec_module(Z)

HLAVA = "| # | Komu | Co | Pro koho | Kanál | Odesláno | Stav | Čeká na | Koncept / podklady |\n|---|---|---|---|---|---|---|---|---|\n"
TEXT = (
    "# Žádosti\n\n<!-- poznámka | # | se nečte -->\n\n## Otevřené\n" + HLAVA +
    "| 1 | Matrika Lhota | křest 1924 | 4, 8 | datová schránka abc123 | | koncept | | pracovni/zadosti/01.md |\n"
    "| 2 | SOkA Beroun | domovské právo | 4 | datová schránka xyz | | koncept | 1 | |\n"
    "| 3 | Obec Lhota | hrob | Jan Novák | e-mail | 1. 1. 2020 | odesláno | | |\n"
    "| 4 | Archiv | rešerše | 8 | pošta | 2. 2. 2020 | čeká na úhradu | | |\n"
    "\n## Odloženo\n" + HLAVA +
    "| 5 | VÚA | vojenské doklady | 2 | datová schránka | | odloženo | 9 | |\n"
    "\n## Uzavřené\n" + HLAVA +
    "| 6 | VÚA | starý dotaz | | | | nahrazeno | | |\n"
    "\n## Podrobnosti\n"
    "### 1 Křest dědečka\n- **Proč:** rozhodne rozpor v datu\n- **Žádáme:** kopii zápisu\n- **Žádáme:** i poznámky na okraji\n"
    "- **Souvisí:** 2\n- **Poznámka:** matrika@lhota.cz odpoví do 30 dnů\n"
    "### 6\n- **Nahrazeno:** 5\n"
)


def zapis(slozka, text):
    os.makedirs(os.path.join(slozka, "data"), exist_ok=True)
    cesta = os.path.join(slozka, "data", "zadosti.md")
    open(cesta, "w", encoding="utf-8").write(text)
    return cesta


def main():
    chyby = []

    def ok(podminka, popis):
        if not podminka:
            chyby.append(popis)

    with tempfile.TemporaryDirectory() as tmp:
        cesta = zapis(tmp, TEXT)
        zz, ch = Z.nacti(cesta)
        by = {z["id"]: z for z in zz}
        ok([z["id"] for z in zz] == ["1", "2", "3", "4", "5", "6"], f"čísla žádostí: {[z['id'] for z in zz]}")
        ok(not [c for c in ch if "9" not in c], f"nečekané chyby: {ch}")
        ok(any("neexistující žádost 9" in c for c in ch), "chybí chyba na odkaz 9")
        ok(by["1"]["kanal"] == "datová schránka abc123", "kanál")
        ok(by["1"]["zadame"] == ["kopii zápisu", "i poznámky na okraji"], f"žádáme: {by['1'].get('zadame')}")
        ok(by["1"]["proc"] == "rozhodne rozpor v datu" and by["1"]["souvisi"] == ["2"], "podrobnosti 1")
        ok(by["1"]["nazev"] == "Křest dědečka", "název z podrobností")
        ok(by["6"]["nahrazeno"] == "5", "nahrazeno")
        druhy = {k: v["druh"] for k, v in by.items()}
        ok(druhy == {"1": "koncept", "2": "koncept", "3": "odeslano", "4": "krok", "5": "odlozeno", "6": "uzavrena"},
           f"druhy: {druhy}")
        ok(by["2"]["blokuje"] == ["1"] and by["1"]["blokuje"] == [], "blokování 2 na 1")
        p = Z.prehled(zz)
        ok("POSLAT HNED (nic neblokuje) (1)" in p and "ČEKÁ NA ODPOVĚĎ JINÉ ŽÁDOSTI (1)" in p, f"přehled:\n{p}")

        # po odpovědi na 1 se 2 uvolní
        zapis(tmp, TEXT.replace("| datová schránka abc123 | | koncept |", "| datová schránka abc123 | 3. 3. 2020 | odpověď – zpracovat |"))
        zz2, _ = Z.nacti(cesta)
        ok({z["id"]: z for z in zz2}["2"]["blokuje"] == [], "po odpovědi na 1 se 2 neuvolnila")

        # dvojí číslo, upozornění
        zapis(tmp, TEXT.replace("| 4 | Archiv", "| 3 | Archiv"))
        _, ch3, up = Z.kontrola(cesta, dnes=datetime.date(2020, 3, 1))
        ok(any("dvakrát" in c for c in ch3), "dvojí číslo nehlášeno")
        ok(any("e-mailová adresa" in u for u in up), "e-mail nehlášen")
        ok(any("žádost 3" in u and "připomenout" in u for u in up), f"připomínka 30 dní: {up}")
        # dvě otevřené žádosti na tutéž instituci: bez vazby upozornit, s „Čeká na“ ne
        dvoji = TEXT.replace("| 3 | Obec Lhota |", "| 3 | Matrika Lhota |")
        zapis(tmp, dvoji)
        _, _, up5 = Z.kontrola(cesta)
        ok(any("dvě otevřené žádosti (1 a 3)" in u for u in up5), f"dvě žádosti na instituci nehlášeny: {up5}")
        zapis(tmp, dvoji.replace("| 1. 1. 2020 | odesláno | |", "| 1. 1. 2020 | odesláno | 1 |"))
        _, _, up6 = Z.kontrola(cesta)
        ok(not any("dvě otevřené" in u for u in up6), f"vazba Čeká na nestačí: {up6}")
        zapis(tmp, TEXT)
        _, _, up7 = Z.kontrola(cesta)
        ok(not any("dvě otevřené" in u for u in up7), "falešné upozornění na dvě žádosti")
        zapis(tmp, TEXT + "\nTelefon 724 111 222\n")
        _, _, up2 = Z.kontrola(cesta)
        ok(any("telefonu" in u for u in up2), "telefon nehlášen")

        # web: bez e-mailů, osoby jako odkazy, žijící bez jména
        zapis(tmp, TEXT)
        web, akt = Z.pro_web(cesta, {4: ("frantisek-1924", "František (1924–2008)"), 8: ("", "žijící osoba")})
        w = {x["id"]: x for x in web}
        ok("@" not in str(web), "e-mail prošel na web")
        ok("koncept" not in w["1"], "koncept prošel na web")
        ok(w["1"]["osoby"] == [dict(slug="frantisek-1924", name="František (1924–2008)"), dict(slug="", name="žijící osoba")],
           f"osoby: {w['1']['osoby']}")
        ok(w["3"]["osoby"] == [dict(slug="", name="Jan Novák")], "osoba textem")
        ok(len(akt) == 10, "datum aktualizace")

        # starý formát (#87) bez Kanálu a Čeká na
        stary = ("## Otevřené\n| # | Komu | Co | Pro koho | Odesláno | Stav | Koncept / podklady |\n|---|---|---|---|---|---|---|\n"
                 "| 1 | Obec | hrob | Jan | 5. 5. 2020 | odesláno | |\n")
        zapis(tmp, stary)
        zz4, ch4 = Z.nacti(cesta)
        ok(len(zz4) == 1 and not ch4 and zz4[0]["druh"] == "odeslano" and zz4[0]["ceka_na"] == [], "starý formát")

        # příkazová řádka
        zapis(tmp, TEXT)
        env = dict(os.environ, RODOKMEN_PROJEKT=tmp)
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", NASTROJ, "prehled"], env=env, capture_output=True, text=True)
        ok(r.returncode == 0 and "POSLAT HNED" in r.stdout, f"prehled z příkazové řádky: {r.stdout}{r.stderr}")
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", NASTROJ, "kontrola"], env=env, capture_output=True, text=True)
        ok(r.returncode == 1 and "CHYBA" in r.stdout, "kontrola má skončit chybou (odkaz 9)")

    if chyby:
        print("CHYBY:\n  " + "\n  ".join(chyby))
        return 1
    print("test_zadosti: vše v pořádku")
    return 0


if __name__ == "__main__":
    sys.exit(main())
