# Co je nového ve skillu rodokmen-podcast

## 0.3.30 – 30. 12. 2026
- `reference/cestina.md`: odkud co víme, zazní jen jednou.

## 0.3.29 – 28. 12. 2026
- Nový návod `reference/cestina.md`: přirozená a spisovná čeština, kontrola textu před namluvením a výslovnosti v nahrávce.

## 0.3.28 – 22. 12. 2026
- `cely_dil.py rozdel`: část končí za svým posledním slovem, nádech před další částí už nezazní před znělkou.

## 0.3.27 – 21. 12. 2026
- Citát z pamětí a dopisů doslova, i s chybou nebo zvláštností pisatele.

## 0.3.26 – 21. 12. 2026
- Citát se uvádí slovesem, nebo vůbec; bez hodnocení délky, tónu a stylu („shrnul jednou větou“, „suše“, „po svém“). `podcast.py pocty` je hlásí (mez 0).

## 0.3.25 – 18. 12. 2026
- `namluveni.py` přijme i krátký text (oprava jednoho odstavce), dřív ho hlásil jako chybu.

## 0.3.24 – 18. 12. 2026
- Uchovává se jen výsledné MP3, nahrávky WAV nepatří do gitu.

## 0.3.23 – 18. 12. 2026
- `reference/namluveni.md`: Claude namluví celou řadu v AI Studiu sám přes Playwright, bez API klíče.
- `namluveni.py`: skript pro prohlížeč, kontrola letopočtů a počtů v nahrávce, přesné ověření místa, společné přemluvení chybných částí.
- `cely_dil.py` ukládá přepis vedle nahrávky, další kontrola ho nedělá znovu.

## 0.3.22 – 18. 12. 2026
- `slep.py`: znělka se počítá na jednom jádře (vteřiny místo minut na vytíženém počítači).
- `cely_dil.py usek` (přepis úseku s časy) a `cely_dil.py vystrih` (vyříznutí zopakovaného odstavce v tichu).
- Pasti AI Studia: špatný datový tok v hlavičce WAV, zopakované odstavce, výchozí mluvčí po načtení stránky.

## 0.3.21 – 18. 12. 2026
- Namluvení: přímá adresa AI Studia s modelem, mluvčí Algieba a styl Podcast, kontrola nastavení před spuštěním.

## 0.3.20 – 18. 12. 2026
- `podcast.py pocty` počítá do „nevíme“ i „neznáme“, „není jisté“, „nedochovalo se“ a „nikdo nezapsal“.

## 0.3.19 – 18. 12. 2026
- Neznámé osobní rozhodnutí se v dílu nekomentuje („proč se přihlásil, nevíme“, „dětem nikdy neřekl“); jde jako otázka pro rodinu do oddílu 10 sumáře. „Nevíme“ jen u dějinné souvislosti, nejvýš 2–3× za díl.
- Sumář má `tempo` (desetiletí / měsíce). U dílu po měsících se věk říká na začátku a u velkých zlomů, nejvýš 3× za díl.
- Šev mezi částmi: konec části se neopakuje na začátku další; druhá nahrávka dílu začíná nejvýš dvěma větami. Dějinná událost se v dílu vysvětluje jednou. Domácnost („kdo je doma“) jen při změně.
- Díl, který stojí hlavně na vzpomínkách, je vždy vzpomínkový (bez tématu); víc pamětníků se doplňuje.
- Nový druh dílu „o místě“: rodina 2–3× za díl, bez předbíhání („budou tu jednou žít“), `kotvy` u něj nevyžaduje předka v každé části.
- Ženy a děti jen z látky; „nic doloženého“ je platný řádek sumáře.
- Nové kontroly `podcast.py svy` (šev mezi částmi) a `podcast.py pocty` (věk, domácnost, „nevíme“, předbíhání, výklad ve víc částech). `sumar` hlídá druh, tempo a téma vzpomínkového dílu.

## 0.3.18 – 16. 12. 2026
- Nový oddíl pro autora „Řekni to jednou“: každý fakt má v dílu jedno místo, neopakovat ho ani jinými slovy nebo jako důsledek.
- Zmírněna pravidla, která opakování vynucovala: rok, jméno války a „v tom pluku byl náš člověk“ jen při změně, ne v každé části.
- Kontrola scénáře: výpis faktů, které v dílu zazní podruhé.
- Tomáš Garrigue Masaryk vždy i s prostředním jménem (pro hlas „Garik“). „Atentát na Heydricha“, nikdy „útok“, vyznění kladné.

## 0.3.17 – 16. 12. 2026
- `cely_dil.py rozdel`: čísla se při hledání začátků částí vynechávají (hlas je říká slovy, přepis číslicemi), proto dřív selhávalo dělení nahrávek s letopočtem na začátku části. Dělení teď přepíše celou nahrávku a zarovná ji s textem (spolehlivější a asi dvakrát rychlejší), vypíše vynechaná a navíc řečená místa; nový příkaz `over` jen kontroluje. Model běží na všech jádrech, víc nahrávek v jednom spuštění se samo přiřadí k textům a hlásí se text bez nahrávky nebo namluvený dvakrát.
- `cely_dil.py text --deleni 01-06,07-13`: texty k namluvení po částech (`cely_dil_cast1.txt` …).

## 0.3.16 – 16. 12. 2026
- Nový druh dílu: vzpomínkový (`reference/vzpominky.md`). Vyprávěcí, ne věcný: hlavní slovo má pamětník, bez nosného tématu, od nejranějších vzpomínek, tón a příběh zachovat. Rozpor s doklady říct („tak to vyprávěl, podle dokladů možná jinak“), vypravěče neopravovat. Dobová rešerše stejně důkladná. Dějinné hodnocení velmi neutrálně. Před sumářem souhlas uživatele.

 – 15. 12. 2026
- Obecné věci doby se nedokládají počty případů, doklad jen u neobvyklého.
- Převod částky srozumitelný na první poslech: raději přibližný a jednoduchý než přesný a dlouhý.
- Rešerše: Toulky českou minulostí (Český rozhlas Dvojka) jako výchozí bod pro kontext dějin.

## 0.3.14 – 15. 12. 2026
- Sjednocení: „ukotvit větou“ bez povinného odkazu; na díly téže řady volně, na jiný rod střídmě.
- Svět: v sumáři 4–5 věcí do zásoby, v dílu 2–3. Kupní síla bez ceny z té doby: srovnat s částkou ze stejného pramene, nebo vynechat.
- První díl rodu: na začátku se zeptat, jestli nejdřív krátký úvod (rychle), nebo rovnou celý díl. Části 400–700 slov.
- Rejstřík se zapisuje při sumáři s poznámkou „návrh“. Pravidla do skillu jen se souhlasem uživatele.

## 0.3.13 – 15. 12. 2026
- O hledání se v dílu nemluví (co jsme nenašli, co pramen neříká), kromě části „Jak jsme předky našli“.
- Převod vzdálenosti na chůzi střídmě, asi jednou v části; jedno dvě místa jmenovat, výčty vsí obecně.
- Jedno jméno na jednu věc: druhé jméno hned spojit, podobné události odlišit; kontrola scénáře vypíše jména událostí.
- Odkaz na jiný podcast střídmě (nejvýš jeden dva za díl), u jiného rodu raději jiný úhel.
- Závěr dílu: odpověď dvěma třemi větami, bez rekapitulace; hlídá ho i kontrola scénáře.
- Kupní síla jen cenou z téže doby a kraje: tabulka `podcast/CENY.md` v projektu a kontrola převodů ve scénáři.

## 0.3.12 – 15. 12. 2026
- Celý díl jedním namluvením: `tools/cely_dil.py text` spojí části s pauzami `<long pause>`, `cely_dil.py rozdel` najde
  hranice v jedné nahrávce podle odhadu z počtu slov a pauz. Přepisuje jen okna za pauzami, ne celý zvuk; plný přepis
  jen s `--kontrola`.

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
