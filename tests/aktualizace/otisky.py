"""Otisky souborů všech vydaných šablon (skills/rodokmen/otisky_sablon.txt). novy_projekt.py podle nich pozná soubor
ze starší šablony a nehlásí ho jako vlastní úpravu.

Z kořene repozitáře:
  python3 -I tests/aktualizace/otisky.py           zkontroluje, že je zapsaná verze ze souboru VERZE
  python3 -I tests/aktualizace/otisky.py --zapis   při vydání, po poslední změně šablony: doplní současné soubory
  python3 -I tests/aktualizace/otisky.py --zapis --historie   doplní i všechny starší z gitu
"""
import importlib.util, os, subprocess, sys

sys.dont_write_bytecode = True
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SKILL = os.path.join(REPO, "skills", "rodokmen")
SOUBOR = os.path.join(SKILL, "otisky_sablon.txt")
spec = importlib.util.spec_from_file_location("np", os.path.join(SKILL, "tools", "novy_projekt.py"))
np = importlib.util.module_from_spec(spec)
spec.loader.exec_module(np)
WEB, TOOLS = "skills/rodokmen/template/web/", "skills/rodokmen/tools/"


def jmeno(cesta):
    """Cesta v projektu, nebo None, když soubor do projektu nepatří."""
    if cesta.startswith(WEB):
        j = "web/" + cesta[len(WEB):]
        return None if j in np.VZDY_SABLONA or set(j.split("/")) & set(np.SKIP) else j
    j = cesta[len(TOOLS):]
    return "tools/" + j if "/" not in j and j.endswith((".py", ".sh")) and j != "novy_projekt.py" else None


def git(*a, vstup=None):
    return subprocess.run(["git", "-C", REPO, *a], input=vstup, capture_output=True, check=True).stdout


def historie():
    dvojice = set()
    for r in git("-c", "core.quotepath=off", "log", "--format=", "--raw", "--no-abbrev", "--no-renames", "HEAD", "--tags",
                 "--", WEB, TOOLS).decode("utf-8").splitlines():
        meta, cesta = r.split("\t", 1)
        blob = meta.split()[3]
        if jmeno(cesta) and set(blob) != {"0"}:
            dvojice.add((jmeno(cesta), blob))
    for j, blob in sorted(dvojice):
        yield np.otisk(j, git("cat-file", "blob", blob))


def soucasne():
    for koren in (WEB, TOOLS):
        d = os.path.join(REPO, *koren.strip("/").split("/"))
        for rel in np.soubory(d):
            cesta = koren + rel.replace(os.sep, "/")
            if jmeno(cesta) and "/src/data/" not in cesta:
                yield np.otisk(jmeno(cesta), np.cti(os.path.join(d, rel)))


with open(os.path.join(SKILL, "VERZE"), encoding="utf-8") as f:
    verze = f.read().strip()
radky = open(SOUBOR, encoding="utf-8").read().splitlines() if os.path.exists(SOUBOR) else []
posledni = next((r[2:] for r in radky if r.startswith("# ")), "")
if "--zapis" in sys.argv:
    stare = {r for r in radky if r and not r.startswith("#")}
    nove = stare | set(soucasne()) | (set(historie()) if "--historie" in sys.argv else set())
    with open(SOUBOR, "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# {verze}\n" + "".join(o + "\n" for o in sorted(nove)))
    print(f"otisky: {len(nove)}, z toho {len(nove - stare)} nových, verze {verze}")
elif posledni != verze:
    sys.exit(f"CHYBA: otisky_sablon.txt je pro verzi {posledni or '?'}, skill má {verze}. Spusť s --zapis.")
else:
    print(f"otisky: v pořádku ({verze})")
