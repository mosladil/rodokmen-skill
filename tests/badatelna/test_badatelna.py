"""Test nástroje tools/badatelna.py: podklady před návštěvou archivu a ukládání fotek z chatu. Nic nestahuje, jména jsou vymyšlená.

Z kořene repozitáře:  python3 -I tests/badatelna/test_badatelna.py   Potřebuje ImageMagick.
"""
import os, shutil, subprocess, sys, tempfile

NASTROJ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "skills", "rodokmen", "tools", "badatelna.py")
V = []


def ok(nazev, podminka, detail=""):
    V.append(bool(podminka))
    print(("OK    " if podminka else "CHYBA ") + nazev + ("" if podminka else f"\n    {detail}"))


T = tempfile.mkdtemp()
D, CHAT = os.path.join(T, "data"), os.path.join(T, "chat")
os.makedirs(D), os.makedirs(CHAT)
ENV = {**os.environ, "RODOKMEN_PROJEKT": T}


def spust(*a):
    r = subprocess.run([sys.executable, "-I", NASTROJ, *a], capture_output=True, env=ENV)
    return r.returncode, r.stdout.decode("utf-8") + r.stderr.decode("utf-8")


def zapis(jm, t):
    with open(os.path.join(D, jm), "w", encoding="utf-8") as f:
        f.write(t)


zapis("zadosti.md", """# Žádosti
## Otevřené
| # | Komu | Co | Stav |
|---|---|---|---|
| 1 | SOA Zámrsk | Horní Lhota | knihy jen v badatelně |
| 2 | SOkA Beroun | Zdice | odesláno |
## Uzavřené
| # | Komu | Co | Stav |
|---|---|---|---|
| 3 | SOA Zámrsk | vyřízené | hotovo |
## Podrobnosti
### 1 Lhota
- **Žádáme:** gruntovní knihy
- **Lhůta:** otevřeno v pondělí

### 2 Zdice
- **Poznámka:** nic
### 3 Staré
- **Poznámka:** Zámrsk
""")
zapis("archivni_dotazy.md", "# Prameny\n\n## Novákovi\n- **Mlýn č. 7:** v zámrském archivu\n  pokračování odrážky\n- něco v Praze\n")
zapis("k_navratu.md", "| Kniha | Znovu |\n|---|---|\n| Lhota 3, Zámrsk | kdykoli |\n| Beroun 5 | kdykoli |\n")

k, v = spust("priprava", "Zámrsk")
ok("příprava: žádost i s podrobnostmi, které archiv nejmenují", k == 0 and "Komu: SOA Zámrsk" in v and "otevřeno v pondělí" in v, v)
ok("příprava: ve všech pádech, odrážka celá", "pokračování odrážky" in v and "Lhota 3" in v, v)
ok("příprava: jiné archivy a uzavřené žádosti ne", not any(x in v for x in ("Beroun", "Zdice", "Praze", "vyřízené", "Staré")), v)
ok("příprava: nic nenalezeno = kód 1", spust("priprava", "Třeboň")[0] == 1)

magick = shutil.which("magick") or shutil.which("convert")
if not magick:
    print("ImageMagick chybí, fotky nezkouším")
else:
    def fotka(cesta, rozmer, barva, *volby):
        subprocess.run([magick, "-size", rozmer, f"xc:{barva}", *volby, cesta], check=True)
    A, B = os.path.join(CHAT, "a-image.jpg"), os.path.join(CHAT, "b-image.png")
    fotka(A, "3000x2000", "red", "-orient", "RightTop")
    fotka(B, "800x600", "blue")
    k, v = spust("uloz", "2027-01-11_zamrsk", "Gruntovní kniha | sign. 5", "fol. 47", A, B, "--pozn", "Novák")
    S = os.path.join(T, "pracovni", "badatelna", "2027-01-11_zamrsk")
    ok("fotky z chatu se uloží s knihou a stranou", k == 0 and os.path.exists(os.path.join(S, "001_gruntovni-kniha-sign-5_fol-47.jpg"))
       and len(os.listdir(S)) == 3, v)
    ok("fotka naležato se narovná", "(2000×3000)" in v or "3000×2000" in v and "RightTop" not in v, v)
    ok("zmenšená fotka se ohlásí", v.count("MALÁ") == 1, v)
    ok("podruhé se neukládá", "Už uložená" in spust("uloz", "2027-01-11_zamrsk", "x", "1", A)[1] and len(os.listdir(S)) == 3)
    with open(os.path.join(S, "fotky.md"), encoding="utf-8") as f:
        t = f.read()
    ok("seznam fotek má platné řádky", all(r.count("|") == 8 for r in t.splitlines() if r.startswith("|")) and "Novák" in t, t)
    ok("bez cesty k fotce nic neuloží", spust("uloz", "n", "x", "1")[0] == 2 and not os.path.exists(os.path.join(T, "pracovni", "badatelna", "n")))
    ok("název návštěvy nesmí ven ze složky", spust("uloz", "../../data", "x", "1", A)[0] == 1 and spust("uloz", "..", "x", "1", A)[0] == 1)

shutil.rmtree(T)
print(f"{sum(V)} z {len(V)} v pořádku")
sys.exit(not all(V))
