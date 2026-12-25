#!/usr/bin/env python3
"""Co je nového (tools/novinky.py): načtení, pořadí, chyby a přidání. Spuštění: python3 -I tests/novinky/test_novinky.py"""
import json, os, subprocess, sys, tempfile
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[2] / "skills/rodokmen/tools"
sys.path.insert(0, str(TOOLS))
import novinky

out, chyby = novinky.nacti("# Co je nového\n<!-- ## 1. 1. 2020 | v komentáři -->\n## 2. 1. 2026 | Starší\nText.\n\n## 10. 1. 2026 | Novější\nA.\n\nB.\nZápisy: a, b\n\n## 31. 2. 2026 | Špatné datum\nx\n")
assert [n["nadpis"] for n in out] == ["Novější", "Starší"] and out[0]["iso"] == "2026-01-10", out
assert out[0]["zapisy"] == ["a", "b"] and out[0]["text"] == "A.\n\nB." and len(chyby) == 1, (out, chyby)

with tempfile.TemporaryDirectory() as d:
    os.makedirs(f"{d}/data"), os.makedirs(f"{d}/vyrezy")
    Path(f"{d}/data/zaznamy.json").write_text(json.dumps([{"klic": "krest"}, {"klic": "svatba"}]), encoding="utf-8")
    Path(f"{d}/vyrezy/svatba.jpg").write_bytes(b"x")
    def spust(*a):
        return subprocess.run([sys.executable, "-I", str(TOOLS / "novinky.py"), *a], capture_output=True, text=True, env={**os.environ, "RODOKMEN_PROJEKT": d})
    assert spust("pridej", "--nadpis", "První", "--text", "Text.", "--datum", "1. 1. 2026").returncode == 0
    assert spust("pridej", "--nadpis", "Druhá", "--text", "Text.", "--datum", "2. 1. 2026", "--zapisy", "krest,svatba").returncode == 0
    assert spust("pridej", "--nadpis", "Druhá", "--text", "Text.", "--datum", "2. 1. 2026").returncode != 0, "dvakrát totéž"
    assert spust("pridej", "--nadpis", "X", "--text", "Text.", "--zapisy", "neni").returncode != 0, "neznámý zápis"
    r = spust("kontrola")
    assert r.returncode == 0 and "2 novinek" in r.stdout, r.stdout + r.stderr
    n, ch = novinky.pro_web(f"{d}/data/novinky.md", {"krest": False, "svatba": True})
    assert not ch and n[0]["obr"] == "svatba" and n[1]["obr"] is None, (n, ch)
    assert novinky.pro_web(f"{d}/data/neni.md", {}) == ([], [])
print("novinky: vše prošlo")
