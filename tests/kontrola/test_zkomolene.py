"""Test zkomolených polí zápisu (tools/kontrola.py).

Z kořene repozitáře:
  python3 -I tests/kontrola/test_zkomolene.py
"""
import importlib.util, os

cesta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "skills", "rodokmen", "tools", "kontrola.py")
spec = importlib.util.spec_from_file_location("kontrola", cesta)
k = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k)

dobry = dict(datum="12. 3. 1771", nazev="Křest Jana Nováka", shrnuti="Jan, syn Josefa Nováka.")
pocty = lambda **z: tuple(len(x) for x in k.zkomolena_pole({**dobry, **z}))
assert pocty() == (0, 0)
assert pocty(datum="1771") == (0, 0) and pocty(datum="asi 1771–1775") == (0, 0)
assert pocty(datum="1", nazev="K", shrnuti="J") == (3, 0)
assert pocty(nazev=["Křest Jana Nováka"]) == (1, 0)
assert pocty(datum="12. března") == (0, 1)
assert pocty(nazev="") == (0, 0)          # prázdné hlásí „chybí pole“
print("Zkomolené zápisy: OK")
