"""tools/v_datech.py: osoba, zápis, obec, deník a slova ve všech pádech. Vymyšlené údaje, nic se nestahuje.
Spuštění: python3 -I tests/v_datech/test_v_datech.py"""
import json, os, subprocess, sys, tempfile

TOOL = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "skills", "rodokmen", "tools", "v_datech.py")
with tempfile.TemporaryDirectory() as tmp:
    os.mkdir(os.path.join(tmp, "data"))
    def pis(f, t):
        with open(os.path.join(tmp, "data", f), "w", encoding="utf-8") as s:
            s.write(t if isinstance(t, str) else json.dumps(t, ensure_ascii=False))
    pis("osoby.py", """P = {1: dict(n='Petr Pešek', y='* 1950', st='fam', f=[], r=[]),
 2: dict(n='Karel Pešek', y='1920–1980', st='doc', f=['* 1. 2. 1920 Holice č. 5', 'mlynář'], r=['krest_pesek_1920'], note='Pozn.'),
 4: dict(n='Karel Pešek', y='1890–1950', st='doc', f=[], r=[]), 5: dict(n='Anna Nováková', y='* 1895', st='doc', f=[], r=[])}
SIDE = [dict(k=2, n='Marie Pešková (* 1922)', t='Sestra.', r=['krest_pesek_1920'])]
SAME = {9: 5}
ISSUES = [('Kdy zemřela Anna Nováková', 'Neznáme.')]
""")
    pis("zaznamy.json", [dict(klic="krest_pesek_1920", svazek="hol05", snimek=12, druh="N", datum="1. 2. 1920", nazev="Křest Karla Peška", shrnuti="Holice č. 5", odkaz="https://x/12")])
    pis("prepisy.json", {"krest_pesek_1920": {"orig": "Carolus", "cs": "Karel, syn mlynáře"}})
    pis("svazky.json", {"hol05": dict(archiv="SOA Zámrsk", svazek="Holice 05", url="")})
    pis("mista.json", {"Holice": {"re": "Holic", "lat": 50, "lon": 16}})
    pis("research_log.md", "# Deník\n\n| # | datum | zdroj | rozsah | hledáno | výsledek | citace |\n|---|---|---|---|---|---|---|\n"
        "| 1 | 2026-01-02 | Holice 05 | sn. 1–9 | křest Karla Peška | **nic** \\| ani v rejstříku | – |\n| 1b | 2026-01-03 | Dobruška | sn. 3 | svatba Anny Novákové | nalezeno | – |\n")
    pis("pribeh.md", "## Ve mlýně\nO Karlu Peškovi se vyprávělo.\n")

    def v(*a, kod=0):
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", TOOL, *a], capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, RODOKMEN_PROJEKT=tmp))
        assert r.returncode == kod, (a, r.returncode, r.stdout, r.stderr)
        return r.stdout

    o = v("osoba", "2")
    for t in ("Rodiče: 4 Karel Pešek", "Dítě v linii: 1 Petr", "krest_pesek_1920 (1. 2. 1920)", "Marie Pešková", "stejné jméno mají i: 4 Karel", "ř. 1 (", "pribeh.md › Ve mlýně"):
        assert t in o, (t, o)
    assert "ř. 1b" not in o
    n = v("osoba", "nováková")
    assert "## 5 Anna" in n and "totéž co 9" in n and "ř. 1b" in n and "Kdy zemřela" in n and "Dítě v linii: 4 Karel" in n, n
    assert "Upřesni" not in v("osoba", "Karel Pešek") and v("osoba", "9").startswith("## 5 ")
    z = v("zapis", "pesek")
    assert "SOA Zámrsk" in z and "syn mlynáře" in z and "2 Karel Pešek" in z and "příbuzný k 2" in z, z
    m = v("misto", "holice")
    assert "2 Karel" in m and "krest_pesek_1920" in m and "ř. 1 (" in m and "1b" not in m, m
    assert "**nic** | ani v rejstříku" in v("denik", "1-1")
    h = v("mlynar", "Holice")
    assert "Předci (1)" in h and "Zápisy (1)" in h and "Deník" not in h, h
    assert "Deník (1)" in v("„ani v rejstříku“")
    v("Vídeň", kod=1), v("osoba", "77", kod=1), v("-n", kod=2)
    assert "Celkem 0 stop" in v("navrat")
    hl = "| Kniha nebo adresa | Snímky, rozsah | Koho a co hledáme | Proč to teď nejde | Znovu | Kdo | Deník |\n|---|---|---|---|---|---|---|\n"
    pis("k_navratu.md", "# Stopy\n\n" + hl + "| Lhota 01 | sn. 5 | křest | limit | od 1. 1. 2020 | Claude | 1 |\n| Lhota 02 | ? | svatba | limit | 1. 1. 2999 | Claude | ? |\n"
        "| Lhota 03 | sn. 7 | křest | certifikát | až ho obnoví (prošel 1. 1. 2020) | Claude | – |\n| Lhota 04 | s. 3 | článek | jen v knihovně | kdykoli | uživatel | – |\n")
    nav = v("navrat")
    cas, zbytek = nav.split("Čeká na uživatele (1)")
    assert "zkusit znovu (1)" in cas and "Lhota 01" in cas and "Lhota 04" in zbytek and "Chybí údaj (?) (1)" in zbytek and "Celkem 4 stop, dál čeká 2" in zbytek, nav
    pis("k_navratu.md", hl.replace("Znovu", "Kdy")), v("navrat", kod=1)
    assert "Použití" in v()
print("Hledání v datech: OK")
