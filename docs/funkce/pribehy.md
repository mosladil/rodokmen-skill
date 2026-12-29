# Vyprávět rodinnou historii
[← Všechny funkce](../../README.md#co-je-navíc)

Obrázky jsou z ukázkového webu s vymyšlenou rodinou Novákových.

## Příběh a doba vedle sebe
Na stránce osoby je vlevo vyprávění a pod ním fakta, vpravo doba, ve které člověk žil: fotografie nebo kresba v dobovém oblečení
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

## Úvodní stránka z dat
Úvod se skládá z dat při každém sestavení webu. Ukazuje čtyři příběhy a tři zajímavosti, které se střídají, poslední novinky, rody,
mapu okolí domova a nejstaršího známého předka. Ručně se píše jen krátký úvodní text.

![Úvodní stránka s příběhy](../fork/uvod.jpg)

- **Na webu:** první stránka.
- **Řekněte Claudovi:** „Na úvodu chci mít vždycky příběh o mlýnu.“
- **Potřebuje:** nic. Část, pro kterou nejsou data, se neukáže. Na zastaralou větu v úvodním textu upozorní kontrola dat.

## Procházka životem
Život předka krok za krokem: rok, událost, věk, výřez zápisu, co se mezitím dělo ve světě, a mapa, která ukazuje cestu z místa na
místo. Ovládá se tlačítky, šipkami i přejetím prstem.

![Procházka životem Jana Nováka, svatba 1919](../fork/zivot.jpg)

- **Na webu:** tlačítko „Projít životem krok za krokem“ na stránce osoby.
- **Potřebuje:** aspoň tři události s rokem, vznikne z nich sama. Žijící ji nemají.

## Kronika rodu
Události všech rodů na jedné ose od nejstaršího předka po dnešek, i s dobami, které rodina prožila. Při posouvání zůstává nahoře
vidět, kde v čase právě jste. Vybírat jde podle rodu, století a druhu události. Stejnou osu má i stránka osoby, domu a doby.

![Kronika rodu Novákových, 1757–1857](../fork/kronika.jpg)

- **Na webu:** Příběhy → Kronika rodu.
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

- **Na webu:** úvodní stránka a Příběhy → Co je nového.
- **Řekněte Claudovi:** „Přidej na web zprávu o tomhle nálezu.“
- **Potřebuje:** zprávy v `data/novinky.md`. Bez nich stránka v menu není.

## Přehledné menu
Dvacet stránek je ve čtyřech skupinách (Příběhy, Předci, Místa a doby, Prameny) a u každé je napsané, k čemu slouží. Na mobilu se
tytéž skupiny rozbalují pod sebou.

![Menu s rozbalenou skupinou Předci](../fork/menu.jpg)

<img src="../fork/mobil.jpg" alt="Menu a procházka životem na mobilu" width="620">

- **Na webu:** nahoře na každé stránce.
- **Potřebuje:** nic. Stránky, pro které nejsou data, se v menu neukážou.
