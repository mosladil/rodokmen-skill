"""export_web.py: přepínač rodokmenů (web.json → rodokmeny). Vymyšlené údaje, nic se nestahuje.
Spuštění: python3 -I tests/web/test_rodokmeny.py"""
import importlib.util, os, tempfile

TOOLS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "skills", "rodokmen", "tools")
spec = importlib.util.spec_from_file_location("export_web", os.path.join(TOOLS, "export_web.py"))
ew = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ew)
A = {"nazev": "Rodokmen Novákových", "popis": "po tatínkovi", "adresa": "https://novakovi.example.cz"}
B = {"nazev": "Rodokmen Dvořákových", "adresa": "https://dvorakovi.example.cz/"}
C = {"nazev": "Rodokmen Malých"}
f = lambda sez, **cfg: [(r["nazev"][9:], r["adresa"], r["tady"]) for r in ew.rodokmeny_pro_web(dict(cfg, rodokmeny=sez))]
# stejný seznam v obou projektech: vlastní web podle názvu i podle domény, nespuštěný se vynechá
assert f([A, B, C], nazev="Rodokmen Novákových") == [("Novákových", "/", True), ("Dvořákových", B["adresa"], False)]
assert f([A, B, C], nazev="Jiný", cloudflare={"domena": "Dvorakovi.example.cz"})[1] == ("Dvořákových", "/", True)
assert f([A, C], nazev="Rodokmen Novákových") == [] and ew.rodokmeny_pro_web({}) == []
for spatne in ("dvorakovi.example.cz", "javascript:alert(1)", "https://a.cz/\"onclick"):
    try:
        f([dict(B, adresa=spatne)], nazev="x")
    except SystemExit:
        continue
    raise AssertionError(spatne)
# avatar: jen obrázek, který ve vyrezy/ opravdu je; jméno s cestou neprojde
with tempfile.TemporaryDirectory() as ew.VYREZY:
    open(os.path.join(ew.VYREZY, "avatar_jan.jpg"), "w").close()
    assert [ew.obrazek_avatar(x) for x in ("avatar_jan", "avatar_jan.jpg", "chybi", "../avatar_jan", None)] == ["avatar_jan", "avatar_jan", "", "", ""]
    assert [r["avatar"] for r in ew.rodokmeny_pro_web({"nazev": A["nazev"], "rodokmeny": [dict(A, avatar="avatar_jan"), B]})] == ["avatar_jan", ""]
print("rodokmeny: vše prošlo")
