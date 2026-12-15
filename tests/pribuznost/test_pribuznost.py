"""Testy příbuzenství manželů (skills/rodokmen/tools/pribuznost.py). Umělá data, nic nestahují.

Z kořene repozitáře:  python3 -I tests/pribuznost/test_pribuznost.py skills/rodokmen/tools
"""
import os, subprocess, sys, tempfile

TOOLS = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "skills/rodokmen/tools")
sys.path.insert(0, TOOLS)
from pribuznost import pary  # noqa: E402


def strom(*cisla):
    return {k: {"n": f"Osoba {k}"} for k in cisla}


def test_bez_pribuzenstvi():
    assert pary(strom(*range(1, 16)), {}) == []


def test_bratranci():            # otec otce (4) a otec matky (6) jsou bratři: stejní rodiče 8+9 = 12+13
    assert pary(strom(*range(1, 16)), {12: 8, 13: 9}) == [(1, 2, 3, 2, 2, [8, 9])]


def test_alias_chybi_v_P():      # alias nemusí mít vlastní záznam v P
    P = strom(*range(1, 12), 14, 15)
    assert pary(P, {12: 8, 13: 9}) == [(1, 2, 3, 2, 2, [8, 9])]


def test_nestejne_strany():      # rodiče matky matky (14) = rodiče otce (4)
    assert pary(strom(*range(1, 16), 28, 29), {28: 8, 29: 9}) == [(1, 2, 3, 3, 2, [8, 9])]


def test_mez():
    P = strom(*range(1, 16), 28, 29)
    assert pary(P, {28: 8, 29: 9}, nejvys=2) == []


def test_vlastni_predek():
    for same in ({8: 2}, {8: 9, 9: 8}):
        try:
            pary(strom(*range(1, 16)), same)
        except ValueError:
            continue
        raise AssertionError(same)


def test_prikaz():               # zkouška nezmění data
    with tempfile.TemporaryDirectory() as d:
        os.mkdir(os.path.join(d, "data"))
        s = os.path.join(d, "data", "osoby.py")
        text = f"P = {strom(*range(1, 16))!r}\nSAME = {{12: 8}}\n"
        open(s, "w", encoding="utf-8").write(text)

        def pust(*arg):
            return subprocess.run([sys.executable, "-I", "-X", "utf8", os.path.join(TOOLS, "pribuznost.py"), *arg],
                                  env={**os.environ, "RODOKMEN_PROJEKT": d}, capture_output=True, text=True, encoding="utf-8")
        assert "Osoba 2 (2) × Osoba 3 (3): 2. stupeň, společní předci: Osoba 8 (8)" in pust().stdout
        assert "Osoba 9 (9)" in pust("--pridej", "13=9").stdout
        assert "stupně: 0" in pust("--odeber", "12").stdout
        assert pust("--pridej", "8=2").returncode == 1
        assert open(s, encoding="utf-8").read() == text


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            f()
            print("ok", n)
