#!/usr/bin/env python3
"""Menu na mobilu: pravidlo na celou šířku musí být až za obecným `.site-header nav { flex: 1 … }`, jinak ho přebije.
Spuštění: python3 -I tests/web/test_mobil.py"""
import re
from pathlib import Path

SRC = Path(__file__).resolve().parents[2] / "skills/rodokmen/template/web/src"
css = (SRC / "styles/global.css").read_text(encoding="utf-8")
base = (SRC / "layouts/Base.astro").read_text(encoding="utf-8")

obecne = [m.start() for m in re.finditer(r"^\.site-header nav \{[^}]*\bflex: 1\b", css, re.M)]
mobil = [m.start() for m in re.finditer(r"^  \.site-header nav \{[^}]*\bflex: 0 0 100%", css, re.M)]
assert obecne, "chybí obecné pravidlo .site-header nav { flex: 1 }"
assert mobil and mobil[-1] > obecne[-1], "mobilní menu na celou šířku chybí, nebo ho přebíjí obecné pravidlo"
blok = css.rfind("@media", 0, mobil[-1])
assert css[blok:].startswith("@media (max-width: 760px)"), "pravidlo na celou šířku musí platit jen na mobilu"

for co in ("'scroll'", "'Escape'", ".closest('.site-header')", "aria-expanded"):
    assert co in base, f"Base.astro: v obsluze menu chybí {co}"
print("mobil: vše prošlo")
