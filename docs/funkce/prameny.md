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

Nahoře je **Co nejdřív potvrdit**: pravděpodobné vazby seřazené podle toho, kolik dalších předků na nich stojí. Kdyby se první z nich
ukázala jako omyl, odpadne největší kus rodokmenu, proto má smysl začít u ní.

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

## Příbuzní rodiče

Měl některý předek rodiče, kteří byli pokrevně příbuzní? V matrice to často napsané není. Claude porovná předky obou rodičů
a vypíše i páry, kde příbuznost zmiňuje jen oddací zápis a společný předek se dá teprve hledat.

- **Řekněte Claudovi:** „Měl některý náš předek příbuzné rodiče?“
- **Potřebuje:** nic navíc, čím víc generací znáte, tím víc jde ověřit.

## Prověrka stromu
Jedna chybná vazba přivede do rodokmenu cizí rod. Claude projde strom od výchozí osoby zpět, u každé vazby dítě–rodič určí, jak je
doložená a co jí odporuje, a slabé ověří v matrikách. Předka odpojí jen s vaším souhlasem.

- **Na webu:** nic, jen se opraví stav a poznámky u předků.
- **Řekněte Claudovi:** „Prověř strom od začátku.“
- **Potřebuje:** pomohou rodné a oddací listy nejbližších generací.

## Stopy k návratu
Archiv zrovna nejede, portál má denní limit, kniha je jen v knihovně. Claude takovou stopu zapíše i s důvodem a s tím, kdy ji
zkusit znovu, a sám se k ní vrátí. Co můžete udělat jen vy, vám připomene.

- **Na webu:** není, je to pomůcka při hledání.
- **Řekněte Claudovi:** „Co teď nejde prověřit?“ nebo „Co čeká na mě?“
- **Potřebuje:** nic, seznam `data/k_navratu.md` vede Claude.

## Knihy bez rejstříku
Claude hledá správný rok půlením, ne snímek po snímku. Ve dvou stech snímcích mu stačí nejvýš asi 8 stažení, potom přečte okolí.

- **Potřebuje:** nic, Claude tak postupuje sám.

## Návštěva archivu
Před cestou Claude ze žádostí a otevřených otázek sestaví, co si objednat, kde v knize začít a kdy mají otevřeno. V badatelně
fotíte stránky mobilem přímo do konverzace. Claude je přečte, porovná s rodokmenem a řekne, co vyfotit dál nebo znovu.

- **Řekněte Claudovi:** „Připrav mi návštěvu archivu v Zámrsku.“ a na místě „Jsem v archivu.“
- **Potřebuje:** počítač s konverzací online, mobil připojený ke stejné konverzaci a svolení archivu fotit a předat fotky ke
  čtení AI. Nástroj `badatelna.py`.

## Žádosti archivům a úřadům
Přehled, co se komu poslalo, na co se čeká a co na čem závisí. Claude text připraví, odesíláte ho vy.

- **Na webu:** Archiv → Žádosti, jen když si stránku zapnete.
- **Řekněte Claudovi:** „Připrav žádost matričnímu úřadu.“ nebo „Na co ještě čekáme?“
- **Potřebuje:** `data/zadosti.md`, pro stránku na webu volbu `zadosti_na_webu` ve `web.json`.

## Místo na disku
Každý obrázek, který si Claude při čtení otevře, zůstane i v záznamu konverzace a po pár týdnech to jsou desítky GB. Claude z těch
starých uloží celý text, ověří ho a teprve pak je smaže. Stažené snímky knih nechává být. Ve smazané konverzaci už nejde pokračovat.

- **Na webu:** není.
- **Řekněte Claudovi:** „Ukliď staré konverzace.“
- **Potřebuje:** Claude Code. Texty jsou v `pracovni/konverzace/`. Nástroj `konverzace.py`.
