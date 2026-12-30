# Vyprávět rodinnou historii
[← Všechny funkce](../../README.md#co-je-navíc)

Obrázky jsou z ukázkového webu s vymyšlenou rodinou Novákových.

## Příběh a doba vedle sebe
Na stránce osoby je vlevo vyprávění a pod ním rodina, život a údaje ze zápisů, vpravo doba, ve které člověk žil: fotografie nebo kresba v dobovém oblečení
a co se za jeho života dělo.

![Stránka osoby s příběhem a panelem doby](../fork/osoba.jpg)

- **Na webu:** stránka každého předka.
- **Řekněte Claudovi:** „Napiš vyprávění k Janu Novákovi.“
- **Potřebuje:** vyprávění v `data/vypraveni.md`. Fakta a doba se doplní samy, bez vyprávění stránka ukáže jen je.

## Čtení příběhů za sebou
Příběhy jsou seřazené podle doby, o které vyprávějí. Pod každým je karta dalšího a předchozího, nahoře řádek „Příběh 4 z 8“, ze
kterého se vrátíte na totéž místo v seznamu. Na počítači fungují i šipky ← →.

![Konec příběhu s kartou předchozího a dalšího](../fork/pribehy.jpg)

- **Na webu:** Příběhy, a pak nahoře a dole v každém příběhu.
- **Řekněte Claudovi:** „Doplň k příběhům dobu, ať jdou za sebou.“
- **Potřebuje:** aspoň dva příběhy. Podle doby se řadí, když ji mají v hlavičce (`doba: 1757–1795`), jinak podle rodů.

## Kresby a obrázky v příbězích
Každý příběh má nahoře kresbu ve stejném stylu a v textu dobové obrázky: výřez zápisu, starou mapu, pohlednici. Příběhy jsou krátké,
každý o jedné věci, třeba o mlýně, vojně nebo cestě za moře.

![Rozcestník příběhů s kresbami](../fork/kresby.jpg)

- **Na webu:** Příběhy, a nahoře v každém příběhu.
- **Řekněte Claudovi:** „Rozděl náš dlouhý příběh na kratší a ke každému nakresli obrázek.“
- **Potřebuje:** nic, kresby skládá Claude z hotových dílů. Co příběhu chybí, vypíše kontrola příběhů.

## Rodinné vzorce a výběr zajímavostí
Zajímavosti nejsou dlouhý seznam, ale nejvýš třicet krátkých kousků po tématech. První jsou vzorce, které se v rodině opakují přes
generace: děti před svatbou, brzká ztráta rodiče, druhé svatby, řemeslo. U vzorce jsou vedle sebe lidé, kterých se týká.
Co potkalo různé rodiny, je zvlášť jako „Osudy, které se opakovaly“, aby to nevypadalo jako vlastnost rodu. Drobnosti
zůstávají na stránkách osob.

![Vzorec v rodině s řadou lidí](../fork/vzorce.jpg)

- **Na webu:** Zajímavosti.
- **Řekněte Claudovi:** „Co se v naší rodině opakuje?“ nebo „Udělej ze zajímavostí výběr.“ Chybí-li data: „Kde máme neúplné rodiny?“
- **Potřebuje:** data narození, svateb a úmrtí, čím víc generací, tím líp. Claude u vzorce spočítá, jestli to není jen náhoda.

## Čí je to předek
Kdo zná jen babičky a dědečky, u cizího příjmení tápe. U zajímavostí, příběhů a předků je proto barevný štítek strany rodiny, vztah
k někomu blízkému, předkyně, se kterou se rod přidal k vašemu, a cesta až k vám. U různých rodin má štítek každý zvlášť.

![Štítek strany rodiny a cesta k výchozí osobě](../fork/strana.jpg)

- **Na webu:** Zajímavosti, Příběhy a stránka každého předka.
- **Řekněte Claudovi:** nic, web to spočítá z rodokmenu. Na linie samotné: „Co víme o mužské a ženské linii?“
- **Potřebuje:** nic navíc.

## Odkud víme zajímavosti
Pod zajímavostí se rozbalí výřez přesného místa v zápisu a řádek o tom, co tam stojí. Od zápisu vede odkaz zpět k zajímavosti.

![Výřez zápisu pod zajímavostí](../fork/doklady.jpg)

- **Na webu:** Zajímavosti → Odkud to víme, i na stránce osoby.
- **Řekněte Claudovi:** „Doplň k zajímavostem, odkud to víme.“
- **Potřebuje:** výřezy zápisů a `data/zajimavosti_doklady.json`, obojí připraví Claude.

## Zdroje pod příběhem
Pod každým příběhem je sbalený seznam toho, z čeho vznikl: zápisy z matrik s knihou, snímkem a odkazem do archivu, a vedle nich
literatura nebo vyprávění rodiny.

![Rozbalené zdroje pod příběhem](../fork/zdroje.jpg)

- **Na webu:** „Zdroje“ na konci příběhu.
- **Řekněte Claudovi:** „Doplň k příběhům zdroje.“
- **Potřebuje:** v textu odkaz na zápis, nebo na konci oddílu řádek `Zápisy: klíč, klíč` či `Zdroj: kniha, strana`. Příběh bez zdroje
  vypíše kontrola příběhů, na webu se nic nezmění.

## Úvodní stránka z dat
Úvod se skládá z dat při každém sestavení webu. Vedle krátkého textu o rodině stojí jména předků po otci s roky, od
nejstaršího k dnešku čím dál větší, a každé vede na svůj krok Cesty časem. Pod nimi jsou čtyři příběhy, které se střídají, vějíř
předků s novinkami, rody a mapa okolí domova. Ručně se píše jen úvodní text.

![Úvodní stránka s příběhy a vějířem](../fork/uvod.jpg)

- **Na webu:** první stránka.
- **Řekněte Claudovi:** „Na úvodu chci mít vždycky příběh o mlýnu.“
- **Potřebuje:** nic. Část, pro kterou nejsou data, se neukáže. Na zastaralou větu v úvodním textu upozorní kontrola dat.

## Procházka životem
Život předka krok za krokem: rok, událost, věk, výřez zápisu, co se mezitím dělo ve světě, a mapa, která ukazuje cestu z místa na
místo. Ovládá se tlačítky, šipkami i přejetím prstem.

![Procházka životem Jana Nováka, svatba 1919](../fork/zivot.jpg)

- **Na webu:** tlačítko „Projít životem krok za krokem“ na stránce osoby.
- **Potřebuje:** aspoň tři události s rokem, vznikne z nich sama. Žijící ji nemají.

## Cesta časem
Jdete od sebe do minulosti, rodič za rodičem. U každého předka je velký letopočet, kresba v oblečení doby, obec, začátek jeho
příběhu a co se mezitím dělo v zemi. Kdykoli můžete odbočit do jiné větve.

![Cesta časem, krok s letopočtem a příběhem](../fork/cesta.jpg)

- **Na webu:** Předci → Cesta časem, nebo „Cesta časem až sem“ na stránce předka.
- **Potřebuje:** linii aspoň o čtyřech lidech, vznikne z ní sama. Texty bere z vyprávění u osob.

## Kronika rodu
Události všech rodů na jedné ose od nejstaršího předka po dnešek, i s dobami, které rodina prožila. Při posouvání zůstává nahoře
vidět, kde v čase právě jste. Vybírat jde podle rodu, století a druhu události. Stejnou osu má i stránka osoby, domu a doby.

![Kronika rodu Novákových, 1757–1857](../fork/kronika.jpg)

- **Na webu:** Archiv → Kronika rodu.
- **Řekněte Claudovi:** „Sepiš kroniku rodu.“
- **Potřebuje:** `data/kronika.md`. Dokud je prázdná, stránka v menu není.

## Proměna rodu
Předkové jedné linie vedle sebe, každý v oblečení své doby a s předmětem podle povolání.

![Proměna rodu od roku 1694 do 20. století](../fork/promena.jpg)

- **Na webu:** Předci → Proměna rodu.
- **Potřebuje:** linii aspoň o třech předcích se známou dobou života, vznikne z ní sama.

## Co je nového
Krátké zprávy o posledních nálezech s výřezem zápisu. Kdo se na web vrátí, pozná nové zprávy podle štítku.

![Stránka Co je nového](../fork/novinky.jpg)

- **Na webu:** úvodní stránka a Archiv → Co je nového.
- **Řekněte Claudovi:** „Přidej na web zprávu o tomhle nálezu.“
- **Potřebuje:** zprávy v `data/novinky.md`. Bez nich stránka v menu není.

## Přehledné menu
Příběhy, Zajímavosti, Statistiky a Jména jsou po ruce jedním klepnutím, ostatní stránky ve třech skupinách: Předci, Místa a doby
a Archiv. Různé pohledy na totéž, třeba strom a vějíř, se přepínají tlačítky nahoře na stránce.

![Menu s rozbalenou skupinou Předci](../fork/menu.jpg)

<img src="../fork/mobil.jpg" alt="Menu, procházka životem a stránka osoby na mobilu" width="620">

- **Na webu:** nahoře na každé stránce. Dole je Větší písmo a Vytisknout stránku.
- **Potřebuje:** nic. Stránky, pro které nejsou data, se v menu neukážou.

## Rychlé hledání
Začnete psát a hned vidíte lidi, obce, příběhy a zápisy. Háčky a čárky psát nemusíte.

![Hledání jména Jan Novák](../fork/hledani.jpg)

- **Na webu:** lupa vpravo nahoře, na počítači i klávesa `/`.
- **Potřebuje:** nic.
