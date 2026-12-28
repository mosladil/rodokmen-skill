"""Test kontroly „matka ve křtu“ (tools/kontrola.py): vlastní křest osoby jmenuje jinou matku než strom.

Z kořene repozitáře:
  python3 -I tests/kontrola/test_matka.py skills/rodokmen/tools/kontrola.py
"""
import importlib.util, os, sys

spec = importlib.util.spec_from_file_location("kontrola", os.path.abspath(sys.argv[1]))
k = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k)
V = []


def check(nazev, matka, shrnuti, nalez, klic="lhota_krest_jan_novak_1771", otec="Josef Novák", prepis=None, dalsi=None, **osoba):
    P = {2: dict(n="Jan Novák", r=[klic], **osoba), 4: dict(n=otec), 5: dict(n=matka), **(dalsi or {})}
    out = k.jina_matka_ve_krtu(P, [dict(klic=klic, shrnuti=shrnuti)], {klic: prepis} if prepis else {})
    V.append(bool(out) == nalez)
    print(("OK   " if V[-1] else "CHYBA ") + nazev + ("" if V[-1] else f"  {out}"))


check("jiná matka", "Helena Malá", "Jan, syn Josefa Nováka a Anny.", True)
check("stejná matka", "Helena Malá", "Jan, syn Josefa Nováka a Heleny.", False)
check("německé jméno v přepisu", "Kateřina Malá", "Jan, syn Josefa Nováka.", False, prepis=dict(orig="Joseph, Catharina"))
check("Alžběta = Elisabeth", "Alžběta", "Jan, syn Josefa a Elisabeth.", False)
check("příjmení matky se nepočítá", "Anna Marková", "Jan, syn Josefa a Marie.", True)
check("jiný otec: je to zápis o někom jiném", "Helena", "Jan, syn Tomáše a Anny.", False)
check("křest syna stejného jména cituje i manželka", "Helena", "Jan, syn Josefa a Anny.", False,
      dalsi={3: dict(n="Anna", r=["lhota_krest_jan_novak_1771"])})
check("křest jiného dítěte", "Helena", "Matěj, syn Josefa a Anny.", False, klic="lhota_krest_matej_novak_1771")
check("Lenora = Eleonora", "Eleonora", "Jan, syn Josefa a Lenory.", False)
check("Alena = Helena", "Alena", "Jan, syn Josefa a Heleny.", False)
check("zápis matku nejmenuje", "Dorota", "Josef Novák dal pokřtít syna Jana. Matka v zápisu není jmenována.", False)
check("neznámá matka", "matka neuvedena", "Jan, syn Josefa a Anny.", False)
check("odškrtnuto v overeno", "Helena", "Jan, syn Josefa a Anny.", False, overeno={"matka-ve-krtu": "omyl faráře"})
print(f"\n{sum(V)} z {len(V)} správně")
sys.exit(0 if all(V) else 1)
