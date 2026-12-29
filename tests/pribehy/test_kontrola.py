"""pribehy_kontrola.py: datum na začátku odstavce. Spuštění: python3 tests/pribehy/test_kontrola.py"""
import importlib.util, os

p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "skills", "rodokmen", "tools", "pribehy_kontrola.py")
spec = importlib.util.spec_from_file_location("pk", p)
pk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pk)

radky = lambda t: [i for i, _ in pk.data_na_zacatku(t)]
for spatne in ("20. prosince 1943 odletěl.", "3. 5. 1900 se vdala.", "> 7. ledna napsal", "Text\n\n12. Září 1850 zemřel"):
    assert radky(spatne), spatne
for dobre in ("Dne 20. prosince 1943 odletěl.", "1. První bod\n2. Druhý bod", "Narodil se až\n20. prosince 1943 v Brně.", "20 prosince", "3. generace kovářů"):
    assert not radky(dobre), dobre
assert radky("Vdala se\n1. května 1900.") == [2]      # „1.“ začne seznam i uvnitř odstavce
print("Kontrola příběhů: OK")
