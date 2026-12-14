# Co je nového ve skillu rodokmen-podcast

## 0.3.11 – 14. 12. 2026
- Rešerše: posunutý řádek tabulky a náznak pořadím vět mezi častými chybami; citáty z rodinných nahrávek se ověřují druhým přepisem.

## 0.3.10 – 14. 12. 2026
- `pro_autora`: konec minulého dílu se nevypráví znovu, rodina přijde po pár větách dějin, čísla z jiné doby se nepůjčují.
- Krok 7: ověření faktů scénáře novým agentem, i proti původním zdrojům a sousedním dílům.

## 0.3.9 – 14. 12. 2026
- Slavná osoba nemá životopis, jen to, co vysvětluje událost. Příklad končí, jakmile něco dokázal.

## 0.3.8 – 13. 12. 2026
- Náhodná shoda dat do dílu nepatří.
- Seznam odmítnutých věcí se zakládá ze všech dosavadních poslechů řádek po řádku. Výtka je vyřízená, až když věta zmizí ze všech textů.

## 0.3.7 – 13. 12. 2026
- Orientační bod: na začátku části, u nového tématu a u velké události zazní rok a kdo z rodiny tehdy žil. Sumář má tabulku „Kdo z nás tehdy žil“, nový příkaz `podcast.py kotvy` to kontroluje.

## 0.3.6 – 13. 12. 2026
- První poslech má nový úkol „A proč mi to říkáš?“: po každé části vypsat věci, které zazněly bez vysvětlení. Na zkoušku, porovná se s výtkami uživatele.

## 0.3.5 – 13. 12. 2026
- Odmítnuté věci: opravit hned ve všech textech a zapsat do `zakazy.txt`. Nový příkaz `podcast.py zakazy` díl s nimi nepustí dál.

## 0.3.4 – 13. 12. 2026
- Událost se vždy jmenuje celá: „po třicetileté válce“, ne „po válce“. Holé zmínky vypíše `podcast.py zlozvyky`.
- Rok se říká číslem, ne odkazem „ve stejném roce jako …“.
- U částky je v každé části věta o kupní síle (kráva, mzda). Sumář má v oddílu 7 povinný řádek „Kupní síla“, obojí hlídá nástroj.

## 0.3.3 – 13. 12. 2026
Při přepisování se ztrácely věci, které už dřív zazněly a líbily se.
- Krok 5: soupis `co_bylo_drive.md`, každá věc ze starší verze má rozhodnutí. Bez něj `podcast.py sumar` neprojde.
- Krok 7: kontrola souvislostí mezi místy, pány a stavbami; připomínky z poslechu v `poslech_N.md`, před odevzdáním se projdou všechny.

## 0.3.2 – 13. 12. 2026
- Letopočty se nevynechávají: každá událost i zlom v životě hlavní postavy má rok. U každé změny, třeba nového pána, patří věta proč.

## 0.3.1 – 13. 12. 2026
- Vysvětlená událost má mít i roky obratů a říct, co její konec znamenal pro naši zemi. Bez toho autor scénáře musel místo důvodu napsat prázdnou větu.
- Svět se říká obecně: dvě tři velké změny století, bez jmen a drobných příběhů.

## 0.3.0 – 13. 12. 2026
Podle prvního skutečného posluchače: příběhy předků se líbily, kontext doby chyběl.
- Každá velká událost se vysvětluje celá (co, proč, kdo, jak dopadla, co udělala s krajem a s člověkem). Vzor je v `sumar.md`, hlídá ho `podcast.py sumar`.
- Svět zařazuje století odstavcem o velkých věcech, nespojuje se s rodinou.
- Osudy cizích lidí se nevyprávějí, řekne se obecně, jak to v kraji chodilo.
- Letopočet se opakuje na začátku částí a u každé nové osoby. Nic se nenakousne bez vysvětlení.
- U prvního dílu rodu se nejdřív píše a schvaluje jen první část. Poměr vrstev už není cíl.

## 0.2.14 – 13. 12. 2026
- Na začátku se volí rozsah: rychlá ukázka (jeden krátký díl asi za hodinu), jeden díl pořádně, nebo celá řada. Ukázka má vlastní návod
  `reference/ukazka.md`. Odhad času zatím není vyzkoušený.

## 0.2.13 – 13. 12. 2026
- Znělka: na styl a délku se ptáme autora, výchozí je jedna pro celý rodokmen; `slep.py --znelka` vezme vlastní soubor.
- Návod na slepení dílu a nový nástroj `nahravky.py`: pozná stažené nahrávky podle začátku a konce a uloží je pod názvy částí.

## 0.2.12 – 13. 12. 2026
- Život žen a dětí je povinná část každého období, hlídá ji `podcast.py sumar`. Díl může mít až hodinu, když to látka potřebuje.

## 0.2.11 – 13. 12. 2026
- Poučení z tvorby prvního dílu: osm chyb, které se opakují i u údajů se zdrojem, ověřování nálezů oponenta, zvlášť hledat život
  žen a dětí, pevná označení lidí stejného jména, jedna měna v dílu, znovu kontrolovat po každé opravě, zkušební namluvení.

## 0.2.10 – 13. 12. 2026
- Kontrola jazykových zlozvyků scénáře: nový příkaz `podcast.py zlozvyky` a postup v kroku 7.

## 0.2.9 – 13. 12. 2026
- Z prvního poslechu se berou místa, kde se agent ztratil, ne jeho známky. Ty na opravu nereagovaly.

## 0.2.8 – 13. 12. 2026
- Dotazník pro posluchače jako soubor, i pro poslech na cestě, s otázkou na časté „nevíme“.
- `NAVAZAT.md`: kde práce skončila a co dál, ať se dá pokračovat po přerušení.

## 0.2.7 – 13. 12. 2026
- Po prvním poslechu prvního dílu: méně „nevíme“ (počítadlo je hlídá) a jeden příklad odjinud na myšlenku.

## 0.2.6 – 13. 12. 2026
- Měření, jestli se podcast daří (`reference/mereni.md`): počítadlo, první poslech čerstvým agentem a známky posluchačů.
  Výsledky všech dílů a rodů jsou v jedné tabulce (`podcast.py mereni`) a podle nich se mění další díly, nejvýš dvě věci naráz.

## 0.2.5 – 13. 12. 2026
- Měří se poměr rodiny, místa, života lidí, Čech a světa ve scénáři (`podcast.py pomer`). Po poslechu prvního dílu se podle
  naměřených čísel nastaví cíl pro další díly.

## 0.2.4 – 13. 12. 2026
- Doporučení, čím díl namluvit: Google AI Studio, model a hlas, které se osvědčily.

## 0.2.3 – 13. 12. 2026
- Ukotvit vždy, podrobně vysvětlit jen jednou, i přes díly různých rodů. Výklad o archivech je podrobně jen u prvního rodu,
  další rody řeknou, kde našly své předky a proč ne dál, a na podrobnosti odkážou.
- `podcast/REJSTRIK.md` má pevnou podobu a nový příkaz `podcast.py opakovani` podle něj najde místa ke kontrole.

## 0.2.2 – 13. 12. 2026
- První díl řady má povinnou část „Jak jsme předky našli“: nejstarší předek, cesta k němu, prameny, proč se dál nedojde, omyly
  a co by ještě pomohlo. Podklad vzniká v rešerši jako `PRAMENY.md` a kontrola bez ní sumář nepustí.

## 0.2.1 – 13. 12. 2026
- Vrstvy mají různou váhu. Svět je jen pár vět na začátku dílu, Čechy se připomínají v každém období, těžiště je v místě,
  v životě lidí a v rodině.
- Nový povinný řádek období „co to znamenalo pro člověka“: co u lidí na vsi způsobilo nařízení, daň, válka nebo událost v kraji.

## 0.2.0 – 13. 12. 2026
- Podcast vede od velkých dějin k osobním příběhům. Platí to teď pro celý postup: vymezení dílů, rešerši, sumář, pokyny
  autorovi i kontrolu. První verze to měla jen jako radu a sumář sklouzl k samým smlouvám a částkám.
- Díly se vymezují podle osy dějin, hranice se jen doladí podle změny v rodině.
- Nové obrazy doby: pro každé období svět, Čechy, dějiny místa, jak se žilo a most k rodině (příčina, podmínky, nebo souběh).
- Je to povinné: příkaz `podcast.py sumar` nepustí dál sumář, kterému v některém období něco z toho chybí, a oponent hlídá obsah.
- V kořeni řady je tabulka díl → soubor, aby autor scénáře našel správný sumář.

## 0.1.0 – 13. 12. 2026
První zkušební verze. Zkouší se na prvním skutečném rodu, postup se ještě může měnit.

- Z rodokmenu připraví podklad pro rodinný podcast: rešerši, návrh řady dílů a podrobný sumář dílu, ze kterého
  scénář napíše jiný model.
- Rešerši dělá víc pomocníků: hledání, čtení, ověření, spojení a oponent, který text nepsal.
- U každého tvrzení je druh (doložené, dovozené, rodinné vyprávění, obecné dějiny) a zdroj se stranou.
- Nálezy z rešerše se porovnají s rodokmenem a doplní se i do něj, vždy s odkazem na původní text.
- Kontrola hotového scénáře a seznam částí, které je po změně potřeba znovu namluvit.

Zatím nevyzkoušené do konce: kroky od sumáře dál (scénář, jeho kontrola, zvuk, aktualizace).
Potřebuje skill `rodokmen` a založený projekt.
