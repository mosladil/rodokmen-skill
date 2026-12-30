"""export_web.py ohlásí odkaz na příběh, který neexistuje. Spuštění: python3 -I tests/web/test_odkazy_pribehu.py"""
import os, shutil, subprocess, sys, tempfile

TOOLS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "skills", "rodokmen", "tools")
py = lambda *a: subprocess.run([sys.executable, "-I", "-X", "utf8", *a], capture_output=True, text=True, encoding="utf-8")
tmp = tempfile.mkdtemp(prefix="odkazy_")
try:
    P = os.path.join(tmp, "p")
    assert py(os.path.join(TOOLS, "novy_projekt.py"), P, "--ukazka", "--bez-hlidace").returncode == 0
    export = lambda: py(os.path.join(P, "tools", "export_web.py"))
    r = export()
    assert r.returncode == 0 and "nefunkční odkaz" not in r.stdout, r.stdout + r.stderr
    with open(os.path.join(P, "data", "pribeh.md"), "a", encoding="utf-8") as f:
        f.write("\n[a](/pribehy/kucerovi/) [b](/pribehy/novakove/) [c](/pribeh/kucerovi/) [d](/pribehy/nikdo/) [e](https://priklad.cz/pribeh/x/)\n")
    r = export()
    spatne = [x for x in r.stdout.splitlines() if "nefunkční odkaz" in x]
    assert len(spatne) == 2 and "/pribeh/kucerovi/" in spatne[0] and "/pribehy/nikdo/" in spatne[1], r.stdout + r.stderr
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print("Odkazy na příběhy: OK")
