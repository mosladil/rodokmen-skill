---
name: rodokmen-podcast
description: Příprava rodinného podcastu z rodokmenu. Projde data projektu, udělá velkou rešerši (závěrečné práce, knihy, archivy, web, Gemini), navrhne řadu dílů, probere ji s uživatelem a napíše velmi podrobný sumář dílu, ze kterého jiný model napíše scénář. Umí i rychlou ukázku: jeden krátký díl asi za hodinu. Na přání scénář sám zadá vhodnému modelu, zkontroluje ho a po změnách v rodokmenu díl aktualizuje. Spuštění „/rodokmen-podcast <rod>“. Spouštěcí fráze: „udělej podcast“, „podcast o rodu“, „sumář podcastu“, „ukázka podcastu“, „aktualizuj podcast“.
---

# Podcast o rodu

Podcast vede **od českých dějin přes místo k osobním příběhům**. Posluchač se dozví, co se dělo v Čechách, co se dělo v místě,
kde rodina žila, jak tam lidé žili a co pro ně nařízení a události doby znamenaly. Rodina je linka, která ho tím provede.
Posluchači jsou příbuzní, kteří mají dějepis ze základní nebo střední školy. Skill k němu připraví **sumář dílu**: podrobný podklad, ze kterého scénář napíše jiný model.

Pracuje se v kořeni projektu rodokmenu (načti skill `rodokmen` kvůli pravidlům dat a šetrnosti k archivům).
`PODCAST_DIR` = složka tohoto skillu („Base directory“). Návody čti, až je potřebuješ:

| Návod | Kdy | Co v něm je |
|---|---|---|
| `reference/ukazka.md` | uživatel chce rychlou ukázku | zkrácený postup na jeden díl asi za hodinu |
| `reference/reserse.md` | kroky 0, 2 a 5 | kde a jak hledat, pomocníci, přenos nálezů do rodokmenu, otázky ke každé události, převody, kola s oponentem |
| `reference/dejepis.md` | kroky 2, 4 a 5 | osa dějin, podle které se vymezí díly a jejich části; co posluchač zná ze školy |
| `reference/sumar.md` | krok 5 | co je sumář, druhy tvrzení, osnova |
| `reference/vzpominky.md` | kroky 4–7 u vzpomínkového dílu | souhlas, co je jinak, sumář a kontrola dílu podle pamětí |
| `reference/cestina.md` | kroky 6, 7 a namluvení | přirozená a spisovná čeština, kontrola textu a výslovnosti |
| `reference/pro_autora.md` | kroky 4, 5 a 6 | jak se má vyprávět, délka částí, odevzdání |

## Zásady
1. **Všechno má zdroj, který jsi stáhl a přečetl.** Shrnutí, odpověď Gemini ani paměť zdroj nejsou. Co zdroj nemá,
   je otevřená otázka.
2. **Od dějin k člověku, s různou vahou vrstev:**

   | Vrstva | Kolik jí je | K čemu je |
   |---|---|---|
   | **Svět** | odstavec na začátku dílu (6–8 vět), kratší při přechodu do nového století | zařadí století: co opravdu velkého se v něm ve světě stalo a jak to spolu souviselo |
   | **Čechy** | každá velká událost 4–6 vět | vysvětlí ji člověku, který ji ze školy zapomněl: co to bylo, proč, kdo proti komu, jak to dopadlo |
   | **Místo a kraj** | podrobně | jak se ta událost dotkla kraje, co se stalo ve vsi a na panství, jak tam život obecně fungoval |
   | **Život člověka a rodina** | podrobně | jak žil, co pro něj událost nebo nařízení znamenaly, co udělal náš předek |

   **Svět je zařazení, ne spojnice.** Řekni obecně, čím bylo století důležité pro Evropu nebo svět (dvě tři velké změny). Ne krále cizí země, jméno ani drobný příběh, který by se musel vysvětlovat, a ne shodu letopočtů nebo věku s předkem. Nehledej mezi
   světem a chalupou souvislost, která tam není.
   **Každá velká událost se vysvětluje, nestačí ji zmínit.** „Byla válka, Valdštejna zavraždili“ posluchači nic neřekne. Totéž platí pro menší
   věci: misionáři, mor, zlý rok, povstání. Vždy kdo, proč, jak to probíhalo a co to udělalo s vesnicí. U „zlého roku“ proč byl zlý a kde všude.
   Nepředpokládej, že to posluchač zná, ani když je to v `dejepis.md` označené A.
   Chybí-li v některém období Čechy, místo, život lidí nebo rodina, sumář ani scénář není hotový a vrací se do rešerše.
   Dvě chyby jsou stejně velké:
   - **samá rodina:** smlouvy, částky a data, ale posluchač neví, v jaké době je a proč se to děje,
   - **samé dějiny:** výklad nebo cizí příběhy, ve kterých se rodina ztratí.
3. **Linkou je jedna rodina.** Jeden rod, jeho přímí předci a jejich nejbližší. Vedlejší rod jen tam, kde se s hlavním potká.
   **Osud jednoho cizího člověka posluchače nezajímá**, ani když je z vedlejší vsi. Co je na něm cenné, řekni obecně: „kdo utekl, uvolnil
   grunt jinému“. Kdo převzal dům po našem předkovi, zazní jen kvůli tomu, co to říká o domě, jeho děti ne. Jak fungoval kraj,
   ves a panství, cizí příběh není a patří do dílu bohatě.
4. **Které místo, určuje rodina.** V každé době se mluví o vsi, kde rodina tehdy žila. Pozdější bydliště se nepředbíhá.
5. **Dovozovat se smí a má**, když to zdroj dokládá pro lidi stejného stavu, místa a doby. Vylož, jak věc fungovala,
   že to předek nejspíš dělal a kdy by nemusel.
6. **Dovozují se skutky a podmínky, ne pocity a pohnutky.** „Na robotu nejspíš chodil“ ano. „Celý rod
   hnala touha po vlastní půdě“ ne: s těmi lidmi nikdo nemluvil a každá generace žila v jiných podmínkách.
   Nehledej jeden smysl, povahu ani osud celého rodu.
7. **U každé události se ptej „proč“ a „jak“** a odpověď hledej sám, nečekej, až se zeptá uživatel.
8. **Ukotvit vždy, podrobně vysvětlit jen jednou.** Platí přes všechny díly i všechny rody, které si rodina může pustit.
   - **Ukotvení jednou větou** patří do každého dílu, kde věc zazní: „našli jsme je v gruntovních knihách, to jsou knihy
     o tom, kdo který dům držel“. Bez něj se posluchač ztratí. To není opakování.
   - **Podrobný výklad** (jaké druhy těch knih byly, kdo je psal, co se v nich najde a co ne) je jen v jednom dílu. Jinde
     stačí ukotvení. U jiného rodu se věc řekne z jiného úhlu (jak dolehla na tuhle ves, jiný doklad). Odkaz na jiný
     podcast jiného rodu střídmě: nejvýš jeden dva za díl, jen kde posluchači opravdu pomůže, a nikdy místo ukotvení.
     Na díly téže řady se smí odkazovat volně, hlavně jako most na konci dílu.
   - **Vysvětlení velké události** (4–6 vět, zásada 2) je ukotvení, ne podrobný výklad. Zazní v každém dílu, kterého se týká, i když už bylo jinde.
     Uvnitř jednoho dílu jen jednou, dál se událost jen jmenuje.
   - Co je kde vyložené, vede `podcast/REJSTRIK.md`. Týká se to pramenů, robotních pravidel, měr, stavů na vsi i dějinných událostí.
9. **Ohled na lidi.** Žijící osoby a jejich soukromí vynech. Bolestné věci zemřelých (nemanželské dítě, rozvod, trest, nemoc)
   řekni věcně, bez hodnocení, a jen když s tím uživatel souhlasí.
10. **Podcast není nikdy hotový.** Všechno ukládej tak, aby šel sumář později doplnit.

## Soubory
| Kde | Co |
|---|---|
| `podcast/<rod>/RADA.md` | řada dílů, rozhodnutí uživatele, stav kroků – **po pádu číst první** |
| `podcast/<rod>/README.md` | tabulka díl → soubor, aby autor scénáře našel správný sumář |
| `podcast/<rod>/reserse/` | paměť rešerše, obsah složky popisuje `reserse.md` |
| `podcast/<rod>/<díl>/sumar.md` | sumář dílu |
| `podcast/<rod>/<díl>/scenar/` | scénář po částech a `poznamky.md` od autora |
| `podcast/<rod>/<díl>/zvuk/` | namluvené části (WAV); pracovní, není v gitu |
| `podcast/<rod>/<díl>/hodnoceni.txt`, `vrstvy.txt` | první poslech, známky posluchačů, značky vrstev |
| `podcast/<rod>/<díl>/kontrola.md`, `dotaznik.md` | nálezy a zadání oprav, otázky pro posluchače |
| `podcast/<rod>/NAVAZAT.md` | stav práce, další kroky a kde co je. Přepiš ho po každém kroku a před koncem práce, ať jde navázat po pádu |
| `podcast/MERENI.csv` | měření všech dílů všech rodů |
| `podcast/REJSTRIK.md` | který díl kterého rodu co vysvětluje podrobně a jaká věta stačí jinde; jeden pro všechny rody |
| `podcast/ZNELKA.md`, `znelka.wav` | jaká znělka platí pro celý rodokmen a odkud je; soubor jen u vlastní znělky |
| `pracovni/podcast/<rod>/zdroje/` | stažené originály; není v gitu ani v záloze |

Všechno o konkrétní rodině patří do jejího projektu, nikdy do tohoto skillu. Prameny, na kterých díl stojí, zkopíruj z `pracovni/` i do `dokumenty/archiv/` podle pravidel projektu.

**Doptávání (kroky 1 a 4):** na nic se neptej naprázdno. Ke každé otázce dej zjištění z dat, možnosti a svoje doporučení.
Vynech, co už víš z dat, z `RADA.md` nebo z úkolů
projektu, a co si můžeš ověřit sám (přihlášení, hotový soubor). Na konci vždy nabídni **„Souhlasím se všemi návrhy, pokračuj.“** Odpovědi zapiš
do `RADA.md`, a to rovnou na správné místo: zastaralé rozhodnutí přepiš, nepřidávej pod něj opravu.

## Krok 0 – Příprava
1. Existuje-li `RADA.md`, přečti ho a pokračuj tam, kde se skončilo.
2. **Nejdřív nech uživatele zvolit rozsah**, ještě před jakoukoli rešerší. Neřekl-li ho sám, dej mu tři možnosti:
   - **Rychlá ukázka** (doporuč, kdo ještě žádný díl neslyšel): jeden krátký díl, asi hodina, hlavně z toho, co v rodokmenu už je.
     Dál postupuj **jen podle `reference/ukazka.md`**.
   - **Jeden díl pořádně:** celý postup, ale rešerše jen pro dobu toho dílu. Krok 4 se zúží na jeho podobu. Několik hodin.
   - **Celá řada:** rešerše pro celý rod, návrh všech dílů. Práce na víc sezení, stahování a čtení závěrečných prací a knih.
3. Udělej inventuru: předci, zdroje, které už máme, dosavadní podcasty.
4. Projdi po generacích, co rodina měla, co získala a co ztratila.
5. Polož generace na osu z `dejepis.md`: kdo prožil kterou velkou událost a kolik mu bylo. Tím vzniknou první hranice dílů
   a seznam otázek „jak tohle dolehlo na jejich ves“.

## Krok 1 – Doptání, kolo první
Rod a větev, představa o dílech, podrobné díly, rodinná vyprávění, citlivé věci.

**Znělka (jingle):** hraje na začátku dílu a jako přechod mezi částmi. Autora se zeptej jednou, u prvního podcastu rodokmenu:
jaký styl (dobová hudba, lidová, klidná, žádná), jaký nástroj, jak dlouhá (doporuč 3–6 vteřin) a jestli má v ruce vlastní nahrávku.
Pak najdi 2–3 ukázky a nech ho vybrat poslechem. Jen volné dílo nebo volná licence, a to **i u nahrávky**, nejen u skladby; autora a licenci zapiš.
- **Výchozí: jedna znělka pro celý rodokmen**, pro všechny díly a všechny rody. Jinou dej, jen když si o ni autor řekne.
- Neřekne-li nic, platí vestavěná v `slep.py`: závěr Menuetu G dur (Petzold, volné dílo) na syntetické cembalo, asi 5 vteřin.
- Vlastní ulož jako `podcast/znelka.wav`. Popis, původ a rozhodnutí patří do `podcast/ZNELKA.md`, oba soubory platí pro všechny rody.

## Krok 2 – Rešerše
Nejdůležitější a nejdelší krok, nezkracuj ho (výjimkou je rychlá ukázka). Dějiny, místo a život té doby se zkoumají stejně důkladně jako rodina. Končí obrazy doby,
časovou osou a listy předků, které prošly oponentem, a nálezy doplněnými do rodokmenu.

## Krok 3 – Knihy k naskenování
Do `NASKENOVAT.md`: kniha, které kapitoly a proč, kde ji mají, kterého dílu se týká. Úkol zapiš i do seznamu úkolů projektu
a řekni ho uživateli, ale **nečekej na něj**. Focení vede skill `rodokmen-badatelna`. Až fotky přijdou, následuje krok 9.

## Krok 4 – Doptání, kolo druhé
Ukaž, co rešerše našla, a navrhni 2–3 podoby řady. U každého dílu: pracovní název, historické období a jeho 3–5 opěrných událostí, předci a roky,
téma, co se v rodině změnilo, nejsilnější příběhy, slabá místa, délka. K doporučené podobě přidej 2–4 úryvky po 5–10 větách, na kterých se domluví tón.

Řada má dva druhy dílů a potřebuje oba:
- **Časové díly** vedou rodinu dějinami. Jeden je zhruba jedno století a asi 40 minut. **Díl vymezují dějiny:** vezmi období
  z `dejepis.md`, které má vlastní ráz (třeba od konce třicetileté války po války Marie Terezie), a přesnou hranici posuň
  k nejbližší změně v rodině. Délka se řídí látkou: hodina je strop, a jen když to látka opravdu potřebuje. Přes hodinu navrhni rozdělení, pod 25 minut spojení nebo další rešerši.
- **Podrobné díly** zůstanou u jedné věci a jdou do hloubky: voják a jeho cesta válkou (výcvik, fronta, bitvy, zajetí, místa,
  návrat), emigrace, dětství podle vzpomínek, jedno místo. Mají vlastní rešerši a sumář stejně důkladné jako časový díl.
  Časový díl z nich řekne jen to hlavní a odkáže na ně.
- **Vzpomínkové díly** stojí na pamětech, deníku nebo nahrávkách a jsou vyprávěcí, ne věcné: hlavní slovo mají
  pamětníci, téma ani otázku nemají. Díl, jehož látku nesou hlavně vzpomínky, je vzpomínkový vždy. Před sumářem se zeptej
  na souhlas a postupuj podle `reference/vzpominky.md`.
- **Díly o místě** vyprávějí kraj ve staletích, kdy v něm rodina ještě nežila nebo není hlavní. Rodina v nich zazní
  dvakrát třikrát (začátek, první opravdový výskyt, konec) a nepředbíhá se.

Každý díl má v sumáři **tempo**: `desetiletí` (skáče po letech a mezi lidmi) nebo `měsíce` (jeden člověk po měsících, vzpomínky).
Podle tempa autor říká věk (`pro_autora.md`).

**Téma** patří dílu, ne celé řadě. Je to věcná otázka na dobu, například „jak těžké bylo tehdy získat dům a jak si
s tím poradila naše rodina“. Vychází z doložených událostí a v dalším díle může být jiné.

**První díl řady musí říct, odkud to všechno víme.** Povinná část o nejstarším předkovi, jen v tomhle jednom dílu řady.
Posluchač se z ní dozví:
- kdo je nejstarší doložený předek, proč zrovna on a jak se k němu došlo, krok za krokem od známých lidí zpátky,
- jaké prameny o rodině jsou (matriky, pozemkové knihy, soupisy, urbáře, rodinné knihy), k čemu je kdo psal, koho zapsaly
  a koho vynechaly, od kterého roku jsou a kde dnes leží,
- proč se staršího předka nejspíš už nedohledá: co začíná pozdě, shořelo, ztratilo se nebo chudé lidi nezapisovalo,
- co je u něj jisté a co domněnka, kde jsme se spletli a jestli ještě existuje něco, co by pomohlo.

**Výklad o archivech samých** (druhy knih, kdo a proč je psal, jak se v nich hledá) zazní podrobně jen u prvního rodu, který
se dělá, asi 4–6 minut. U dalších rodů ta část zůstává, ale kratší, 2–3 minuty: kde jsme našli právě tyhle předky, proč
starší nenajdeme a co je u nich jiné. Každý pramen se jen ukotví jednou větou.

## Krok 5 – Sumář
**Nic nesmí zmizet potichu.** Existuje-li starší verze dílu (scénář, sumář, nahrávka, i z jiného členění řady), projdi ji větu po větě
a do `podcast/<rod>/<díl>/co_bylo_drive.md` zapiš každou věc, která v ní zazněla: o rodině, o době i o kraji. Ke každé napiš „je“, „vráceno“,
„jinam“ nebo „vynechat“ a důvod. Co se vynechává, řekni uživateli. Když starší verze není, napiš to do souboru jednou větou. Totéž udělej
před každým dalším přepsáním: porovnej nový text s posledním, který uživatel slyšel.

Jeden díl = jeden sumář. `python3 -I PODCAST_DIR/tools/podcast.py sumar podcast/<rod>/<díl>` ověří, že každé období má Čechy,
místo, život lidí, ženy a děti, dopad na člověka a rodinu, a že první díl má oddíl „Jak jsme předky našli“; dokud hlásí chybu, sumář nejde dál. Pak projde koly s oponentem. Nakonec projdi `podcast/REJSTRIK.md` (není-li, založ ho z hotových dílů všech rodů)
a vyplň oddíl 9: u každé věci, která v dílu zazní, buď „vyložit podrobně tady“, nebo „jen ukotvit větou“.
Co se vykládá podrobně tady, zapiš do rejstříku hned s poznámkou „návrh“, ať to další díl nepřevezme. Po schválení dílu poznámku smaž.

## Krok 6 – Scénář
**U prvního dílu rodu se zeptej, jak chce uživatel začít.** Doporuč to hlavně tomu, kdo skill zkouší poprvé:
- **Nejdřív jen krátký úvod** (první část dílu): je brzy hotový a uživatel podle něj řekne, jestli mu tón a výklad sedí.
- **Rovnou celý díl:** delší, potřebuje celou rešerši toho dílu.

Zeptej se, kdo ho napíše, a doporuč podle toho, co je k dispozici:
- **Jiný model mimo Claude Code.** Uživatel mu dá jediný soubor `sumar.md`. Řekni mu, jak má výsledek vypadat a kam ho uložit.
- **Pomocník tady.** Agent s modelem silným na text (doporuč `fable`, jinak `opus`). Dostane cestu k `sumar.md`.
  Nic nedohledává.

## Krok 7 – Kontrola scénáře
1. Přečti díl celý a porovnej se sumářem. Tvrzení, které v něm není, najdi ve zdroji a do sumáře doplň, nebo škrtni.
   **Ověření faktů** pak dej agentovi, který text nepsal: větu po větě proti sumáři a u událostí, citátů a údajů o rodině až do výpisku nebo
   původního zdroje. Oponent sumáře to nenahradí, chyby zbývají i po něm. Znovu spočítá věky, odstupy a převody se mzdou a měnou té doby
   a porovná díl se sousedními díly: vzdálenosti, kdo co měl, co už kde zaznělo. Chybu opraví autor ve scénáři i v sumáři.
2. Projdi ho podle `pro_autora.md`. U každé části si odpověz: Ví posluchač, jaká je doba a co se děje v Čechách?
   Umí si představit místo a ví, co se tam tehdy dělo? Dozvěděl se, jak lidé žili a co pro ně události znamenaly? Je řečeno, čím se to dotklo rodiny?
   Část, které některá odpověď chybí, se přepíše. 
   **Vypiš všechny dějinné události, které v dílu zazní, a ke každé najdi větu, která odpovídá na: co to bylo, proč, kdo proti komu, jak to
   dopadlo, co to udělalo s krajem.** Chybí-li odpověď, doplň ji. Agent ani ty to sami nepoznáte, dějiny znáte; proto po jedné a písemně do `kontrola.md`.
   U prvního dílu: ví posluchač, jak jsme nejstaršího předka našli, z jakých pramenů a proč starší nejspíš nebude?
   Dál: je dovozené poznat od doloženého? Je pořád jasné, o kom je řeč, kde a kdy?
   **Jména:** vypiš všechny pojmenované události a pojmy s každým jménem, které pro ně v dílu padne. Dvě jména téže věci musí být
   v textu spojená, dvě podobné události odlišené, nový pojem představený při prvním výskytu.
   **Orientační body:** `podcast.py kotvy podcast/<rod>/<díl>` najde části, které nezačínají rokem a někým z rodiny, a úseky, kde
   to dlouho nezaznělo. Pak projdi každý přechod na jiné téma a každou velkou událost sám: ví posluchač, který je rok a kdo z našich tehdy žil?
   Nezůstalo „a proč?“ bez odpovědi? Nepřipisuje lidem pocity nebo jednu společnou
   pohnutku?
3. **Opakování.** `python3 -I PODCAST_DIR/tools/podcast.py opakovani podcast/<rod>/<díl>` vypíše místa, kde se mluví o věcech
   podrobně vyložených jinde. Ta místa přečti vedle dílu, na který rejstřík ukazuje, a rozhodni:
   - jedna dvě věty, aby posluchač věděl, o čem je řeč → nechat; když chybí, doplnit,
   - druhy, postupy, výjimky a historie, které už jinde zazněly, i jinými slovy → zkrátit na ukotvení,
   - nový případ z téhle rodiny → nechat, ale bez opakovaného výkladu kolem.
   Porovnej i úvody prvních dílů všech rodů.
   **Opakování uvnitř dílu:** přečti díl vcelku, ne po částech, a do `kontrola.md` vypiš každý fakt, který zazní podruhé (místo, věk, pluk,
   svědek, kdo je doma, co rodina ví nebo neví, uniforma, kdo rozhodoval), i jinými slovy nebo jako důsledek. Nech jen výskyt, kde fakt
   působí nejvíc. Druhý smí zůstat, jen když přidá něco nového. Nejvíc se opakuje na začátcích a koncích částí a tam,
   kde děj stojí několik částí na jednom místě.
   `podcast.py svy podcast/<rod>/<díl>` porovná konec každé části se začátkem další a hlásí společná jména, čísla a slova.
   `podcast.py pocty podcast/<rod>/<díl>` spočítá věk, „kdo je doma“, „nevíme“, předbíhání („budou jednou“) a hodnotící
   uvození citátů („shrnul jednou větou“, „suše“, „po svém“; mez 0) za celý díl a mezi částmi vypíše jména, která mají výklad ve víc částech. Co přes mez, přečti a nech jen výskyt, který nese děj.
4. `python3 -I PODCAST_DIR/tools/podcast.py kontrola podcast/<rod>/<díl>` ukáže délku částí a hustotu jmen a letopočtů.
   Jsou to ukazatele, ne zákazy.
   **Závěr:** odpověď na otázku dílu má dvě tři věty a jednu myšlenku. Výčet „zaprvé, zadruhé“, znovu vyjmenované osoby,
   data a víra z posledních minut nebo „nevíme“ = nález.
   **Ceny:** u každého převodu (krávy, mzda, obilí) zkontroluj proti `podcast/CENY.md` rok a místo použité ceny. Cena
   z jiného desetiletí nebo vzdáleného kraje = nález. Částky z různých let se nesrovnávají napřímo bez věty o změně cen.
   **Jazykové zlozvyky:** `podcast.py zlozvyky podcast/<rod>/<díl>` vypíše vycpávková slova, opakované obraty, stejné začátky vět
   věty, kde je válka nebo povstání bez jména nebo odkaz na rok bez letopočtu, a části, kde zní částka bez kupní síly.
   Jméno, rok i kupní sílu (jen cenou z téže doby) doplň, pokud v části ještě nezazněly. Běží-li děj dál ve stejném roce a za stejné války, nech to být.
   Přidej, co jmenoval první poslech. Každý výskyt přečti ve větě: vysvětlivku jednou řekni dvojtečkou, jednou „to je“, jindy
   ji škrtni. Nenahrazuj jedno oblíbené slovo druhým a nech, co se opakuje schválně (jméno, refrén, připomenutí místa).
   Po opravě spusť příkaz znovu, nový zlozvyk často vznikne při odstraňování starého.
5. **Poměr vrstev.** Do `<díl>/vrstvy.txt` dej ke každé části řádek `01_petr: S C M R R Z`, jednu značku na odstavec podle toho,
   o čem hlavně je: `S` svět, `C` Čechy, `M` místo, `Z` život lidí, `R` rodina, `H` hledání předků. Značkuje kontrolor, ne autor.
   `podcast.py pomer podcast/<rod>/<díl>` spočítá podíly slov. Je to orientace, ne cíl:
   podle poměru se nic nepřidává ani neškrtá. Hledání se do něj nepočítá.
6. **První poslech** novým agentem bez sumáře, viz `reference/mereni.md`. Pak `podcast.py mereni podcast/<rod>/<díl>`.
7. **Souvislosti.** Vypiš místa, pány, stavby a předměty, které v dílu zazní, a u každého zkontroluj, jestli je řečeno, jak souvisí s ostatními
   (kostel – farnost – majitel panství – co se v něm dá vidět dodnes). Souvislost, která je v pramenech a v textu chybí, doplň.
8. **Připomínky uživatele** zapisuj při poslechu do `<díl>/poslech_N.md` jako tabulku: co řekl, co se s tím udělalo. Před odevzdáním nové verze
   projdi všechny dosavadní `poslech_*.md`; žádná připomínka se nesmí vrátit podruhé.
   **Co uživatel odmítl, oprav hned ve všech textech**, tedy ve scénáři, v návrzích i v sumáři, ne až při příštím přepisu. Stará věta v sumáři se jinak
   do textu vrátí. Zároveň ji zapiš do `<díl>/zakazy.txt` (řádek `výraz | části, kde smí zaznít, nebo nikde | proč`).
   Seznam zakládej ze všech `poslech_*.md` a odpovědí uživatele od prvního, řádek po řádku, ne jen z poslední zprávy. Do `poslech_N.md` ke každé
   výtce napiš, kde všude je opravená. „Opraví se při přepisu“ není vyřízeno.
   Zakaž jen to, co řekl: „tady to nedává smysl“ neznamená pryč z celého dílu.
   `podcast.py zakazy podcast/<rod>/<díl>` musí projít před každým odevzdáním.
9. Nálezy s návrhem oprav zapiš do `kontrola.md`. Opraví je autor, drobnosti ty. **Po každé opravě porovnej změněné věty se sumářem
   znovu.** Při žádosti o víc obrazu si autor rád přimyslí drobnost, a škrtáním výhrad vznikají falešné jistoty. Pak v `podcast/REJSTRIK.md` doplň, co přibylo, a po schválení dílu smaž u jeho řádků „návrh“.

## Krok 8 – Zvuk
**Uchovává se jen výsledné MP3.** WAV (nahrávky i části `zvuk/`) nikdy do gitu: jedno namluvení řady má gigabajty a z historie se pak těžko
odstraňuje. Před prvním zvukem ověř, že `.gitignore` projektu má řádky `*.wav`, `!animace/**/*.wav` a `!podcast/znelka.wav`
(starší projekty je nemají, doplň je; zvuk k animacím a vlastní znělka v gitu zůstávají). Na disku WAV nech,
dokud se díl může opravovat; až ho uživatel schválí, nabídni jejich smazání.

Uživatel části namluví v převodníku textu na řeč a stáhne nahrávky kamkoli.

**Doporučení: Google AI Studio**, zdarma v prohlížeči po přihlášení účtem Google. Přímá adresa s modelem:
https://aistudio.google.com/generate-speech?model=gemini-3.8-flash-tts. Osvědčil se mluvčí **Algieba** (jeden mluvčí) a Style
**Podcast** (prosinec 2026). Model, mluvčího i styl zkontroluj na stránce před každým spuštěním, jiný styl mění přednes.
**Máš-li Playwright, namluv celou řadu sám podle `reference/namluveni.md`**; uživatel se jen přihlásí. Jinak uživatel části vkládá ručně a stahuje
jako WAV. Přes API klíč je totéž placené. Modely, hlasy i limity se mění: před prací ověř, co je právě k dispozici, a nech
uživatele poslechnout minutu na zkoušku. Celý rod nechej jedním hlasem i modelem, jinak je přechod mezi částmi slyšet.

První část nechej namluvit zkusmo, hned jak je zkontrolovaná. Ukáže tón, tempo a jména, která hlas komolí, dřív než je hotový celek.

**Celý díl najednou** je pro uživatele bez API klíče nejméně klikání. `python3 -I PODCAST_DIR/tools/cely_dil.py text podcast/<rod>/<díl>`
spojí části do `<díl>/cely_dil.txt` a mezi ně dá pauzu `<long pause>` (značka modelu 3.8; starší modely 3.x mají `[long pause]`,
ověř v dokumentaci). Dvě značky hned za sebou nedávej. Uživatel vloží celý soubor naráz a stáhne jeden WAV.
Díl o víc částech poslechu: `… text podcast/<rod>/<díl> --deleni 01-06,07-13` udělá `cely_dil_cast1.txt`, `cely_dil_cast2.txt` …,
každý se namluví zvlášť.

**Pozor při práci v prohlížeči:** po načtení stránky má AI Studio jiného mluvčího a žádný styl. Nastav je a stránku mezi díly
neobnovuj, jen vyměň text. Po chybě (kvóta) zůstává ke stažení předchozí nahrávka, proto ověř, že se změnila její délka.

### Slepení dílu
Má to být rychlé, celý přepis nedělej. Zeptej se jen, kam uživatel nahrávky stáhl; na jménech souborů a pořadí nezáleží.
0. **Je-li celý díl v jedné nahrávce:** `python PODCAST_DIR/tools/cely_dil.py rozdel podcast/<rod>/<díl> <model> <nahrávka.wav>…`
   přepíše celou nahrávku (asi desetinu její délky), zarovná ji s textem a řeže v pauze před první větou každé části.
   Každá část končí v první pauze po svém posledním slově: nádech, kterým hlas začíná další větu, by jinak zazněl
   před znělkou. Nádechy uvnitř části zůstávají, jsou přirozené.
   Části uloží do `zvuk/` v původní kvalitě a vypíše místa, kde hlas něco vynechal, přidal nebo řekl jinak (ta ať uživatel
   poslechne). Víc nahrávek (`cely_dil_cast1.txt` …) dej najednou: každou přiřadí podle začátku k jejímu textu a ohlásí text
   bez nahrávky nebo namluvený dvakrát. Čísla se při porovnání vynechávají: hlas je říká slovy, přepis číslicemi, a části
   skoro vždy začínají letopočtem; kvůli tomu dřívější hledání začátků selhávalo. Krátký přepis občas „vymyslí“ text
   (titulky, opakované slovo), proto rozhoduje zarovnání celku. `over` jen zkontroluje, nic neřeže.
   Pak pokračuj krokem 2.
   **Hlas občas zopakuje celý odstavec.** Kontrola to ukáže jako „NAVÍC“ a o kus dál „VYNECHÁNO“, i když nic nechybí. Přečti
   obě místa (`cely_dil.py usek <model> <nahrávka> <od> <do>`), druhé znění vyřízni (`cely_dil.py vystrih <nahrávka> <nová> <od> <do>`),
   šev znovu přečti a teprve pak rozděluj. Přemlouvat není potřeba. Opravdu vynechaný text se přemluvit musí.
   **WAV z AI Studia má v hlavičce dvojnásobný datový tok.** `ffmpeg -ss` před `-i` proto skočí na špatné místo. Dávej `-ss` až za `-i`,
   nebo použij nástroje výše; celé čtení souboru a řezání tím netrpí.
1. `python PODCAST_DIR/tools/nahravky.py podcast/<rod>/<díl> <model> <nahrávky…>` přepíše prvních a posledních deset vteřin každé nahrávky,
   pozná podle nich část, vynechá stejné soubory a uloží je jako `zvuk/<název části>.wav`. Když něco chybí, nesedí nebo je
   část namluvená dvakrát různě, neuloží nic a vypíše proč. Přepisy přelétni očima: utržený konec řekni uživateli.
   Potřebuje `faster-whisper` a `ffmpeg`; `<model>` je název (`large-v3-turbo`) nebo složka už staženého modelu. Kde je na
   tomto počítači, patří do poznámek projektu, ne sem.
2. `python3 -I PODCAST_DIR/tools/podcast.py namluveno podcast/<rod>/<díl>` zapamatuje texty, ke kterým je zvuk hotový.
3. `python3 -I PODCAST_DIR/tools/slep.py podcast/<rod>/<díl>/<název>.mp3 podcast/<rod>/<díl>/zvuk/*.wav` spojí části v pořadí čísel, na začátek a mezi ně
   dá znělku podle `podcast/ZNELKA.md` a vypíše časy kapitol. Vlastní znělku přidej jako `--znelka podcast/znelka.wav` hned za
   `slep.py`, hlasitost se srovná sama. Potřebuje `ffmpeg` a `numpy`.
4. Zkontroluj čísla: `python PODCAST_DIR/tools/namluveni.py cisla <text.txt> <model> <nahrávka>` (hlas plete letopočty, postup v `reference/namluveni.md`).
   Ověř, že délka odpovídá součtu částí, a pošli uživateli cestu k souboru a časy kapitol.

**Po poslechu každého dílu** polož uživateli otázky z `reference/mereni.md`, zapiš známky a znovu spusť `podcast.py mereni`.
Než začneš další díl nebo další rod, přečti `podcast/MERENI.csv` a podle `mereni.md` rozhodni, které nejvýš dvě věci změnit.

## Krok 9 – Aktualizace
Spouštěč: nový údaj v rodokmenu, naskenovaná kniha, připomínka posluchače.
1. Nový zdroj → výpisek → list předka a časová osa → sumář. Nové údaje projdou oponentem. Zvedni verzi sumáře a vyplň oddíl Změny.
   Změnila-li se pravidla skillu, přenes změněné odstavce z `pro_autora.md` do oddílu 1 sumáře na jejich místo. Celý oddíl
   nepřepisuj: pokyny bývají upravené pro díl (slova k vysvětlení, měna, hlavní postava).
2. Autor dostane nový sumář a dosavadní scénář a přepíše jen dotčené části.
3. `podcast.py stav podcast/<rod>/<díl>` ukáže, co je potřeba znovu namluvit. Ostatní zvuk zůstává.
