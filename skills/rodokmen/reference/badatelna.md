# Osobní návštěva archivu, úřadu nebo knihovny

Uživatel má v badatelně počítač s touto konverzací a mobilem do ní posílá fotky. Čas je tam drahý: odpověď hned,
zápis do dat až potom.

## Před cestou
1. `python3 -I tools/badatelna.py priprava <archiv, město, panství, obce>` vypíše, co tam čeká. Přidej, co chybí u předků
   z toho kraje (`tools/co_najit.py`), a fondy z `tools/narp.py`. Co je online, vyřeš předem sám a do seznamu nedávej.
2. Na oficiálním webu archivu ověř otevírací dobu, zda se objednává místo i archiválie a kolik dní předem, kolik jich
   vydají za den, badatelský list a doklady a pravidla focení. Napiš, odkud a kdy to víš; nezjištěné ať se uživatel zeptá.
3. `pracovni/badatelna/<datum>_<archiv>/seznam.md`: podle pořadí důležitosti archiválie k objednání (fond, signatura
   nebo inventární číslo, roky), u každé koho a co hledáme, kde v ní začít (rejstřík, strana, čp., rok), jak jméno asi
   bude napsané (i německy a latinsky) a co by nález rozhodl. Neznámou signaturu označ „zjistit na místě“.
4. Uživateli dej krátký přehled a text objednávky. Objednává a píše on. Hotové zapiš do Stavu v `data/zadosti.md`.

## V badatelně
Začni otázkou, zda archiv dovolil fotit a předat fotky ke čtení AI. Souhlas provozovatele portálu s matrikami tady neplatí.
Bez svolení k AI fotky neposílat: raď podle toho, co uživatel sám opíše. Odpověď zapiš do `seznam.md`.

Na každou fotku:
1. Podívej se na ni. Obal, štítek nebo titulní list = nová kniha; bez něj se zeptej, co to je.
   Nečitelné, rozmazané, oříznuté → hned „PŘEFOŤ“ a proč. Chat fotky zmenší asi na 2576 px:
   ať fotí vždy jen jednu stranu, ne dvoustranu, a důležitý zápis nebo drobné písmo ještě zblízka.
2. `python3 -I tools/badatelna.py uloz <datum>_<archiv> "<kniha, signatura>" "<strana>" <cesta u zprávy> --pozn "<obsah>"`
   uloží ji do projektu. Každá strana má vlastní příkaz.
3. Podezřelá místa zvětši (`tools/overit.py`), jméno porovnej s daty (`tools/v_datech.py`).
4. Odpověz tak, aby se to dalo přečíst na mobilu:
   > **Fol. 47, ostrá.** Martin Novák ujal čp. 14 roku 1731. Nejspíš náš 344, sedí dům i rok.
   > **Dál:** fol. 48, pak rejstřík pod N.

   Vždy konkrétní další krok: strana, rok, sloupec. Cizí slovo napiš, jak vypadá na stránce, a česky vedle.
   Nejisté čtení řekni jako nejisté, dokud je kniha na stole, jde ověřit další fotkou.

Obsah a rejstřík foť první. Nálezem se může změnit pořadí v seznamu, řekni to. Přepis celé strany až v klidu, ne místo
rady. Po zkrácení kontextu přečti `seznam.md` a `fotky.md` v téže složce.
Před vrácením knihy projdi, co z ní v seznamu zbývá a co je k přefocení.

## Po návštěvě
Originály v mobilu ať uživatel nemaže: zápisy na web ať pošle v plné velikosti souborem (AirDrop, kabel, cloud).
1. Přečti fotky znovu ve zvětšení a zapiš nálezy jako vždy (`SKILL.md` → zápis nálezu). Zápis dostane výřez
   (`tools/vyrez.py`) a místo odkazu archiv, fond, signaturu a stranu.
2. Do deníku i to, co se nenašlo, s rozsahem stran. V `zadosti.md` a `archivni_dotazy.md` uzavři hotové, zbytek dej do
   `k_navratu.md` se stranou, kde pokračovat.
3. Na web fotky archiválií jen podle pravidel archivu, u knih z knihovny jen citace se stranou.
4. Uživateli shrň, co se našlo, co ne a zda má cenu jet znovu.
