# Hledat v pramenech
[← Všechny funkce](../../README.md#co-je-navíc)

Tohle dělá Claude při hledání, na webu se ukážou až výsledky. Shoda jména je vždy jen vodítko, Claude ji ověřuje podle věku, obce
a příbuzných.

## Padlí a pomníky
Pomníky padlých v obci se jmény a nápisem a evidence padlých vojáků rakousko-uherské armády s útvarem, datem a místem smrti.

- **Řekněte Claudovi:** „Je na pomníku v Holicích někdo z naší rodiny?“
- **Potřebuje:** název obce nebo příjmení. Nástroj `valecne_hroby.py`.

## Hroby
Zemřelí z hřbitovních pasportů obcí, hlavně z 20. století, kam online matriky nesahají.

- **Řekněte Claudovi:** „Najdi naše hroby v Holicích.“
- **Potřebuje:** obec, která má pasport zveřejněný na GisOnline.cz, zatím jich je málo. Nástroj `hroby.py`.

## Archivní fondy
Které archivy mají knihy a spisy k obci nebo panství, z jakých let a jestli jsou přístupné. Hodí se před žádostí nebo cestou do
badatelny.

- **Řekněte Claudovi:** „Co k naší vsi leží v archivech?“
- **Potřebuje:** název obce nebo panství. Nástroj `narp.py`.

## Staré listiny
Návod, jak na Monasterium.net najít nejstarší listiny o obci: zástavy, prodeje vsí, výsady, propuštění poddaných.

- **Řekněte Claudovi:** „Je naše ves v listinách na Monasterium.net?“
- **Potřebuje:** obec, která patřila klášteru, u jiných se obvykle nic nenajde. Konkrétní příjmení musíte na webu zadat sami.

## Co ještě najít
Narození, svatby a úmrtí předků, ke kterým chybí zápis. Nahoře jsou ty, u kterých známe rok i obec, pod nimi ty s přibližnými
roky odhadnutými podle rodiny. Kde je po ruce kniha, vede na ni odkaz.

![Seznam chybějících zápisů](../fork/co-najit.jpg)

- **Na webu:** Archiv → Co hledáme → Chybějící zápisy.
- **Řekněte Claudovi:** „Co se dá najít nejsnáz?“ nebo „Co nám chybí u Jana Nováka?“
- **Potřebuje:** nic, vzniká z dat. Zápis, který se najít nedá, Claude odškrtne i s důvodem.

## Co je v knize přečtené
Claude si z deníku hledání vytáhne, které snímky knihy už někdo prošel, jestli celé, nebo jen orientačně, kde jsou mezery a co se
četlo víckrát. Podívá se tam, než začne číst delší úsek, takže se nečte podruhé totéž.

- **Na webu:** není, je to pomůcka při hledání.
- **Řekněte Claudovi:** „Co ještě není přečtené v knize Holice 02?“
- **Potřebuje:** v deníku u hledání knihu a rozsah snímků. Funguje i se starými řádky, u řádků s víc knihami najednou jen někdy.

## Co už víme
Claude si k osobě, obci nebo zápisu vytáhne z dat všechno podstatné: údaje, zápisy, příbuzné, dřívější hledání i zmínky v textech.
Najde jméno v libovolném pádu a upozorní, když ho měl i někdo jiný. Nečte kvůli tomu celé soubory, takže šetří limity.

- **Na webu:** není, na webu hledá lupa v liště.
- **Řekněte Claudovi:** „Co víme o Janu Novákovi?“ nebo „Hledali jsme už něco v Holicích?“
- **Potřebuje:** nic, čte přímo data projektu.

## Knihy bez rejstříku
Claude hledá správný rok půlením, ne snímek po snímku. Ve dvou stech snímcích mu stačí nejvýš asi 8 stažení, potom přečte okolí.

- **Potřebuje:** nic, Claude tak postupuje sám.

## Žádosti archivům a úřadům
Přehled, co se komu poslalo, na co se čeká a co na čem závisí. Claude text připraví, odesíláte ho vy.

- **Na webu:** Archiv → Žádosti, jen když si stránku zapnete.
- **Řekněte Claudovi:** „Připrav žádost matričnímu úřadu.“ nebo „Na co ještě čekáme?“
- **Potřebuje:** `data/zadosti.md`, pro stránku na webu volbu `zadosti_na_webu` ve `web.json`.
