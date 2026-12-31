"""tools/konverzace.py: uloží text starých konverzací, ověří ho a smaže je; otevřené, čerstvé a cizí nechá.

Z kořene repozitáře:  python3 -I tests/konverzace/test_konverzace.py   Pracuje jen v dočasné složce.
"""
import json, os, re, subprocess, sys, tarfile, tempfile, time

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NASTROJ = os.path.join(REPO, "skills", "rodokmen", "tools", "konverzace.py")
V = []


def over(co, ok, detail=""):
    V.append(bool(ok))
    print("OK   " if ok else "CHYBA", co, "" if ok else detail)


with tempfile.TemporaryDirectory() as T:
    T = os.path.realpath(T)
    projekt, claude = os.path.join(T, "muj-rod"), os.path.join(T, "claude")
    slozka = os.path.join(claude, "projects", re.sub(r"[^A-Za-z0-9]", "-", projekt))
    for d in (projekt, slozka, os.path.join(claude, "sessions")):
        os.makedirs(d)
    snimek = os.path.join(projekt, "pracovni", "kniha", "001.jpg")
    os.makedirs(os.path.dirname(snimek))
    open(snimek, "wb").write(b"x")
    OBR, FOTKA = "/9j/" + "A" * 5000, "/9j/" + "B" * 5000

    def konverzace(sid, dny=5, cwd=projekt):
        radky = [dict(type="user", timestamp="2026-12-01T10:00:00Z", cwd=cwd, message=dict(content="Kdo byl Jan Novák?")),
                 dict(type="user", message=dict(content=[dict(type="tool_result", content=[dict(type="image", source=dict(data=OBR))])])),
                 dict(type="user", message=dict(content=[dict(type="image", source=dict(data=FOTKA))]))]
        os.makedirs(os.path.join(slozka, sid, "subagents"))
        cesty = [os.path.join(slozka, sid + ".jsonl"), os.path.join(slozka, sid, "subagents", "a.jsonl"), os.path.join(slozka, sid, "kniha.pdf")]
        for p in cesty[:2]:
            open(p, "w", encoding="utf-8").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in radky))
        open(cesty[2], "wb").write(b"%PDF" + bytes(range(256)) * 20)
        for p in cesty:
            os.utime(p, (time.time() - dny * 86400,) * 2)

    def je(sid):
        return os.path.exists(os.path.join(slozka, sid + ".jsonl")) and os.path.isdir(os.path.join(slozka, sid))

    def spust(*a):
        env = {k: v for k, v in os.environ.items() if k != "CLAUDE_CODE_SESSION_ID"}
        r = subprocess.run([sys.executable, "-I", NASTROJ, *a], capture_output=True, text=True, encoding="utf-8",
                           env=dict(env, CLAUDE_CONFIG_DIR=claude, RODOKMEN_PROJEKT=projekt))
        return r.returncode, r.stdout + r.stderr

    konverzace("stara-1"), konverzace("otevrena-1"), konverzace("cerstva-1", 0), konverzace("cizi-1", cwd=os.path.join(T, "muj", "rod"))
    json.dump(dict(sessionId="otevrena-1"), open(os.path.join(claude, "sessions", "1.json"), "w"))
    VSE = ("stara-1", "otevrena-1", "cerstva-1", "cizi-1")

    kod, v = spust("uklid")
    over("bez --proved se nic nemění", kod == 0 and all(map(je, VSE)) and "Jde uklidit: 1," in v, v)
    for a in (["--proved"], ["uklid", "--provést"], ["uklid", "--dny"], ["smaz"]):
        over(f"chybné zadání nic nedělá: {' '.join(a)}", spust(*a)[0] != 0 and all(map(je, VSE)))
    over("--dny 0 čerstvou nevezme", "Jde uklidit: 1," in spust("uklid", "--dny", "0")[1])
    open(os.path.join(claude, "sessions", "2.json"), "w").write("{")
    over("nečitelný seznam otevřených: nic nemaže", spust("uklid", "--proved")[0] != 0 and all(map(je, VSE)))
    os.remove(os.path.join(claude, "sessions", "2.json"))

    kod, v = spust("uklid", "--proved")
    over("stará je smazaná", kod == 0 and not os.path.exists(os.path.join(slozka, "stara-1.jsonl")) and not os.path.exists(os.path.join(slozka, "stara-1")), v)
    over("otevřená, čerstvá a cizí zůstaly", all(map(je, VSE[1:])))
    over("stažené snímky zůstaly", os.path.exists(snimek))
    with tarfile.open(os.path.join(projekt, "pracovni", "konverzace", "2026-12-01_stara-1.tar.gz")) as t:
        obsah = {m.name: t.extractfile(m).read() for m in t}
    text = obsah.get("stara-1.jsonl", b"").decode()
    over("archiv má všechny soubory", sorted(obsah) == ["stara-1.jsonl", "stara-1/kniha.pdf", "stara-1/subagents/a.jsonl"], sorted(obsah))
    over("text zůstal, otevřený obrázek ne, fotka od uživatele ano", "Kdo byl Jan Novák?" in text and OBR not in text and FOTKA in text)
    over("každý řádek je dál platný JSON", all(json.loads(r) for r in text.splitlines()))
    over("jiný soubor je beze změny", obsah.get("stara-1/kniha.pdf") == b"%PDF" + bytes(range(256)) * 20)

    # archiv, který nesedí, smazání zastaví
    ns = {"__name__": "zkouska", "__file__": NASTROJ}
    os.environ.update(CLAUDE_CONFIG_DIR=claude, RODOKMEN_PROJEKT=projekt)
    exec(compile(open(NASTROJ, encoding="utf-8").read(), NASTROJ, "exec"), ns)
    konverzace("stara-2")
    cil = os.path.join(T, "a.tar.gz")
    ns["uloz"]("stara-2", cil)
    over("úplný archiv projde", ns["chyba"]("stara-2", cil) is None)
    open(os.path.join(slozka, "stara-2.jsonl"), "a").write("{}\n")
    over("změněná konverzace neprojde", ns["chyba"]("stara-2", cil))
    open(cil, "r+b").truncate(300)
    over("poškozený archiv neprojde", ns["chyba"]("stara-2", cil))
print(f"{sum(V)}/{len(V)}")
sys.exit(0 if all(V) else 1)
