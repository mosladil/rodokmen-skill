"""README a docs/funkce/: odkazy, kotvy a obrázky existují a každá funkce je v přehledu i popsaná stejně.

Z kořene repozitáře:  python3 -I tests/readme/test_readme.py   (Windows: python -I -X utf8 …)   Nic nestahuje.
"""
import glob, os, re, sys, urllib.parse

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
README = os.path.join(REPO, "README.md")
FUNKCE = sorted(glob.glob(os.path.join(REPO, "docs", "funkce", "*.md")))
chyby = []


def cti(p):
    with open(p, encoding="utf-8") as f:
        return re.sub(r"```.*?```", "", f.read(), flags=re.S)


def kotva(nadpis):   # jako GitHub: malá písmena, bez interpunkce, mezery na pomlčky
    return re.sub(r"[^\w\- ]", "", nadpis.strip().lower()).replace(" ", "-")


def kotvy(p):
    return {kotva(n) for n in re.findall(r"^#+ (.+)$", cti(p), re.M)}


odkazano, obrazky = set(), set()
for p in [README, *FUNKCE]:
    jm = os.path.relpath(p, REPO)
    for cil in re.findall(r"\]\(([^)\s]+)\)", cti(p)) + re.findall(r'<img src="([^"]+)"', cti(p)):
        if re.match(r"https?:", cil):
            continue
        soubor, _, k = urllib.parse.unquote(cil).partition("#")
        kam = os.path.normpath(os.path.join(os.path.dirname(p), soubor)) if soubor else p
        if not os.path.exists(kam):
            chyby.append(f"{jm}: {cil} neexistuje")
        elif k and k not in kotvy(kam):
            chyby.append(f"{jm}: v {os.path.relpath(kam, REPO)} není nadpis #{k}")
        if p == README:
            odkazano.add((kam, k))
        obrazky.add(kam)

for p in FUNKCE:
    jm = os.path.relpath(p, REPO)
    for oddil in re.split(r"^## ", cti(p), flags=re.M)[1:]:
        nazev = oddil.splitlines()[0]
        if (p, kotva(nazev)) not in odkazano:
            chyby.append(f"{jm}: „{nazev}“ chybí v přehledu v README")
        if "- **Potřebuje:**" not in oddil:
            chyby.append(f"{jm}: „{nazev}“ nemá řádek Potřebuje")
for o in glob.glob(os.path.join(REPO, "docs", "fork", "*")):
    if o not in obrazky:
        chyby.append(f"{os.path.relpath(o, REPO)}: obrázek nikde není použitý")

print("\n".join(chyby) or f"OK, {len(odkazano)} odkazů v README, {len(FUNKCE)} skupiny")
sys.exit(bool(chyby))
