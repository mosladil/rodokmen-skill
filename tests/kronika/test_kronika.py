"""Testy nástroje skills/rodokmen/tools/kronika.py: kronika jako časová osa (data/kronika.md).

Ověří: rozpoznání formátu osy vs. starého formátu (po liniích), načtení událostí (datum | rod | titulek, Zápisy:),
řadicí klíč z různých tvarů data, kontrolu pořadí, chybějícího roku a neznámého zápisu, a podklad pro web
(střídání stran, barva rodu, doby jako milníky, odkazy na zápisy). Jen standardní knihovna.

Z kořene repozitáře:
  python3 -I tests/kronika/test_kronika.py
"""
import importlib.util, os, tempfile

KOREN = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
spec = importlib.util.spec_from_file_location("kronika", os.path.join(KOREN, "skills", "rodokmen", "tools", "kronika.py"))
K = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K)

OSA = """# Kronika rodu Nováků

Úvod kroniky.

<!-- komentář | se nečte -->
## asi 1618 | Brokešové | Narodil se Matěj
Matěj se narodil za války.
Zápisy: z_1698

## VII 1698 · Brokešové · Úmrtí
- Zemřel v 80 letech.

## 24. 7. 1690 | Novákové
Přeházené pořadí.
Zápisy: neni_v_datech

## bez roku | Novákové | Chyba
Text.
"""
STARY = "# Kronika\n\n## Novákovi z Lhoty\n\n### Křest\n- text\n"


def main():
    d = tempfile.mkdtemp()
    p = os.path.join(d, "kronika.md")
    open(p, "w", encoding="utf-8").write(OSA)
    assert K.je_osa(OSA) and not K.je_osa(STARY)
    assert K.klic_data("24. 7. 1698") == (1698, 7, 24)
    assert K.klic_data("VII 1698") == (1698, 7, 0)
    assert K.klic_data("asi 1618") == (1618, 0, 0)
    assert K.klic_data("1666–1669") == (1666, 0, 0)
    assert K.klic_data("dnes") == (9999, 0, 0) and K.klic_data("bez roku") is None
    nadpis, uvod, ud = K.nacti(p)
    assert nadpis == "Kronika rodu Nováků" and uvod == "Úvod kroniky."
    assert len(ud) == 4
    assert ud[0]["rod"] == "Brokešové" and ud[0]["titulek"] == "Narodil se Matěj" and ud[0]["zapisy"] == ["z_1698"]
    assert ud[1]["titulek"] == "Úmrtí" and ud[1]["text"] == "- Zemřel v 80 letech."
    assert ud[2]["titulek"] == "" and "komentář" not in ud[0]["text"]
    zpr = K.kontrola(p, {"z_1698"})
    txt = " ".join(z for _, z in zpr)
    assert any(l == "upozornění" and "dřív než předchozí" in z for l, z in zpr), zpr
    assert "neni_v_datech" in txt and "chybí rok" in txt
    web = K.pro_web(p, {"Brokešové": "#123456"},
                    [dict(id="baroko", nazev="Baroko", roky="1600–1700", perex="Doba po válce.")], {"z_1698": "Úmrtí Matěje"})
    assert web.count('class="kr-ud"') == 4 and web.count('class="osa-znak"') == 5   # 4 události a jedna doba, uzly jako na ostatních osách
    assert '<span class="osa-rok">1618</span><span class="osa-znak" title="narození"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#ik-kolebka">' in web and "asi 1618" in web
    assert "--c:#123456" in web and 'href="/doby/baroko/"' in web and web.index("kr-doba") < web.index("kr-ud")
    assert 'data-rod="Brokešové" data-st="17"' in web and 'data-st="dnes"' in web and K.stoleti(1700) == "17" and K.stoleti(9999) == "dnes"
    assert 'data-typ="narozeni"' in web and 'data-typ="umrti"' in web
    assert K.typ_udalosti(dict(titulek='', zapisy=['x']), {'x': 'O'}) == 'snatek' and K.typ_udalosti(dict(titulek='Stěhování')) == 'jine'
    assert '<a href="/zdroj/z_1698/">Úmrtí Matěje</a>' in web and "### Narodil se Matěj" in web
    # příkaz kontrola čte data/zaznamy.json ve tvaru seznamu záznamů s „klic“
    import json, subprocess, sys
    open(os.path.join(d, "zaznamy.json"), "w", encoding="utf-8").write(json.dumps([{"klic": "z_1698"}]))
    out = subprocess.run([sys.executable, "-I", os.path.join(KOREN, "skills", "rodokmen", "tools", "kronika.py"), "kontrola", p],
                         capture_output=True, text=True).stdout
    assert "z_1698" not in out and "neni_v_datech" in out, out
    # změna víry připsaná ke křtu není narození; zápis z téže doby druh určí
    vira = dict(datum='1921', titulek='Novákovi přestupují', zapisy=['lhota_krest_jan_1868'])
    assert K.typ_udalosti(vira, {'lhota_krest_jan_1868': 'N'}) == 'jine'
    assert K.typ_udalosti({**vira, 'datum': 'asi 1868'}, {'lhota_krest_jan_1868': 'N'}) == 'narozeni'
    print("kronika: všechny testy prošly")


if __name__ == "__main__":
    main()
