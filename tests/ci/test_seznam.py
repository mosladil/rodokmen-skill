"""Každý test z tests/ musí být i v .github/workflows/testy.yml, jinak ho po nahrání nikdo nespustí.
Spuštění: python3 -I tests/ci/test_seznam.py"""
from pathlib import Path

KOREN = Path(__file__).resolve().parents[2]
ci = (KOREN / ".github/workflows/testy.yml").read_text(encoding="utf-8")
ci = " ".join(r for r in ci.splitlines() if r.strip().startswith("zkus ")).split()
testy = [p.relative_to(KOREN).as_posix() for v in ("test_*.py", "test_*.mjs") for p in (KOREN / "tests").rglob(v)]
chybi = sorted(t for t in testy if t not in ci)
assert not chybi, "do testy.yml přidej: " + ", ".join(chybi)
zbyle = sorted(x for x in ci if x.startswith("tests/") and not (KOREN / x).exists())
assert not zbyle, "v testy.yml jsou testy, které neexistují: " + ", ".join(zbyle)
print(f"Testy v CI: OK ({len(testy)})")
