"""export_web.py: žijící bez povolení mají na webu jen jméno a rok narození. Vymyšlené údaje, nic se nestahuje.
Spuštění: python3 -I tests/web/test_zijici.py"""
import json, os, re, shutil, subprocess, sys, tempfile

TOOLS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "skills", "rodokmen", "tools")
py = lambda *a: subprocess.run([sys.executable, "-I", "-X", "utf8", *a], capture_output=True, text=True, encoding="utf-8")
tmp = tempfile.mkdtemp(prefix="zijici_")
try:
    P = os.path.join(tmp, "p")
    r = py(os.path.join(TOOLS, "novy_projekt.py"), P, "--ukazka", "--bez-hlidace")
    assert r.returncode == 0, r.stderr
    data = lambda f: os.path.join(P, "data", f)
    cti = lambda f: json.load(open(data(f), encoding="utf-8"))
    pis = lambda f, o: open(data(f), "w", encoding="utf-8").write(json.dumps(o, ensure_ascii=False))
    with open(data("osoby.py"), "a", encoding="utf-8") as f:
        f.write("""
P[2]['f'] = ['* 7. 8. 1952 Holice, TAJNE1', 'TAJNE2 bydliště Zahradní 5', '× 5. 6. 1978 Chrudim, Eva Dvořáková TAJNE3']
P[2]['r'] = ['x_krest_zijici', 'x_jen_zijici']
P[4].setdefault('r', []).append('x_krest_zijici')
P[3]['note'] = ''                      # neoznačená, bez úmrtí, narozená 1955
P[3]['f'].append('TAJNE4')
P[6]['f'].append('ZEMRELY zůstane')
SIDE.append({'k': 2, 'n': 'Olga Nováková (* 4. 5. 1960)', 't': 'Sestra, TAJNE5. Žijící – údaje jen základní.', 'r': ['x_jen_zijici']})
P[8]['y'], P[8]['note'] = '1890–1955', 'Podle vyprávění žijící pravnučky STARYPREDEK.'
SIDE.append({'k': 4, 'n': 'Emil Novák (1921–1990)', 't': 'Bratr, podle žijící dcery STARYBRATR.'})
SIDE.append({'k': 4, 'n': 'Karel Novák (1919–1985)', 't': 'Bratr, ZEMRELYBRATR.'})
""")
    with open(data("vypraveni.md"), "a", encoding="utf-8") as f:
        f.write("\n## 2 | Josef Novák\nTAJNE0 vyprávění o žijícím.\n")
    pis("zaznamy.json", cti("zaznamy.json") + [
        {"klic": "x_krest_zijici", "svazek": "", "snimek": 1, "druh": "N", "datum": "7. 8. 1952", "nazev": "Narození TAJNE6", "shrnuti": "TAJNE7"},
        {"klic": "x_jen_zijici", "svazek": "", "snimek": 1, "druh": "J", "datum": "1970", "nazev": "Průkaz TAJNE8", "shrnuti": ""}])
    pis("dokumenty.json", cti("dokumenty.json") + [{"img": "x_dok", "popis": "TAJNE9", "osoby": [2], "portret": [2]}])
    img = os.path.join(P, "web", "public", "img")
    os.makedirs(img, exist_ok=True), os.makedirs(os.path.join(P, "vyrezy"), exist_ok=True)
    for kam in (img, os.path.join(P, "vyrezy")):          # v public/ zůstal obrázek z místního náhledu
        open(os.path.join(kam, "x_dok.jpg"), "wb").write(b"x")

    def export(*volby, **cfg):
        pis("web.json", dict(cti("web.json"), **cfg))
        r = py(os.path.join(P, "tools", "export_web.py"), *volby)
        assert r.returncode == 0, r.stderr
        return r.stdout, open(os.path.join(P, "web", "src", "data", "site.json"), encoding="utf-8").read()

    for volby, cfg in ((("--nasazeni",), {"zijici_lokalne": True}), ((), {"zijici_lokalne": False})):
        out, web = export(*volby, **cfg)
        assert not re.findall(r"TAJNE\d", web), re.findall(r"TAJNE\d", web)
        assert "ZEMRELY zůstane" in web and "ZEMRELYBRATR" in web
        assert "STARYPREDEK" in web and "STARYBRATR" in web   # „žijící“ je tu o někom jiném
        lide = {p["k"]: p for p in json.loads(web)["people"].values()}
        assert lide[2]["name"] == "Josef Novák" and lide[2]["facts"] == ["* 1952"] and lide[2]["father"], lide[2]
        assert lide[2]["side"][-1] == {"name": "Olga Nováková (* 1960)", "text": "Žijící – údaje jen základní.", "records": []}
        assert "Osoba 3 (Eva Dvořáková) nemá úmrtí" in out and "Osoba 2 " not in out, out
        assert not os.path.exists(os.path.join(img, "x_dok.jpg"))
    for volby, cfg in (((), {"zijici_lokalne": True}), (("--nasazeni",), {"zijici_na_webu": True})):
        web = export(*volby, **cfg)[1]
        assert {f"TAJNE{i}" for i in range(10)} <= set(re.findall(r"TAJNE\d", web)), cfg
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print("Žijící na webu: OK")
