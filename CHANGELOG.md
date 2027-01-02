# Co je nového

Změny ve skillu rodokmen, nejnovější verze nahoře. Každá verze má na GitHubu i
[vydání (Releases)](https://github.com/sarsonj/rodokmen-skill/releases) – kdo chce dostávat upozornění,
dá v repozitáři **Watch → Custom → Releases**.

Projekt založený starší verzí Claude sám nabídne aktualizovat (pozná to podle souboru `VERZE`).

## 0.13.1+mos.30 – 2. 1. 2027

**Nové**
- **Fotka u názvu webu a v přepínači rodokmenů** místo barevného vějíře: vlastní obrázek, nebo sám portrét výchozí osoby.

**Opravy**
- Panel vpravo na stránce výchozí osoby bez portrétu měl obsah nalepený na okraj a na mobilu chyběl.

## 0.13.1+mos.29 – 1. 1. 2027

**Nové**
- **Den svatby:** kontrola dat vypíše svatby předků v pátek nebo v sobotu před rokem 1900. V tyto dny se skoro neoddávalo, takže
  datum je možná špatně přečtené. Ověřené datum se dá odškrtnout.

**Opravy**
- **Hledání v novinách (Kramerius) podle let** vynechávalo skoro všechny deníky a týdeníky. Hledání, která dřív nic nenašla, se vyplatí zopakovat.
- Odhadnutý rok úmrtí („† asi 1918“) už vějíř neukazuje jako jistý.

**Návody**
- Učitelé v polovině 19. století a mlynáři roku 1930 v Krameriu, poloha domu podle čísla popisného.

## 0.13.1+mos.28 – 1. 1. 2027

**Nové**
- **Příbuzní rodiče:** `tools/pribuznost.py` najde předky, jejichž rodiče byli pokrevně příbuzní. Nově vypíše i páry, kde příbuznost
  zmiňuje jen oddací zápis a společného předka neznáme, nedoložené články a u kolika párů to nevíme.
- **Všechny zajímavosti** jsou na jedné stránce po stoletích, s výběrem větve a hledáním. Přidávat jde bez omezení, na hlavní stránce
  zůstává výběr, nově nejvýš 40 kusů.
- **Co nejdřív potvrdit:** stránka Chybějící zápisy a nástroj `tools/vazby.py` řadí nejisté vazby podle toho, kolik předků na nich stojí.
- **Statistiky:** kdo zemřel v rodné obci a kdo odešel, a kolik synů se živilo tím, čím otec.
- **Děti svobodných matek** ve Statistikách: kteří předkové to byli, kdy se otec přihlásil a komu zůstalo příjmení po matce.
- **Rodiče na stránce předka** řeknou, že se narodil před svatbou rodičů nebo po smrti otce.

**Opravy**
- „Otec zatím neznámý“ už web nepíše tam, kde otce neuvádí sám zápis.
- Povolání ve Statistikách: ulice, kostel nebo dům v textu už nejsou povolání, půlláník patří k sedlákům, štěpař k zaměstnancům statku a obecní sluha k čeledi.
- Vzdálenosti a rodné obce ve Statistikách se počítají ze stejných míst jako mapa. Dřív se ztrácely obce končící na „č“ a obec pohřbu
  nebo farnosti se brala jako místo úmrtí. Statistiky se také sestaví rychleji.
- ImageMagick 6 a Windows: srovnání domů na mapách a fotky z badatelny najdou program stejně jako výřezy.
- Kdo žije nebo by mohl žít, rozhoduje na jednom místě (`export_web.py`), web i seznam Co ještě najít se jím řídí.
- Sestavení webu už nespadne, když u člověka s méně častým povoláním neznáme ani rok narození.
- Úmrtí manželky nebo tchána zapsané ve faktech už neplatí za úmrtí samotné osoby.
- Odkazy v textech smí vést jen na web, e-mail nebo stránku rodokmenu.
- Kontrola dat hlásí obce narození a úmrtí, které chybí na mapě. Vzdálenosti se bez nich počítaly špatně.
- Kontrola dat hlásí i dvě obce, které si výrazy pro mapu pletou, a víceslovné obce (Dlouhá Lhota), které nepoznají ve skloňovaném tvaru.
  Lidé odtud na mapě chyběli. Nově přidaná víceslovná obec už má výraz i pro skloňované tvary.
- Mezi místa předka a na stránku Místa se už nedostane obec kmotra, svědka, vrchnosti ani kostela, kde byl jen u křtu, a „Rusek u Hradce“ už neplatí za Hradec.
- Předek s bydlištěm bez roku („sedlák v Dolanech“) už na stránce Místa nechybí a rok po smrti z pozdějšího zápisu se k bydlišti nepíše.
- Kontrola kreseb porovnává příběhy v pořadí, v jakém stojí na webu. Dřív hlásila stejné kresby vedle sebe i tam, kde vedle sebe nebyly.

**Návody**
- Podle jmen dětí už se neodhadují jména prarodičů. Na dvou rodokmenech to nevycházelo lépe než náhoda.
- **Prověrka vazeb:** Claude projde strom od výchozí osoby zpět a u každé vazby dítě–rodič určí, jak je doložená a co jí odporuje.
  Slabé pak ověří v matrikách. Stačí říct „Prověř strom“.
- README má seznam vět, které stačí říct Claudovi, a pravidel, která jsou v tomto forku navíc.
- Nezávislá kontrola čtení je hotová, až když je každý její nález vyřízený. Dřív se část ověřených čtení do přepisů nedostala.

## 0.13.1+mos.27 – 31. 12. 2026

**Nové**
- **Příběhy rodů:** rody čtyř prarodičů mají karty na úvodu a nahoře na stránce Příběhy, s větou o rodu a odkazem na jeho příběh. Krátké
  příběhy jsou pod nimi.
- **Úvodní stránka** má jednu sekci rodů místo dvou. Další odstavce úvodu, které byly schované pod „Číst dál“, nahradí věty na kartách,
  jakmile je Claude vyplní.
- **Pestřejší kresby k příběhům:** osm rozvržení místo jednoho (krajina, lidé zblízka, stůl shora, dům v řezu a další) a jedna klidná
  paleta barev.
  Kontrola příběhů upozorní, když vedle sebe stojí stejná rozvržení nebo když je na kresbách moc oken.

**Návody**
- Příběh rodu má mít každý ze čtyř prarodičů, nejen hlavní rod.
- Kresby střídají rozvržení a drží se palety. Dřívější pravidlo „velký předmět vpředu vlevo“ neplatí.

## 0.13.1+mos.26 – 31. 12. 2026

**Nové**
- **Křest a vyznání** na stránce předka, i s tím, jak se vyznání měnilo. Tajné vyznání stojí vedle katolického křtu, ne místo něj.
- **Veřejný život** na stránce předka: rychtář, konšel, starosta, legionář nebo strana, jen u zemřelých.
- **Statistiky** ukážou předky, u kterých známe i jiné vyznání než katolické.
- **Život v kostce** vpravo na stránce předka i v panelu u jmen: čím byl, kde žil, kolika let se dožil a kolik měl dětí.
- **Co ještě nevíme** na stránce předka: který zápis chybí a kde ho hledat.
- **Jména:** kdy se jméno nosilo, kolik generací po sobě se dědilo a jména, která se objevila jen jednou, v jednom řádku. Německé podoby
  se počítají k českým (Johann k Janovi).
- **Barvy století** jsou všude stejné: ve Statistikách, u jmen i u starých zápisů.
- **Přehlednější stránka předka:** důvod nejistoty hned u jména, početné děti a sourozenci ve sloupcích, narození mnoha dětí v jednom
  řádku, události doby přímo na ose života.

**Opravy**
- Hledání slova, které na webu není, už neukazuje nesouvisející výsledky.
- Život předka píše „Narození“, když je v zápisu o křtu den narození. Vystoupení z církve má ikonu kostela.
- Křest někoho jiného se na ose předka bez známého narození neukáže jako jeho vlastní.
- Věk při úmrtí se ukáže, i když zápis má jen měsíc a rok. Panel na stránce předka se vejde i na notebook.

**Návody**
- Jak zapsat vyznání, jeho změny, tajné vyznání a veřejný život (`reference/data.md`).

## 0.13.1+mos.25 – 31. 12. 2026

**Nové**
- **Hledání** otevře stránku rovnou na místě výskytu, i ve sbaleném oddílu, a hledané slovo na ní zvýrazní.
- **Život předka** ukáže všechno, co o člověku víme: narození a úmrtí dětí, svatby, rozvody, ovdovění i práci. Osa má všude stejné ikony,
  i v Kronice, u domu, obce a doby.
- **Rodiny, které se znaly před svatbou**, pravnoučata, úmrtí krátce po sobě a dlouhá vdovství hledá nový `spolu.py`.
  `zajimavosti.py svatby` najde i děti počaté za předchozího vztahu nebo narozené po smrti otce.
- **Statistiky:** kdy se umíralo a kolik dětí dostalo jméno po světci, který měl zrovna svátek.
- **Propojené stránky:** Statistiky, Zajímavosti, Jména a stránky osob na sebe odkazují, vybraná větev rodiny platí i na další stránce.
- **Na mobilu** se větev, století a druh události vybírají ze seznamu místo řady tlačítek a karta příběhu ukáže celou kresbu.
- **Kontrola dat** upozorní na věk zapsaný u úmrtí, který nesedí k narození (`vek-v-zapisu`).

**Opravy**
- Na ose je u úmrtí dítěte, partnera nebo rodiče věk zemřelého, ne předka, a údaj jen s rokem stojí až za přesnými daty.
- Nová osoba stejného jména bez letopočtu nepřevezme adresu stránky starší osobě.
- Kronika neřadí mezi narození událost, která je jen připsaná u starého křtu.

## 0.13.1+mos.24 – 31. 12. 2026

**Opravy**
- **Život předka:** zápis, kde byl předek jen kmotrem nebo svědkem, se neukazuje jako křest nebo svatba, ale jako „kmotr nebo svědek“.
- **Další manželství:** karta Manželka nebo Manžel zmíní i první, druhou a další manželku nebo manžela, kteří jsou mezi dalšími příbuznými.
- Zemřeli-li otec a dítě stejného jména v témže roce, rozliší je datum pohřbu ve faktu („† 1760, pohřben 5. 3. 1760“).

## 0.13.1+mos.23 – 31. 12. 2026

**Nové**
- **Stránka předka** přehledněji: kdo to je, rodina se sourozenci a dalšími dětmi, život na ose a panel s obrázkem a cestou k vám.
- **Kdo to je:** po najetí na jméno v textu se ukáže obrázek, roky a příbuzenství.
- **Příběhy** jsou na přehledu po stoletích, v příběhu se nahoře přepínají jeho části a vpravo zůstává cesta k vám a další příběh.
- **Výběr podle rodu** na Příbězích, Zajímavostech a Statistikách. Statistiky jdou vybrat i podle století a věty u nich tomu odpovídají.
- **Vzorce:** svatba kvůli dítěti, dítě před svatbou a benjamínek, dítě narozené dlouho po sourozencích
  (`zajimavosti.py svatby`, `benjaminci`).
- **Kresby příběhů:** vpředu velký předmět, vzadu děj. Přibyly díly a `kresba.py srovnani`, které ukáže všechny kresby vedle sebe.
- Hlavička: širší hledání se zkratkou ⌘K (Ctrl+K), v přepínači rodokmenů je vybraný web označený fajfkou.

**Opravy**
- Další příbuzní na stránce rodiny se nepletou mezi děti rodičů, sourozenci a nevlastní děti jsou zvlášť.
- Ve výsledcích hledání se neslepují slova.

**Návody**
- Pravidla kreseb: okamžik místo místa děje, každý příběh jiný předmět, předmět musí být znát i na mobilu.

## 0.13.1+mos.22 – 31. 12. 2026

**Nové**
- **Místo na disku.** Claude uloží text starých konverzací, ověří ho a smaže je. Zabírají hlavně obrázky, které si při čtení
  otevřel. Stažené snímky knih zůstávají (`konverzace.py`, nápad OPlevka, PR #365 originálu).
- **Stejnojmenné obce.** Nová obec na mapě se vybere ta nejblíž ostatním místům rodiny a Claude vypíše i ostatní stejného jména
  (podle miloslavPansky).

**Opravy**
- **Mapa:** „poddaný v Hořicích“ se počítá jako bydliště a obec s přídavným jménem v názvu se neztratí, když za ní stojí číslo knihy
  nebo kraj (podle Adama Haunera, #357).
- **Vějíř:** rámeček při najetí myší už nezakryje jméno ve starších generacích (EMOholcicka, PR #367 originálu).

**Návody**
- Kde hledat živnostníky, řemeslníky a starosty na vsi po roce 1900: seznam adresářů v Krameriu a jejich pasti (podle Adama Haunera, #362).

## 0.13.1+mos.21 – 30. 12. 2026

**Nové**
- **Stopy k návratu.** Co teď nejde přečíst nebo ověřit, Claude hned zapíše do `data/k_navratu.md` s důvodem a kdy to zkusit znovu.
  Na začátku práce se podívá, čemu nastal čas, a řekne vám, co můžete odblokovat jen vy.
- **Nová obec na mapě:** Claude hned vypíše její okres a kraj, aby se poznala záměna se stejnojmennou obcí (podle miloslavPansky).
- **Návštěva archivu.** Claude připraví, co si v archivu objednat a kde začít. V badatelně posíláte fotky z mobilu do konverzace
  a on hned radí, co fotit dál (nápad ochaloup, `badatelna.py`).
- Kontrola dat vypíše doložené předky, ke kterým vede cesta jen přes nejistý článek (nápad PR #319 originálu).

**Návody**
- Než Claude řekne, co zbývá na vás, projde sám vše, co jde online (podle borisbosiak).
- Opravená lhůta: knihy zemřelých jsou online až po 75 letech. Po 30 letech vydá úřad jen jednotlivý zápis.
- Podcast a animace: odkud co víme, zazní jen jednou (podle ochaloup).

## 0.13.1+mos.20 – 30. 12. 2026

**Nové**
- **Co už víme.** Claude během chvilky vytáhne z dat vše o osobě, obci nebo zápisu včetně dřívějších hledání a nečte kvůli tomu
  celé soubory (`v_datech.py`).
- **Dvě sestavení webu najednou** se už nepustí, dřív si mohla přepsat soubory. Platí i pro nasazení.

**Opravy**
- **Roky života:** úmrtí bez pomlčky („* 1710 † 1741“) se na webu a ve vějíři neztratí. Nejisté úmrtí („† 1810–1816“) už nevypadá
  jako jistý rok 1816.
- Slovo „žijící“ v poznámce o někom jiném neskryje dávno zemřelého předka.

**Návody**
- Stopa po vězni gestapa nebo tábora: Claude upozorní, že je čas převzít hledání v databázi Památníku Terezín.

## 0.13.1+mos.19 – 30. 12. 2026

**Opravy**
- **Soukromí:** nejistý rok narození („* 1950–1955“) ani úmrtí příbuzného („zemřel jí manžel“) se už neberou jako úmrtí osoby.
  Kdo tak může žít, má na webu jen jméno a rok.
- **Mapa** nepočítá jako bydliště farnost, domovskou obec, vrchnost, název matriky ani místo křtu, když je známá obec narození
  (podle issue #357 originálu, Adam Hauner). Údaj o pohřbu už z mapy nesmaže obec z dalšího údaje.
- **Mapka osoby** pozná sňatek uprostřed údaje, druhý sňatek i „narozen“ a „zemřela“ slovy. Křest vnuka, příjmení podle obce
  a služba nevěsty už značku nemají.
- **Bezpečnější nástroje pro sestavení webu.** Astro 7.5.2 a opravené závislosti, `npm audit` nehlásí žádnou zranitelnost.
  Web teď potřebuje Node 22.23.4 nebo novější, starší verzi `npm run data` ohlásí i s návodem (s nvm stačí `nvm install 22`).
- **Aktualizace projektu** pozná soubor, který je beze změny z některé starší šablony, a nehlásí ho jako vaši úpravu. Přepíše ho
  a původní nechá v záloze.

## 0.13.1+mos.18 – 30. 12. 2026

**Nové**
- **Přepínač rodokmenů.** Víc rodokmenů v rodině (tatínkův, maminčin) propojí seznam pod názvem webu. Stačí stejný seznam `rodokmeny`
  ve `web.json` všech projektů, web bez adresy se zatím neukáže. Název má malou značku, která vede na úvod a je i na kartě prohlížeče.
- **Jednodušší menu.** Příběhy, Zajímavosti, Statistiky a Jména jedním klepnutím, zbytek ve skupinách Předci, Místa a doby, Archiv.
  Pohledy na totéž (strom a vějíř, mapa a obce) přepínají tlačítka nahoře na stránce.
- **Rychlé hledání** přes lupu nebo klávesu `/`: lidé, obce, příběhy a zápisy hned při psaní, i bez háčků a čárek.
- **Vějíř předků na úvodu** s počty a novinkami.
- **Stránka osoby** má odkazy na části a ikony, údaje a zápisy jsou sbalené, složitý vztah je zkrácený a po klepnutí celý.
- Celý strom se rozbaluje po větvích, tabulky jsou na mobilu jako karty, dole je Větší písmo a tisk. Statistiky mají části v kartách.

**Opravy**
- Mapa na úvodu ukazuje okolí domova, ne celý svět. Texty nevysvětlují zjevné věci a zajímavosti využívají celou šířku.

**Návody**
- Přehled funkcí má nové obrázky a oddíly Vlastní web na Cloudflare, Přepínač rodokmenů a Rychlé hledání.

## 0.13.1+mos.17 – 30. 12. 2026

**Opravy**
- **Stránka Jména** už nepočítá mezi křestní jména slova „von“, „vdova“, „manželka“ nebo „také“ a příjmení před nimi („Uršula von Lhota“,
  „Kateřina, vdova Nováková“, „Jan Novák, také Kovář“).

## 0.13.1+mos.16 – 30. 12. 2026

**Nové**
- **Přehlednější Statistiky.** Nahoře pět čísel, pod nimi tři celky. Nadpis každé části rovnou říká, co z dat vychází („Nejvíc svateb bylo
  v listopadu a v úterý“), a složí se sám. Grafy jsou větší a čitelnější, povolání mají barvu podle století a vysvětlivky jsou sbalené.
- **Ikony u nadpisů** Statistik a témat Zajímavostí. K tématu se ikona vybere podle názvu (svatby, nemoci, domy…), neznámé téma má hvězdu.
- Kolik předků v které generaci známe a jak jistě, je teď na stránce Co ještě najít.

**Opravy**
- **„Doložen 1724–1728“ nejsou narození a úmrtí.** Web takového předka ukazoval jako člověka, který zemřel ve čtyřech letech, a počítal ho
  do délky života. Teď u něj stojí „žil 1724–1728“, u ženy „žila“.
- Délka života se počítá na den přesně, když známe celé datum narození i úmrtí.

## 0.13.1+mos.15 – 30. 12. 2026

**Nové**
- **Zdroje pod příběhem.** Zápisy, na které příběh odkazuje, a řádky `Zápisy: …` a `Zdroj: …` se ukážou sbalené pod textem i s knihou,
  snímkem a odkazem do archivu. `pribehy_kontrola.py` vypíše příběh bez zdroje.
- **Co je v knize přečtené**: `pokryti.py` z deníku ukáže prošlé snímky, mezery a opakované čtení, před čtením i pro vybraný rozsah.
- **Co ještě najít** (`/co-najit/`, `co_najit.py`): které zápisy předků chybí, od nejsnazších, s rokem, obcí a knihou.
- **Cesta časem** (`/cesta/`): od dneška rodič za rodičem k nejstaršímu předkovi, s odbočkami do dalších větví.
- **Nový úvod webu.** Vedle úvodního textu jsou jména předků po otci s roky, každé vede do Cesty časem. Novinky mají jen datum a
  nadpis, Proměna rodu, vějíř a střídané zajímavosti zůstaly v menu.
- **Kresby k příběhům.** `kresba.py` má hotové díly (chalupa, mlýn, vlak, kniha…) v jednom stylu, ze kterých se složí obrázek nahoru
  a na kartu. Ukázkový web je má u všech příběhů.
- **Kontrola příběhů** upozorní i na příběh bez kresby, obrázek bez popisku, příliš mnoho přesných dat a příběh, který je lepší rozdělit.
- **Stará mapa obce** z let 1836–1852 na stránce obce s vyznačenými domy předků, když ji stáhne `stara_mapa.py`.
- **Kontrola povolání** (`povolani-kontrola.mjs`): co si web z faktů nově vyčetl a odkud, než web nasadíte.
- **Rodinné vzorce.** `zajimavosti.py vzorce` najde, co se opakuje přes generace (děti před svatbou nebo bez otce, brzká ztráta rodiče,
  druhé svatby, řemeslo, dvojčata, příčina smrti…), a srovná to s lidmi ze stejné doby. Vzorec je jen to, co se opakuje v jedné linii aspoň tři
  generace nebo víckrát u jednoho páru; stejné příhody z různých rodin mají vlastní téma „Osudy, které se opakovaly“.
- **Čí je to předek.** U zajímavostí, příběhů a na stránce osoby je vidět strana rodiny (čtyři barvy podle prarodičů), vztah k někomu blízkému
  („pradědeček pradědečka“), předkyně, se kterou se cizí rod přidal, a cesta k výchozí osobě.
- **Mužská a ženská linie.** `zajimavosti.py linie` ukáže řady z otce na syna a z matky na dceru, změny příjmení, kdo zůstal a kdo se
  stěhoval, a kde se větve spojily.
- **Neúplné rodiny.** `zajimavosti.py rodiny` ukáže, kde nejspíš chybí děti, jejich úmrtí nebo osud matky, a v jakých letech hledat.
- **Zajímavosti jako výběr:** nejvýš 30 krátkých kousků po tématech, vzorce první i s řadou lidí. Ostatní jsou jen u osob.
  `zajimavosti.py kontrola` hlídá délku, počet a opakování příběhů. Dokud nedáte zajímavostem `Téma:`, stránka zůstane jako dřív.
- **Odkud víme zajímavosti:** pod zajímavostí výřez přesného místa v zápisu, u zápisu odkaz zpět (`zajimavosti_doklady.json`).
- **Vlastní adresa na Cloudflare:** `"cloudflare": {"domena": "rodokmen.novakovi.cz"}` ve `web.json`, nasazení ji založí samo.
- Volba pro žijící (`zijici_na_webu`, `zijici_lokalne`) platí i pro vyprávění. Bez ní zůstávají vypnutí.
- Seznam předků ukáže u výchozí osoby i partnera a děti.

**Opravy**
- `kontrola.py` ohlásí jako chybu zápis, kterému se uložilo jen první písmeno data, názvu nebo shrnutí, a upozorní na datum bez roku.
- **Žijící na webu.** Bez povolení má žijící na své stránce a u příbuzných opravdu jen jméno a rok narození. Dřív tam zůstaly i ostatní
  údaje, poznámky, zápisy a dokumenty. Platí i pro toho, kdo nemá zapsané úmrtí a mohl by žít; takové `npm run data` vypíše.
- **Rok „žil 1718“ není narození.** Předek, u kterého je známo jen to, že tehdy žil, měl na časové ose a v Proměně rodu tento rok jako
  narození nebo úmrtí. Teď se narození odhadne podle dětí.
- Návod uváděl špatnou adresu stránky Celý strom.
- Povolání faráře, báby nebo úředníka ze stejného zápisu už web nepřipíše osobě, „Jan Novák z Lhoty“ nemá příjmení Lhota.
- `npm run data` ohlásí i nefunkční odkaz na příběh.
- Kniha: vzdálená místa (třeba za mořem) už nezmenší mapu kraje.

**Návody**
- Příběhy: víc krátkých příběhů, každý o jedné věci, samostatný příběh ke každé výjimečné souvislosti, pravidla pro obrázky a údržbu.
- `SKILL.md` je kratší asi o 12 %, méně časté nástroje jsou v `reference/nastroje.md` a postup žádostí v `zadosti.md`.
- Pomocníci: souhlas je potřeba, jen když uživatel nedal trvalé svolení (dřív si dvě pravidla odporovala).

## 0.13.1+mos.14 – 29. 12. 2026

**Nové**
- **Úvodní stránka se skládá z dat.** Při každém sestavení webu ukáže čtyři příběhy a tři zajímavosti (střídají se), novinky, rody, mapu
  okolí domova, čísla a nejstaršího předka. Ručně zůstává jen krátký úvodní text.
- **Čtení příběhů za sebou.** Příběhy jdou podle doby, o které vyprávějí, a z každého se přejde na předchozí a další, na počítači
  i šipkami. Dobu má příběh v hlavičce (`doba: 1757–1795`); bez ní se řadí podle rodů.
- **Místa života** na stránce předka: mapka, kde se narodil, bydlel, zemřel a kde je pohřben (podle návrhu #353 v originálu, Adam Hauner).
- **Výlet po stopách předka**: trasa přes tato místa v Google Maps nebo na Mapy.com.
- **Odkazy do Google Maps a na Mapy.com** u obcí, domů a v okénkách map, i s naplánováním cesty.
- **Kontrola textů úvodu**: `kontrola.py` upozorní, když v úvodu zastará nejstarší předek nebo počet předků.
- **Kontrola příběhů**: `pribehy_kontrola.py` upozorní na odstavec začínající datem, web by ho ukázal jako číslovaný seznam.

**Opravy**
- U odhadnutého roku úmrtí zůstane na webu značka odhadu.

**Návody**
- Knihy bez rejstříku: hledat rok půlením (podle PR #354 v originálu, KSonny4).
- Listiny klášterů na Monasterium.net.
- README je rozcestník, každá funkce má popis s obrázkem v `docs/funkce/`.

## 0.13.1+mos.13 – 28. 12. 2026

**Nové**
- **`valecne_hroby.py`**: pomníky padlých v obci s nápisem a jmény a evidence padlých vojáků rakousko-uherské armády.
- **`hroby.py`**: zemřelí z hřbitovních pasportů obcí (GisOnline.cz). Pasport tu má zatím jen málo obcí.
- **`narp.py`**: které archivy mají fondy k obci nebo panství, kolik v nich je knih a jestli jsou přístupné.
- **`zesil_snimek.py`**: vybledlý zápis zesílí a ukáže pod originálem.

Nástroje pocházejí ze skillu [dejiny-domu](https://github.com/vzoha/dejiny-domu-skill) (Vojtěch Žoha).

**Návody**
- Databáze vojáků 1914–1945 Vojenského ústředního archivu dál funguje, návod mylně tvrdil opak. Je v něm adresa i postup.

## 0.13.1+mos.12 – 28. 12. 2026

**Nové**
- **Rozrod ukazuje všechny známé potomky** (5 generací) i s partnery; plátno se posouvá tažením a přibližuje. Další manželství,
  partnerství a potomky sourozenců jde zapsat do nepovinného `data/rodiny.json`. Žijící se na webu ukážou jen jako „Žijící osoba“.
- **Strom využije celou šířku okna**: podle ní ukáže 3 až 6 generací předků, karty zůstávají stejně velké.
- **Kontrola: jiná matka ve křtu.** Když křest předka nejmenuje matku ze stromu, `kontrola.py` upozorní, že může jít o jmenovce.
- **Kontrola: obec daleko od rodiny.** Hlásí obec přes 40 km od ostatních obcí předka a jeho nejbližších.
- **`precteno.py`**: co už je z knihy přečtené, než se znovu otevře.
- **Podcast 0.3.29 a animace 0.4.4**: návod na přirozenou češtinu, hlídání opakování a krátkých záběrů, čistší konce částí nahrávky.

**Opravy**
- **Mapa** nebere jako obec název knihy, panství ani kraje („v Červené knize“).

**Návody**
- Časté jméno ve vsi: nejdřív rozlišit muže, teprve pak vybrat otce.

## 0.13.1+mos.11 – 28. 12. 2026

**Opravy**
- **Zajímavosti**: řádek „Zápisy: klíč, klíč“ v `data/zajimavosti.md` se na webu vypisoval jako interní názvy. Teď jsou z něj odkazy
  s názvem zápisu, stejně jako u kroniky a novinek, a neznámý klíč ohlásí `npm run data`.

**Nové**
- **Obrázky u příběhů**: v hlavičce příběhu jde uvést `obrazek`, `obrazek_popis` a `obrazek_tvar` (`erb` = menší, na střed).
- **`tools/pribehy_kontrola.py`**: ohlásí příběhy, u kterých se od poslední kontroly změnila data; `--schval` je odškrtne.
- **Žijící na nasazeném webu**: `"zijici_na_webu": true` ve `web.json`, jen na výslovné přání majitele a jen u webu s přihlášením.

## 0.13.1+mos.10 – 26. 12. 2026

**Úpravy**
- **Kronika se jmenuje Kronika rodu** (menu a nadpis); adresa `/kronika/` a soubor `data/kronika.md` zůstávají.
- **Jeden vzhled časových os**: Kronika rodu, osoba, dům i doba mají vlevo rok a kulatý uzel se znakem. V kronice je celé datum
  v kartě a události už nejsou střídavě po stranách. Styl je společný (`.osa` v `global.css`).
- **Poslední uzel zůstává vidět**: rok a uzel události, kterou právě čtete, drží při posouvání nahoře, dokud je nevystřídá další.
- **Ukázkový web** má vzorovou kroniku Novákových; obrázek je v README.

## 0.13.1+mos.9 – 26. 12. 2026

**Opravy**
- **Jména**: u osoby se dvěma příjmeními („Jan Novák zvaný Kovář“, „Marie Nováková roz. Malá“) se jako křestní jméno počítalo
  i první příjmení a slovo „zvaný“. Obojí je pryč.

## 0.13.1+mos.8 – 25. 12. 2026

**Opravy**
- **Jména**: u osoby s přídomkem („Jan Novák starší“) se jako křestní jméno počítalo i příjmení a u osoby bez známého jména
  („N. Novák“) písmeno N. Obojí je pryč.
- **Statistiky**: „2 děti“ místo „2 dětí“; manželé s velkým věkovým rozdílem a krajní věky z grafů nevypadnou; jméno po rodiči se pozná
  i v jiné podobě (Lidmila a Ludmila).

**Úpravy**
- **Jména**: starší české podoby téhož jména se počítají dohromady (Lidmila u Ludmily, Jiřík u Jiřího) a stránka napíše, kolik jich je.
- **Věkový rozdíl manželů** má srozumitelné popisky („muž starší o 1–5 let“).

## 0.13.1+mos.7 – 25. 12. 2026

**Nové**
- **Menu ve čtyřech rozbalovacích skupinách** (Příběhy, Předci, Místa a doby, Prameny) a Hledat; na počítači je v jednom řádku,
  u každé stránky je napsané, k čemu slouží. Úvod je pod názvem webu.
- **Co je nového** (`/novinky/` a tři zprávy na úvodu): krátké zprávy o nálezech z `data/novinky.md`, píše je `tools/novinky.py pridej`.
- **Čtení starého písma** (`/pismo/`): cvičení na zápisech rodiny, starý pravopis a slovníček. V přepisech jsou stará slova podtržená
  a po klepnutí se vysvětlí.
- **Procházka životem** (`/zivot/<osoba>/`, tlačítko na stránce osoby): události krok za krokem s výřezem, věkem, dobou a mapou.
- **Ukázková data** mají novinky a čtyři vymyšlené zápisy psané rukopisem s přepisem ve starém pravopisu a latině.

**Opravy**
- **Menu na mobilu** se po klepnutí uprostřed stránky samo nezavře: překryje stránku, místo aby ji odsunulo.

**Úpravy**
- Stránka zápisu: úzký výřez je vedle přepisu, ne nad ním.

## 0.13.1+mos.6 – 25. 12. 2026

**Nové**
- **Stránka osoby ve dvou sloupcích**: vlevo příběh a fakta, vpravo doba, ve které člověk žil. Je tam název doby, fotografie, nebo
  (když ji nemáte) kresba postavy v oblečení té doby, a rozbalovací „Jak se tehdy žilo“ a „Co se v zemi dělo“. Na mobilu jde
  všechno pod sebe. Kresba má krátký popisek, že jde o ilustraci.
- **Co se dělo za jeho života**: v panelu doby až šest událostí s věkem, kolik osobě tehdy bylo. Jen za roky, kdy prokazatelně žila.
  Vlastní místní události (mor, požár) doplníte do `web.json` → `udalosti`.
- **Proměna rodu** (`/promena/`, pás i na úvodu): předkové jedné linie vedle sebe od nejstaršího, každý v oblečení své doby.
- **Doby** začínají už rokem 1526 a končí dneškem (nově Před Bílou horou, Třicetiletá válka, Obnova po válce a baroko,
  Normalizace, Po listopadu) a mají popis bydlení, jídla, práce a oblečení. Přehled ukazuje jen doby, ze kterých někoho znáte.

**Opravy**
- **Doby, „Kdo z rodiny tehdy žil“**: u osoby známé jen z pozdějšího zápisu („? – po 1753“) se rok 1753 počítal jako narození.

## 0.13.1+mos.5 – 24. 12. 2026

**Nové**
- **Nezávislá kontrola čtení a vazeb** (z PR #316 originálu, upraveno): `naslepo.py` připraví zápisy bez jmen souborů, jiný
  pomocník je přečte naslepo, porovná s daty a projde vazby rodič–dítě. Spouští se jen s vaším souhlasem a data se mění až
  podle vašich rozhodnutí. Zápis platí za zkontrolovaný až po dokončení (`--hotovo`).

**Návody**
- Nový `reference/kontroly.md` (postup, zadání pro pomocníky, spotřeba v tokenech); odstavec o slepém druhém čtení
  z `rozsireni.md` je teď tam.

## 0.13.1+mos.4 – 23. 12. 2026

**Opravy**
- **Menu na mobilu**: rozbalené menu je na celou šířku pod názvem webu (dřív se namačkalo do úzkého sloupce vedle něj).
  Zavře ho i posun stránky, klepnutí mimo hlavičku a klávesa Esc.
- **Stránky na mobilu nepřetékají přes okraj**: osa let na stránce Místa ukazuje v úzkém okně každý druhý letopočet, dlouhá
  slova v nadpisech rodů a dlouhé názvy souborů se zalomí, přepis s překladem se vejde do svého sloupce.

## 0.13.1+mos.3 – 22. 12. 2026

**Opravy**
- **Statistiky, „Čím se živili“**: osoba se počítala i do povolání lidí kolem zápisu (farář, který ji křtil, porodní bába,
  svědek). Statistiky teď berou povolání ze stejného místa jako stránka osoby, takže se nemohou rozejít.
- Rozpoznají se další povolání (elektromechanik, úřednice, polosedlák, krejčová, slouha, cestář …); „berní rula“, „choť
  hostinského“ a vojenské cvičení už povolání nejsou. Rok u povolání patří k té části věty, kde povolání stojí.
- **Roky osob**: „* ? – po 1750“ se ukazovalo jako narození 1750. Teď je z toho „žil 1750“ (u „před 1750“ „† před 1750“). Odhad („~1760“,
  „nejspíš“, „(?)“) zůstane vidět jako odhad a do průměrů věku se nepočítá.
- **Obce na mapě a ve Statistikách**: člověk se nepočítá k obci, odkud byl jen kmotr, svědek, nevěsta nebo vrchnost.
- Vzdálenost rodných obcí bere obec, která je v údaji první, ne faru v závorce.

## 0.13.1+mos.2 – 22. 12. 2026

**Nové**
- **Stránka osoby má dvě části**: nahoře příběh, který se dá číst, pod ním všechna fakta bod po bodu pod nadpisy
  (narození, svatba, rodina, práce a bydliště, smrt, podoby jména). Žádný fakt se nevynechává.
- **Vyprávění u osob** v `data/vypraveni.md` a nástroj `vypraveni.py` (kontrola, komu text chybí, podklady k psaní).
  Starší projekt funguje i bez něj, jen začíná fakty; vyprávění stačí doplňovat postupně.
- **Odkazy ve vyprávění**: jména nejbližší rodiny vedou na jejich stránky a malé číslo u hlavních událostí posune stránku
  na příslušný fakt (a šipkou zpět). Web je doplňuje sám a jen u podstatného.
- U povolání jde rozkliknout, ze kterého údaje je.

**Opravy**
- Kronika: filtr na mobilu nezakrývá stránku. Místo tlačítka pro každou kombinaci rodů je úzká lišta se třemi výběry, událost
  dvou rodů se najde u obou. Datum už na mobilu nepřekrývá nadpis a karty jsou stejně široké.

**Návody**
- Jak psát, aby se to četlo: roční doba a věk místo přesných dat, krátké věty, nic nedomýšlet (`reference/pribehy.md`).

## 0.13.1+mos.1 – 22. 12. 2026

Sloučení originálu 0.12.4 až 0.13.1 (podrobně v sekcích níže) s rozšířeními forku.

**Změny ve forku**
- `portafontium.py scitani <obec> [okres]` a `domy <id>` z originálu; dosavadní `scitani <id> <čp>` a `scitani-rada` fungují dál.
- `kramerius.py`: licence (VOLNÉ / DNNT / TERMINÁL) zůstávají, z originálu přibyla volba `--verejna` a dotaz s `OR` hledá správně.
- Mapa ukazuje jen obce, kde osoba sama žila (originál), a dál bez míst sňatku a pohřbu (fork).
- Vějíř má generace 11–13 jen tehdy, když takové předky známe (originál).
- Kontrola verze najde skill i ve složce `rodokmen2` i v Codexu.
- Kde originál převzal stejné příspěvky (AHMP, ARON, zayt.org, roky „asi“, prohození rodiče, sporná čtení), platí jeho podoba.

**Opravy**
- Pravidla forku: knihy úmrtí jsou online po 75 letech, ne po 30.

## 0.13.1 – 22. 12. 2026

Skill jde nově používat i v Codexu, zatím zkušebně. V Claude Code se nic nemění.

**Nové**
- Codex: nainstalujete ho stejnou větou jako v Claude Code („Nainstaluj mi plugin rodokmen z …“) a aktualizujete větou
  „Aktualizuj plugin rodokmen“.
- Codex standardně blokuje internet, takže by nešlo stahovat z archivů. Při zakládání projektu se vás proto zeptá,
  jestli ho smí pro složku rodokmenu povolit (#42, díky xsigik).
- Kontrola verze pozná i skill nainstalovaný v Codexu a poradí, jak ho aktualizovat.

**Dobré vědět**
- Hlídač sítě funguje jen v Claude Code. V Codexu brzdí stahování samotné nástroje.

## 0.13.0 – 22. 12. 2026

Nové archivy a databáze a společná paměť o farách a knihách. Formát dat se nemění. Nové nástroje se do projektu
dostanou při aktualizaci (Claude ji nabídne sám).

**Velké díky: Borda** za přípravu celého vydání – výběr příspěvků, jejich úpravy a testy (#302).

**Nové**
- Claude si pamatuje, do které fary která ves v které době patřila a za které roky jsou její knihy online. Ke knihám si
  píše, kde je rejstřík a na kterém snímku začíná který rok, takže příště otevře rovnou správné místo. Využijí to všechny
  vaše rodokmeny, proto je to mimo projekt, ve složce `.rodokmen_sdilene` ve vašem uživatelském účtu (#293, díky ondrajanak).
- Židovské matriky, kontrolní matriky a familiantské knihy na zayt.org (#291, díky filiptoth94).
- Sčítání lidu 1857–1921: návod, kde a jak ho v jednotlivých archivech najít. Západní Čechy (Porta fontium) jdou i bez
  prohlížeče. Ukázkový projekt má nově i zápis ze sčítání 1921 (#255, díky xkraust).
- Slovensko: sčítání 1930 na Slovakianě v prohlížeči (#199) a hroby na cintoriny.sk (#117, díky jozefizso).
- Oběti 2. světové války: databáze obětí holocaust.cz (#123), Arolsen Archives (#124) a zemřelí v Mauthausenu (#122).
  Holocaust.cz a Arolsen chtějí souhlas s podmínkami – Claude vám je ukáže, zeptá se a bez vašeho „ano“ nic nestáhne
  (díky srameko).
- Encyklopedie dějin města Brna: adresy, povolání a hroby (#121, díky srameko).

**Návody**
- Než Claude otevře první snímek, zjistí, do které fary ves v hledaném roce patřila.
- Co z holocaust.cz a Arolsenu smí na rodinný web: přepis s citací a odkazem ano, kopie karty z Arolsenu ne.

## 0.12.5 – 21. 12. 2026

Návody, dokumentace a drobnosti od přispěvatelů. Nic se nemění ve formátu dat ani šablony webu, projekty se aktualizují jako obvykle.

**Nové**
- Jednodušší instalace a aktualizace: stačí o ně požádat Clauda („Nainstaluj mi plugin rodokmen z…“), nebo použít
  jeden příkaz v terminálu (díky Borda).
- Doporučené modely: hlavní Claude Opus 5.6 (staré písmo čte výrazně lépe než Opus 5.5), pro pomocníky Sonnet 5.6.
- Přehled všeho, co jde nastavit (velikost a složka mezipaměti snímků, složka brzdy, cesta k `curl`), je
  v `docs/nastaveni.md` (díky AdamFiser).
- Návod ke sporným čtením: nejdřív je znovu projde silnější model ze snímků na disku, uživateli jde jen zbytek
  (díky ondrejcitek-star); u příjmení se vždy ověřuje první písmeno (ſſ × P, Sl- × K, díky svamberk).
- Nové prameny v návodech: písemnosti vrchnosti, zemské desky a databáze vodních mlýnů (díky mandmi92); FamilySearch
  ve vestavěném prohlížeči a sčítání lidu (díky zdenekhejl); SOA Třeboň čti v přiblížení a při varování
  archivu „Příliš mnoho požadavků“ přestaň (díky elhombreforestal).
- Kontrola dat počítá řádky deníku s ID jako `BA-1` a upozorní na opakovaná ID; návody k předání výzkumu a GEDCOM
  (díky vlapacek). eBadatelna hlásí, že čeká na další pokus (díky vlapacek).

**Opravy**
- Knihy úmrtí jdou do archivu po 75 letech od posledního zápisu, ne po 30 (§ 23 zákona 301/2000 Sb.); 30 let platí jen
  pro vydání jednotlivého zápisu na úřadě. Opraveno v návodech, v README i ve výpisu
  `ged_import.py` (díky jirihajek).
- README správně uvádí, že pražské matriky (AHMP) a ZA Opava jdou jen přes Claude in Chrome.
- Brzda zná limity krajských Krameriů (kramerius.cbvk.cz, kramerius.svkpk.cz); nový projekt ignoruje složky
  `.playwright-mcp/` a `dokumenty/originaly/` (díky jirihajek a vlapacek).
- Překlep ve větě o dotazech na uživatele (díky chrabros).

## 0.12.4 – 21. 12. 2026

Souhrn oprav, které do skillu přinesli přispěvatelé. Změny ve vytváření webu a v kontrole dat se projeví po aktualizaci
projektu (Claude ji nabídne sám).

**Velké díky: Borda** za přípravu celého vydání – výběr příspěvků, jejich opravy a testy (#302).

**Nové**
- Kontrola dat (`kontrola.py`) upozorní na prohozené rodiče (jméno ženy na čísle otce a naopak), osobu zapsanou
  dvakrát a předka, který by byl svým vlastním předkem. Strom a vějíř na webu jdou do 14. generace; vějíř se zvětší
  jen tomu, kdo tak vzdálené předky má (díky ochaloup).
- Mapa na webu ukazuje jen obce, kde osoba sama žila; kontrola vypíše všechny předky, kterým se obec určit nepodařilo
  (díky tomas-novak). Kdo chce na mapě i fary křtů a sňatků, nastaví ve `web.json` `"mapa_fary": true` (díky svamberk).
- Export webu je rychlý: po přidání jednoho rámečku se překreslí jen ten snímek, ne stovky velkých skenů (díky kukulich).
- Tabulky generací na stránce Předci mají stejné sloupce, i na mobilu (díky tomaskuthan).
- Hledání v Krameriu zřetelně označí neveřejná díla; jen veřejná ukáže s `--verejna` (díky dominikvoda, jirihajek a svamberk).
- Trvalé odkazy na snímky AHMP v novém tvaru a převod starých odkazů nástrojem `ahmp_odkaz.py` (díky ondrajanak).

**Opravy**
- Odkaz na snímek ARON otevře správný snímek, ne první (#18, díky dplachetka a ondrajanak); `aron_img.py odkazy --opravit`
  opraví starší odkazy v projektu.
- Snímky na čtení a přepis se stahují v plném rozlišení (#119, díky AdamFiser); když nejde stáhnout celý sken, záloha
  po dlaždicích zůstává poloviční, aby archiv nedostal 4× víc požadavků.
- Roky „* asi 1700“ na webu už nevypadají jako přesný rok a „* asi 1633 – † 1716“ neztratí úmrtí (#297, díky mosladil).
- Úmrtí „před 1740“ se na webu a ve vějíři ukáže celé, dřív z něj zbyl jen otazník (díky tomas-novak).
- Když archiv zastaví stahování, neodejdou už ani dotazy, které zrovna čekaly ve frontě (díky tomas-novak a svamberk).
- Kontrola hledá citlivé údaje i v hypotézách a deníku, které jdou také na web (díky tomas-novak).
- Export GEDCOM nespadne na stromě, kde je stejný předek zapsaný pod dvěma čísly a druhé číslo nemá řádek
  (díky pavelzbornik).
- Zamčená verze Vite 8.3.8 proti kritické zranitelnosti (díky MichalTichy).
- „Co hledáme“ ukáže štítek stavu i s datem v závorce („Otevřené (12. 11. 2026): …“) a nově také hypotézy.

**Návody**
- Těžké písmo může Claude dát přečíst i pomocníkovi na nejsilnějším modelu; jména a čísla ověřuje zvlášť (částečně #119).

## 0.12.3+mos.13 – 20. 12. 2026

**Nové**
- **Tištěná rodinná kniha** (z lunashirley/rodokmen-matrika 1.2.0, základ borisbosiak): `tools/kniha.py init`, pak
  `tools/kniha.py <varianta>` → PDF A4 pro kroužkovou vazbu. Části Tvoji nejbližší, Rody (stará mapa obce, dům, příběh,
  zápis z matriky), Kraj a doba (mapa s reliéfem, časová osa), Teď je řada na tobě (otázky pro rodinu); rodinné listy,
  rejstřík a prameny. Česká typografie (`sazba.py`), mapové podklady (`kniha_podklady.py`, `stara_mapa.py`), písma
  Newsreader a Hanken Grotesk (OFL). PDF tiskne Chrome, Chromium nebo Edge; s PyMuPDF (`pip install pymupdf`) se
  z textové vrstvy odstraní pomocné značky. Návod `reference/kniha.md`. Výstupy jsou mimo git (obsahují žijící).
- Ukázková rodina má podklady pro knihu (příběhy rodů, vzpomínky, domy, časová osa, kontext, mapy).
- Skill **rodokmen-animace** 0.3.1 (ochaloup): krátký kreslený film k dílu podcastu pro děti.

**Změny**
- `kramerius.py`: licence je u výsledku jen pro informaci, použití řeší uživatel. `snimek` zkusí stáhnout i neveřejné
  dílo; když ho server nevydá (403), dá odkaz do prohlížeče. Brzda `slusne.py` se nemění (403 u díla v Krameriu
  nebere jako blokaci).
- Šablona `.gitignore`: WAV jen pracovně (kromě animací a znělky), výstupy knihy mimo git; `pracovni` může být odkaz.

## 0.12.3+mos.12 – 20. 12. 2026

**Opravy**
- **Bezpečnost:** šablona webu drží Vite ve verzi 8.3.7 a vyšší (PR originálu #296). Starší Vite 8.3.0–8.3.6 má kritickou
  zranitelnost CVE-2026-140097: vývojový server dostupný ze sítě dovolí spustit cizí kód. Po aktualizaci projektu
  spusť ve `web/` `npm install`.

**Nové** (miloslavPansky)
- `tools/davka_zapisu.py pracovni/davka.json`: víc nálezů najednou (svazek, snímek, výřez, záznam, přepis, rámeček,
  odkaz z osoby), `--zkouska` jen vypíše příkazy; `vyrez.py --pripoj` pro zápis přes dvě stránky.
- `portafontium.py scitani-rada <archiv> <obec> <čp>`: týž dům ve všech sčítáních 1869–1921.
- `kramerius.py`: u každého výsledku licence (VOLNÉ / DNNT / TERMINÁL) a úryvky i z neveřejných děl; nové příkazy
  `tituly`, `stranka`, `licence`, `snimek` (stáhne jen volná díla). Nahrazuje omezení „jen veřejná díla“ z #168.
- Volitelný `data/dalsi_pribuzni.md` (vedlejší větve rodu) se exportuje do `web/src/generated/`.

**Podcast**
- Skill rodokmen-podcast 0.3.25 (ochaloup): namluvení v AI Studiu, kontrola čísel a slov „nevíme“, přepis úseku.

## 0.12.3+mos.11 – 15. 12. 2026

Rozšíření webu z forku arcao/rodokmen-skill, upravená pro tento fork.

Nové:
- **Vějíř předků od kterékoli osoby** – na stránce osoby tlačítko „vějíř předků“ (`/vejir/?od=<osoba>`).
- **Stránka osoby**: povolání, dům, kde žilo víc předků, zajímavosti, které o osobě píšou, a osa **Život** (věk jen
  u událostí osoby samé; události dětí a příbuzných jsou označené; co bylo po smrti, na ose není).
- **Statistiky**: povolání podle století, věkový rozdíl manželů, vzdálenost jejich rodných obcí, věk rodičů podle
  století, největší rodiny.

Opravy:
- Povolání kmotrů, svědků, sourozenců a dcer („kmotři Jan Novák, sedlák“) se už nepočítá osobě samé, ani ve Statistikách.
- Zápisy s datem ve tvaru `1856-09-21` se v rámci roku řadí správně.
- Narození zapsané jako „* a křest 16. 1. 1784“ a „* (křest) 2. 2. 1712“ web přečte.
- Počet dětí: dvojčata „Marina 1748 a Kateřina 1748“ jsou dvě děti, rok úmrtí dítěte se nepočítá jako další.
- Vějíř se vejde do okna i s dvouřádkovým menu. Prázdný řádek uvnitř tabulky v markdownu ji už nepřeruší.

Nepřevzato z forku arcao: pravidla soukromí (citlivé údaje o zemřelých na web bez dotazu), číslování generací o jednu
výš, schování poznámek pod tlačítko, vlastní číslování verzí.

## 0.12.3+mos.10 – 15. 12. 2026

Výzkumné postupy z forku borisbosiak/rodokmen-skill („rodokmen v2“, zčásti podle sliday/genealogy-research), český překlad
zčásti od lunashirley/rodokmen-matrika 1.1.0, upravené pro tento fork.

Nové:
- **`tools/pribuznost.py`** – stupeň příbuzenství manželů ve stromu (k dispensům); ztotožnění dvou osob jde vyzkoušet
  předem, bez zápisu do dat.

Návody:
- Kdy je „nenalezeno“ opravdu nenalezeno, pořadí kroků u zaseknuté větve, cesty k rodičům, podmínka domněnky předem
  (`metodika.md`).
- Jistota vazby na rodiče, „Slabá shoda“, zrušená spojení, věk starých lidí a okna pro hledání (`matriky.md`).
- Pomocníci: nejvýš 9 snímků a důkaz čtení (`pomocnici.md`). Další znaky blokace archivu (`SKILL.md`).

Opravy:
- FamilySearch: návod si odporoval – snímky se čtou jen v běžném prohlížeči, stahování skriptem z návodu zmizelo; přibyl
  opatrný denní limit (zkušenost jednoho badatele, ne oficiální číslo).

Nepřevzato: stahování celých knih kvůli rejstříku, obcházení limitu výsledků FamilySearch, `ledger.py`, práce ve více
konverzacích.

## 0.12.3+mos.9 – 15. 12. 2026

Nové (z PR originálu #201, Jiří Hájek; pravidla původně z #76/#77):
- **Časová návaznost** – `tools/chronologie.py` (volá ho `kontrola.py`) upozorní u přímých předků na nemožný věk rodičů, dítě
  po smrti rodiče, sňatek po úmrtí nebo věk přes 105 let. Ověřený neobvyklý údaj se odškrtne polem `overeno`.
- **`tools/datumy.py`** – čte přibližná data („asi 1760–64“, „před 1740“, „1805/06“) jako rozmezí.

Úpravy proti PR:
- bez `graf.py` a `rodiny.py`; `chronologie.py` umí i projekt mimo svou složku (`RODOKMEN_PROJEKT`).

## 0.12.3+mos.8 – 15. 12. 2026

Nové (z PR originálu #187, Brodek):
- **Zápis nálezu jedním příkazem** – `tools/nalez.py nahled|zapis vstup.json` udělá výřez, rámeček, zápis, přepis,
  odkazy u osob i řádek deníku; vstup ověří dřív, než cokoli zapíše.
- **`tools/denik.py`** – přidá řádek deníku se správným číslem a sloupci a najde rozbité řádky (volá ho i `kontrola.py`).
- **`tools/kontrola_dat.py`** – obsahové kontroly: roky v `y` × fakta, roky z cizích stromů u doložených osob, kandidátní
  zápis citovaný jako doklad, zastaralé poznámky, svobodný × vdovec.

Úpravy proti PR:
- rozpětí narození („* asi 1652–1657“) a přibližné roky už nedávají falešné upozornění; nástroje umí i projekt mimo svou
  složku (`RODOKMEN_PROJEKT`); bez `snimky.py` (prohlédnuté snímky eviduje `mapa_svazku.py`).

Opravy:
- `zapis.py` pozná vstup `{"klíč": {…}}` a odmítne víc položek najednou.

Návody:
- `matriky.md` – další typické pasti (ledig/Witwer, křížek v knize narozených, jméno po zemřelém sourozenci…),
  `portaly.md` – SOA Třeboň a Matricula.

## 0.12.3+mos.7 – 15. 12. 2026

Nové:
- **Rody ve větvích i na dalších stránkách** – každá osoba má na webu svůj nejužší rod ve větvi (po meči nebo jako
  manželka); podle něj třídí a barví stránky Jména, Místa a stránka obce, Domy, Doby a Časová osa. Na stránce osoby je
  štítek rodu ve větvi vedle hlavního rodu. Strom a vějíř zůstávají u hlavních rodů.
- Stránka Hledáme odkazuje na stránku Žádosti, když jsou v datech žádosti.

Opravy:
- **Statistiky – povolání:** přibyla slova obuvník, fotograf, elektrikář a latinské gazarius (chalupník); povolání se
  hledá i v zápisu o úmrtí („† 1778 …, sedlák“); osobě se už nepřipisuje povolání otce, manžela, syna ani hostitele
  (citace z matriky, text za „×“, „manželka sedláka“, „vdova po sedlákovi“, „podruhem u …“) ani „měšťanská škola“.
  Navrženo i do PR originálu (arcao/rodokmen-skill#1 → #243).
- **Roky osob:** „* asi 1700“ se ukáže jako „* ≈1700“ (dřív jako přesný rok, Statistiky ho počítaly jako doložený),
  „* asi 1633 – † 1716“ už neztratí rok úmrtí – `export_web.py` i vějíř. Navrženo do originálu (#297).

Návody:
- `reference/data.md` – tvar `"* asi 1700"` v poli `y`.

## 0.12.3+mos.6 – 14. 12. 2026

Nové:
- **Kronika jako časová osa** – `data/kronika.md` ve formátu `## datum | rod | titulek` se na stránce Kronika zobrazí
  jako osa uprostřed s daty a dobami (milníky z `doby.json`), události střídavě vlevo a vpravo, obarvené podle rodu;
  na mobilu jeden sloupec. Řádek `Zápisy:` dělá odkazy na zápisy. Starý formát (po liniích) funguje dál.
- Opraveno: „ß“ v adresách stránek (Rißner → `rissner`, dřív `riner`) – `export_web.py` i `export_domy.py` stejně.
- **Rody ve větvích** – `LINES` smí mít i čísla > 15 (předek, jehož dcera se přivdala do linie); rod po meči i s manželkami má vlastní stránku `/rod/<slug>/` a oddíl „Rody ve větvích“ na stránce Rody; barvu sdílí s kronikou a celým stromem. `kontrola.py` je přijímá.
- Kronika: filtr i **podle typu události** (narození a křty, sňatky, úmrtí, ostatní – z titulku nebo druhu zápisu).
- Kronika: **filtr podle rodu a století** (tlačítka nad osou, volba se pamatuje v adrese `#rod=…&st=…`, sudé/liché strany se přepočítají), datum `dnes` pro závěrečné „Co zatím nevíme“.
- `tools/kronika.py kontrola` – pořadí událostí, chybějící rok, neznámé klíče zápisů; kontrolu spouští i `npm run data`.

Návody:
- `reference/pribehy.md` – Kronika: formát časové osy a převod staré kroniky.

## 0.12.3+mos.5 – 14. 12. 2026

Rozšíření žádostí z PR originálu #87 (nabídnuto autorovi #87).

**Nové**
- `data/zadosti.md` má navíc sloupce **Kanál** (datová schránka, e-mail, pošta) a **Čeká na** (žádost se posílá až po
  odpovědi na jinou) a volitelný oddíl **Podrobnosti** (proč, co žádáme, souvisí, lhůta, poplatek, přílohy, nahrazeno).
  Starý formát tabulky funguje dál.
- `tools/zadosti.py`: `kontrola` (dvojí čísla, neexistující odkazy, e-mail a telefon v souboru, připomínka po 30 dnech, dvě otevřené
  žádosti na tutéž instituci bez vazby Čeká na)
  a `prehled` (poslat hned / čeká na jinou odpověď / odesláno).
- Volitelná stránka **Žádosti** (plán, závislosti, karty) při `web.json` → `"zadosti_na_webu": true`; koncepty,
  e-maily a telefony na web nejdou, žijící osoby bez jména.
- Návod: datová schránka jako rovnocenný kanál k e-mailu (koncept je pak čistý text, `mailto.py` netřeba).

## 0.12.3+mos.4 – 14. 12. 2026

Vlastní rozšíření forku (mosladil).

**Nové**
- Stránka **Kronika** (`/kronika/`) z `data/kronika.md` – všechny detaily ze zápisů po liniích a generacích; v menu
  a na rozcestníku Příběhy jen když kronika má obsah. Návod `reference/pribehy.md` → Kronika.

## 0.12.3+mos.3 – 14. 12. 2026

Další převzaté PR z originálu.

**Nové**
- Žádosti archivům a úřadům (#87): Claude napíše koncept žádosti, `tools/mailto.py` z něj udělá odkaz, který otevře hotový
  e-mail (Gmail, Outlook, Seznam; nic sám neodesílá); přehled poslaných žádostí v `data/zadosti.md` a připomenutí
  žádostí bez odpovědi po 30 dnech. Návod `reference/zadosti.md`.
- `tools/zayt.py` (#291): židovské a kontrolní matriky a familiantské knihy ze zayt.org – knihy podle obce, snímek, přehled jmen.
- AHMP (#285): nový tvar trvalých odkazů `permalink/<kniha>/<uuid snímku>` a převod starých (`tools/ahmp_odkaz.py`).

**Opravy**
- ARON (#284): odkaz na snímek otevře správný snímek (ID v pořadí TILE > PUBLISHED > THUMBNAIL).
- Export GEDCOM (#251): předek zapsaný jen v `SAME` bez vlastního řádku už export neshodí.
- `kramerius.py` (#168) hledá jen veřejná díla, `--vse` ukáže i neveřejná.
- Vějíř (#197) zůstane při přiblížení vycentrovaný.
- Překlep (#277).

**Návody**
- SOA Třeboň: čtení v přiblížení a varování „Příliš mnoho požadavků“ (#265); sporná čtení nejdřív projde silnější model
  (#279); Slovakiana – sčítací hárky 1930–1940 (#199).

## 0.12.3+mos.2 – 14. 12. 2026

Převzaté PR z originálu od Arcaa (stránky Jména #237, Časová osa #241 a Statistiky #243 už fork měl od Albi83).

**Nové**
- Web: stránka **Domy předků** (`/domy/` a `/dum/<obec>-<čp>/`, #242) – číslo popisné, ke kterému se váží aspoň 3 předci,
  kdo tu žil a časová osa domu; volitelná, v menu u Míst. Statistiky pak ukazují i část „Rodové domy“.
- Statistiky – počet dětí v rodině z faktu **`děti: Jan 1820, Marie 1822`** (#243). Nástroj `tools/deti.py <osoba>`
  větu navrhne z dětí a sourozenců v datech (`--zapsat`, `--vse`), `zapis.py fakt` přidá fakt k osobě,
  `kontrola.py` varuje před špatným tvarem.

## 0.12.3+mos.1 – 14. 12. 2026

Fork mosladil nad 0.12.3 se sloučenými rozšířeními z dalších forků (podrobně ve [FORK.md](FORK.md)).

**Nové**
- Web (Albi83): stránky Strom (vývod a rozrod), Místa, stránka každé obce, Osm rodů, rozcestník Příběhy, Kalendář, Jména,
  Časová osa, Statistiky, Doby a události, přepínač žijících; nástroje `mezery.py`, `dnes_domy.py`
- Celý strom na `/cely-strom/`, další příběhy (`web.json → dalsi_pribehy`), portréty osob, lokální knihovna svazků,
  `fronta.py`, `kmotri.py`, `oprav_odkazy.py` (jandadik)
- `mapa.py`, `listovani.py`, `bernirula.py`, `mapa_svazku.py`, `digiarchiv.js`; Porta fontium: sčítání lidu
  (`portafontium.py scitani`) a kroniky; příběhy rodin z `data/rodiny.md` (miloslavPansky)
- Skill rodokmen-podcast 0.3.11 (ochaloup)

**Opravy**
- `kontrola.py`: prohozený otec a matka, osoba zapsaná dvakrát, čp. z pozemkové knihy; vějíř do 13. generace,
  strom u předků zapsaných dvakrát (ochaloup)
- Hlídač sítě u WebFetch čte adresu přes urlsplit (jandadik)
- Verze forku s libovolnou příponou (`+mos.N`); u forku v gitu rada k aktualizaci přes `git merge upstream/main`

## 0.12.3 – 9. 12. 2026

**Nové**
- Gruntovní (pozemkové) knihy a urbáře SOA Plzeň a okresních archivů kraje (Klatovy, Domažlice, Tachov…) na Porta
  fontium stahuje Claude nástrojem `portafontium.py` v plném rozlišení, stejně jako matriky – stačí adresa knihy
  z prohlížeče. Nečte je tak ze zmenšeného snímku okna, kde se písmo slévá.

**Návody**
- Husté písmo gruntovních knih 18. století (hnědý inkoust na šedém papíře) čte Claude z úzkých pruhů po 3–4 řádcích
  v šedé se zvýšeným kontrastem; na zkušebním zápisu z Kolince (1779) to zvedlo přečtený text z poloviny na dvě
  třetiny (částečně #119).

## 0.12.2 – 9. 12. 2026

**Návody**
- Když se zápis nedaří přečíst (hodně „[…]“, nečtená jména a obce), Claude nejdřív zjistí příčinu – rozlišení
  snímku, kontrast, písmo, chybějící kontext – a zkusí ji odstranit: čte po výřezech, snímek okna prohlížeče
  dělá až po přiblížení, vybledlé písmo s kontrastem. Když to ani tak nejde, napíše, co přečetl, proč zbytek ne
  a co pomůže (plné rozlišení, obec, hledané jméno) – platí i pro jediný obrázek poslaný k přečtení (částečně #119).

## 0.12.1 – 2. 12. 2026

Opravná verze **exportu do GEDCOM** (MyHeritage, Gramps) a jednotný zápis faktů. Do místa události se dostávalo
jméno partnera (např. „Týniště Dorota, Česko“), do příčiny úmrtí věk nebo poznámka („58 let“) a osoba bez
jakéhokoli roku se vyvážela celým jménem, i když mohla žít. Kdo už rodokmen importoval, ať si v cílovém stromu
zkontroluje **místa sňatků, příčiny úmrtí a nejbližší příbuzné bez roků** – nový export je tam sám neopraví.

**Nové**
- Jednotný tvar faktů `značka datum místo, doplněk` – doplněk vždy za čárkou: u sňatku partner
  (`× 1919 Ústí nad Orlicí, Josefa Pokorná`), u úmrtí příčina výslovně s „příčina:“ (`† 1850 Holice, příčina: cholera`).
  Stejný zápis se ukazuje na webu. Ukázkový projekt je v novém tvaru.
- `kontrola.py` vypíše starší zápisy bez čárky s navrženou opravou a sňatky s místem, které není v `mista.json`;
  Claude je opraví v datech, u nejasných se zeptá. Příčinu úmrtí z posledních ~100 let hlásí jako citlivou (na web
  jen se souhlasem).
- Export nehádá: sňatek, u kterého nejde poznat, kde končí obec, vyváží bez místa (text v poznámce); příčinu úmrtí
  vyplní jen u „příčina: …“, ostatní doplňky jsou poznámky. Obojí na konci vypíše, aby je Claude v datech opravil.

**Opravy**
- Export GEDCOM:
  - Jméno partnera se z místa odebere i tehdy, když je ve faktu jen křestní jméno nebo jiný tvar („Dorota“ ~ „Dorothea“,
    „Novák“ ~ „Nováková“); sňatek se pak i správně přiřadí rodině – dřív zůstal jen poznámkou u osoby.
  - Osoba bez jakéhokoli roku: rok narození se odhadne podle potomků; výchozí osoba, rodiče a prarodiče bez roků
    jsou chránění, stejně jako „† ?“ u člověka narozeného nedávno. U nedávno zemřelých se nevyváží ani poznámka
    v závorce u úmrtí (mohla v ní být příčina).
  - Data: měsíce slovy (`14. února 1890`), nejisté čtení (`21. (?) 11. 1837`, `1720?`, `1913(?)`), rozmezí `1890–1895`,
    `před 1785;`; věk za datem (`† 1972, 84 let`) se k datu nepřilepí; neexistující den (`31. 9.`) zůstane jako text
    a export ho vypíše.
  - Číslo domu i ve tvaru `č. 23` a `čp. 5/57` jde do adresy; `Praha-Podskalí` je místo „Podskalí, Praha“; víceslovné
    obce („Horní Branná“, „Nový Hradec Králové“) už nenechávají zbytky názvu v poznámkách.
- Import stromu (`ged_import.py`) zapisuje do faktů jen obec (okres a stát doplní `mista.json`) a partnera za čárkou;
  okres a stát ze starších importů export pozná a nedá je do poznámky ani do příčiny úmrtí (částečně #143).

**Návody**
- `data.md` a šablona `osoby.py`: tvar faktů s čárkou a „příčina:“. Před exportem do GEDCOM spustit kontrolu, opravit
  tvar faktů a projít výpisy exportu (sňatky bez místa, úmrtí bez „příčina:“).

## 0.12.0 – 30. 11. 2026

Hlavní změny: **web s přihlášením i na běžném hostingu s Apache** (FTP, NAS) a **šetrnější práce s archivy
v prohlížeči** – delší pauzy, opatrný limit MZA a žádné obcházení blokace.

**Nové**
- Web na vlastním hostingu s Apache (webhosting přes FTP/SFTP, NAS Synology Web Station): `npm run pripravit-apache`
  sestaví web i s přihlašovací bránou `.htaccess` (rodinná otázka jako na Cloudflare). Když hosting `.htaccess`
  nepodporuje, vrátí chybu, ne otevřený web; `npm run overit -- --url …` po nahrání ověří, že brána funguje.
  Dřív byl web nahraný přes FTP otevřený komukoli.
- Hlídač sítě (volitelný) nově zamítne i čtení webu archivu přes WebFetch – šlo mimo brzdu. Jiné weby (Wikipedie,
  mapy) pustí.

**Opravy**
- Windows: brzda pozná odpověď 429 i u příkazu `curl` s vlastním `-w` (dřív archiv nezastavila) a `npm run overit`
  nepadá s chybou Node (#254, díky Tomáši Krausovi).

**Návody**
- Prohlížeč: mezi stránkami archivu aspoň 10 s, výslovným krokem čekání (v Claude in Chrome i v Playwrightu), stránky
  s náhledy jen výjimečně, žádní pomocníci v prohlížeči.
- MZA: počítat jen s 10–15 snímky denně (limit je na IP adresu), 15 s mezi snímky; po blokaci aspoň den pauza
  a nikdy jiná síť, VPN ani mobilní data – to platí obecně pro všechny archivy.
- SOA Třeboň: nové podmínky použití a postup, jak s nimi pracovat; FamilySearch jako jiná cesta ke knihám Třeboně;
  fara malé obce v „Historické údaje“; oprava souřadnic přiblížení v Claude in Chrome (#258).

## 0.11.1 – 25. 11. 2026

Opravná verze: drobné opravy nástrojů a nový pomocník pro skok na folio v knize.

**Nové**
- `folio.py` – ze 2–3 dvojic snímek=folio, které už v knize znáš, odhadne snímek pro hledané folio nebo stranu
  (`--pagina`); zvládne i knihy, kde se posun mezi foliem a snímkem mění oddíl od oddílu (knihy po vsích, vlepené listy).

**Opravy**
- `vyrez.py` odmítne vstup, který je zároveň jeho výstupem (`zdroje/<klíč>.jpg`) – dřív ho přepsal výřezem a další
  oprava ořezávala už oříznutý obrázek.
- `mista.py` při chybě geokodéru (HTTP 5xx, 629, výpadek sítě) jednou počká a zkusí to znovu; když to nepomůže, uloží
  místa dohledaná do té doby a skončí jednou srozumitelnou větou místo výpisu chyby. Malou osadu, kterou OpenStreetMap
  nenajde, přidá `mista.py pridej "Název" --souradnice 49.6512,15.2031`.

**Návody**
- Upřesňující úpravy v `portaly.md` a `matriky.md`.

## 0.11.0 – 24. 11. 2026

Hlavní změny: **export rodokmenu do GEDCOM** (i do vlastního stromu na MyHeritage) a nový postup pro **ZA Opava
a AHMP Praha**, které nástroje ani Playwright nepouštějí – čtení v Claude in Chrome, celý snímek z mezipaměti
prohlížeče.

**Nové**
- Export do GEDCOM 5.5.1 (`tools/ged_export.py`) – osoby, zápisy s citacemi a výřezy, svazky, místa i dokumenty;
  ZIP s obrázky, nebo rozbalená složka pro Family Tree Builder (cesta do MyHeritage i s obrázky). Žijící a nedávno
  zemřelí jsou jen „Žijící / Chráněná osoba“, pokud uživatel výslovně nechce jinak. Claude export nabídne sám,
  když zmíníte MyHeritage, Ancestry, Geni nebo test DNA (#246, #33; díky Tomáši Krausovi).
- Sloučení s vlastním stromem na MyHeritage: osoby si pamatují ID z importovaného stromu a `ged_export.py --rozdil`
  vyveze jen nové předky a místa napojení, s přehledem ke kontrole před importem do Family Tree Builderu (#247).
- `cache.py z-chromu` složí celý snímek ZA Opava nebo AHMP z dlaždic, které si prohlížeč snímků sám načetl do
  mezipaměti Chromu – archiv nedostane žádný dotaz navíc.

**Opravy**
- Brzda už nezastaví Českou digitální knihovnu (`api.ceskadigitalniknihovna.cz`) kvůli 403 u neveřejného díla.
- `ahmp_scan.py` a `ahmp_search.sh` po sobě mažou dočasné složky – v `/tmp` jich dřív zůstávaly tisíce (#220).
- `napady.py` už nebere datum zdroje v závorce za datum události („dožil se 131 let“).
- Hlídač sítě pozná i `python3.11` a podobné.
- `policie_prihlasky.py` najde i karty s příponou `.JPG`.

**Návody**
- **ZA Opava:** jen v Claude in Chrome (Playwright od listopadu ochrana proti robotům nepustí). Čtení ze snímku
  obrazovky přiblíženého zápisu, celý snímek volitelně z mezipaměti prohlížeče. Tlačítko „Uložit obrázek“
  v badatelně nefunguje (chyba na straně archivu).
- **AHMP Praha:** starý katalog katalog.ahmp.cz archiv 30. 11. 2026 ukončuje – do té doby fungují nástroje, pak nový
  Archivní katalog digi.ahmp.cz jen v Claude in Chrome (stejný postup jako ZA Opava).

## 0.10.2 – 16. 11. 2026

Opravná verze: bezpečnější založení a aktualizace projektu, správný požadavek na Node a pravidla, aby chybné „není
tam“ od pomocníka neschovalo předka.

**Opravy**
- Založení a aktualizace projektu už nemůžou zapsat mimo projekt, když je `.claude/` nebo `.skill_verze` symbolický
  odkaz jinam (#193). Komentář v hlídači sítě, který skener Hermes Agent mylně bral jako nebezpečný kód, je
  přeformulovaný.
- Web potřebuje Node 22.12 nebo novější (Astro 7) – návod chtěl jen Node 20 a s ním web nešel sestavit. `npm run data`
  teď starší Node hned srozumitelně ohlásí.
- `kontrola.py` upozorní na hypotézu (`HYPOTEZY`) zapsanou jinak než `dict(…)` – export webu na ní padal.
- Brzda už nezastaví celý Kramerius na hodiny kvůli HTTP 403 u neveřejného díla (OCR, stránky, obrázky) – to není
  blokace, dílo jen není volně dostupné.

**Návody**
- Záporný výsledek pomocníka („prošel jsem snímky 20–60, není tam“) Claude přijme jen s dokladem – první a poslední
  jméno a data z každého snímku, čtené ve zvětšení – a v deníku rozliší úsek prošlý s dokladem a jen orientačně.
  Chybné „není“ dřív mohlo předka schovat natrvalo.

## 0.10.1 – 13. 11. 2026

Hlavní změna: **ZA Opava a SOA Praha omezily automatizovaný přístup.** ZA Opava od listopadu nepouští nástroje ani
k obrázkům a na úvodní stránce upozorňuje na limity provozu. SOA Praha oznámila „automatizovaná bezpečnostní opatření
a limity“ v eBadatelně. Obě badatelny dál fungují v prohlížeči tempem člověka – ověřil jsem to 13. 11. – a návody
podle toho upravil. U Opavy je nově doporučený prohlížeč Playwright, protože jen v něm jde uložit celý snímek.

**Nové**
- ZA Opava: celý snímek přes Playwright. Prohlížeč snímků stránku sám přiblíží a projde, úryvek z dlaždic, které
  přitom načetl, složí celý snímek – archiv nedostane žádný dotaz navíc a snímek se dál čte z disku. Uloží se do
  sdílené mezipaměti, takže se stejný snímek podruhé neotvírá (#191).
- `zapis.py --prepsat` nahradí položku celou, i když náhrada některá pole nemá.

**Opravy**
- ZA Opava: `soal_zoomify.py` pro Opavu skončí srozumitelnou hláškou s náhradním postupem a brzda skripty na archiv
  zastaví – dřív končil výpisem chyby na HTTP 404 a návod ho pořád doporučoval (#191). Pro SOA Litoměřice nástroj
  funguje dál.
- Lokální web: `npm run nahled` už nehlásí „Another astro preview server is already running“, když běží náhled, který
  pustil Claude (#186).
- `zapis.py` už tiše nepřepíše existující položku kratší verzí – když by se ztratila pole (třeba podrobný seznam obcí
  svazku), nic nezmění a vypíše je.
- `kontrola.py` nově upozorní na překlad uložený pod jiným klíčem než `cs` (na webu se nezobrazil), na rodinný
  dokument bez výřezu (na webu chyběl) a na chybně zapsanou položku `ISSUES`, na které spadl export webu.
- `napady.py` nebere „† před 6/1919“ jako úmrtí v roce 1919 – už nevymýšlí španělskou chřipku ani dlouhověkost.
- `ramecek.py` bez výřezu nespadne a nic nezapíše; `anno_snap.py` srozumitelně ohlásí, že dotaz v čísle novin nemá shodu.
- Kontrola nové verze najde skill nainstalovaný k účtu v aplikaci Claude desktop i z kopie v projektu.

**Návody**
- SOA Praha: co dělat, když eBadatelna omezí i prohlížeč – skončit a čtení předat uživateli (#190).
- ZA Opava: denní limit asi 50 snímků (po prvním odmítnutí ten den skončit), „Server Exception“ hned po CAPTCHA
  limit není, žádné `fetch` na stránce. Matriky ZA Opava a pozemkové knihy Opavy a Olomouce jsou i na FamilySearch
  v plném rozlišení – jak svazky spárovat a proč nikdy nepočítat s odhadnutým posunem snímků.

## 0.10.0 – 10. 11. 2026

Hlavní novinka: **přepracované návody.** SKILL.md, který Claude čte v každém sezení, je o třetinu kratší – podrobnosti
k instalaci a importu stromu jsou v samostatných návodech, které čte, až je potřebuje. Anglickou metodickou příručku
nahradila česká `metodika.md`: spojování záznamů, ztotožnění osob, co dělat, když se hledání zasekne, a prameny
na Slovensku, v Rakousku, Polsku, Německu a Maďarsku. Pravidla, na kterých stojí kvalita, zůstala beze změny.

**Nové**
- Dva rodokmeny na jednom účtu Cloudflare: název webu jde nastavit v `web.json` (`cloudflare.web`, výchozí zůstává
  „rodokmen“). Nasazení nově nepřepíše web jiného projektu – když na účtu web stejného jména už je, zastaví se a poradí.
- Úvodní stránka webu na mobilu ukazuje jen vějíř (dřív vějíř i rodokmen pod sebou).
- Vějíř: přibližování kolečkem je úměrné posunu, takže na touchpadu notebooku už neskáče (#165).
- `zapis.py odkaz` přidá k osobě v `osoby.py` odkaz na zápis bez rizika rozbitých uvozovek.
- Staré mapy z archivu ČÚZK: návod na ostrý výřez vsi z indikační skici ve vysokém rozlišení.

**Opravy**
- Windows: zápis dat přes vstup (`zapis.py … -`) už tiše nerozbíjí češtinu; nasazení na Cloudflare funguje i ze složky
  s mezerou v cestě a kontrola soukromí webu na Netlify konečně proběhne. Prosím o zpětnou vazbu, na Windows jsem to
  zkoušel jen nepřímo.
- Brzda proti zablokování archivem chytí i adresu bez `https://`, víc adres nebo rozsah `[1-200]` v jednom `curl`
  a vlastní výpis stavového kódu – dřív tudy mohly odejít dávky dotazů a odmítnutí archivu nezastavilo další.
- ZA Opava: snímky se stahují pomaleji a při odmítnutí se nástroj zastaví místo opakování – po několika snímcích
  rychle za sebou archiv blokoval.
- Hlídač sítě nezamítá nevinné příkazy (text v uvozovkách v commitu nebo poznámce, `grep` vedle Pythonu).
- Export webu nespadne na zástupné osobě bez jména, na opakovaném předkovi odkazujícím na neznámou osobu, na dokumentu
  bez popisu ani na číselné odpovědi na přihlašovací otázku; dva rody stejného jména se na webu objeví oba.
- Import rodinného stromu (GEDCOM) zvládne soubory v UTF-16 a sdílené poznámky a nezasekne se na chybě ve stromu.
- `mista.py pridej` s novým dotazem obec znovu vyhledá – oprava stejnojmenné obce na mapě (#167).
- Matricula: prošlý odkaz už neuloží chybovou stránku jako snímek.
- Soubory dat s neviditelnou značkou BOM z Windows (Poznámkový blok, PowerShell) už nástroje neshodí.
- Nástroje na `--help` a bez argumentů vypíšou nápovědu místo pádu (#157).

**Návody**
- Matriční úřad: zápis starší 100 / 75 / 30 let vydá komukoli i ze svazku, který je ještě na úřadě; mladší jen rodina
  (§ 25b zákona o matrikách). Na Slovensku platí jiná pravidla (#150).
- Pozemkové knihy jsou online i u SOA Třeboň a ZA Opava; doplněný slovníček latinských a německých výrazů.
- Starší projekt se zapnutým hlídačem sítě se o nové verzi dozví i tehdy, když hlídač kontrolu zamítne.

Děkuji všem za podrobné poznámky z praxe a za hotové návrhy oprav.

## 0.9.2 – 7. 11. 2026

**Opravy**
- Kontrola nové verze z 0.9.1 u některých lidí neproběhla: hlídač sítě ji zablokoval (teď pustí skript, který se ptá
  jen GitHubu) a kopie nástroje v projektu nenašla nainstalovaný skill (teď ho najde, a když ne, netvrdí „aktuální“).
  U ručně nakopírovaného skillu radí stáhnout novou verzi z GitHubu místo příkazů pro plugin (#136).
- Windows: hlídač sítě se po aktualizaci projektu nemusel spustit – v nastavení byl jen příkaz `python`, který
  v prostředí Claude Code může vést na nefunkční zástupce z Microsoft Store. Teď je tam vždy plná cesta k Pythonu.
- `npm install` ve `web/` už nehlásí závažnou zranitelnost (knihovna `undici`, používá ji jen sestavení webu).

**Návody**
- MZA Brno: snímky přes Playwright, ne vestavěný prohlížeč Claude desktop (dostává 403 i po pauze). Bílý snímek
  s chybou 403 je blokace, ne pomalé načítání – Claude přestane a řekne to (#147).

Děkuji všem za rychlá hlášení e-mailem i na GitHubu.

## 0.9.1 – 6. 11. 2026

**Nové**
- Kontrola nové verze i proti GitHubu: Claude na začátku konverzace zjistí, jestli nevyšla novější verze, než je
  nainstalovaná (nejvýš jednou denně), a poradí, jak skill aktualizovat. Dřív to poznal, jen když se kopie skillu
  aktualizovala sama, a to se u některých instalací děje se zpožděním hodin až dnů (#98).

**Opravy**
- Aktualizace projektu odmítne starší kopii skillu, než ze které projekt vznikl – projekt se tak nevrátí ke staré verzi.

## 0.9.0 – 6. 11. 2026

Hlavní novinka: **rodinný web se nově zveřejňuje na Cloudflare.** Nasazování i přenos jsou zdarma bez limitu,
takže web jde aktualizovat kdykoli (bezplatný Netlify vystačí jen na zhruba 20 nasazení měsíčně).

**Nové**
- **Zveřejnění na Cloudflare (výchozí).** Uživatel si jen založí účet a v prohlížeči klikne na „Allow“, zbytek
  udělá Claude: navrhne adresu podle rodu (`https://rodokmen.novakovi.workers.dev`), předem ověří, že je volná,
  a web nasadí příkazem `npm run nasadit-cloudflare`. Rodinná otázka chrání stránky i fotky, kontrola po nasazení
  počká, až se nová adresa rozšíří, a ověří, že web bez přihlášení ukáže otázku (#50, #67).
- Kdo má web na Netlify, nic měnit nemusí – `npm run nasadit` funguje dál. Claude teď ale po zveřejnění nenasazuje
  po každém kole, jen na pokyn nebo jednou na konci sezení, a hlášku „Forbidden“ vysvětlí jako vyčerpané kredity (#54).

**Opravy**
- Vlastní server (Docker, CapRover): nginx kvůli přihlašovací otázce vůbec nenastartoval (chyba 502), u otevřeného
  webu padal na dvojí `default`. Image je nově `nginx:stable-alpine` (#56, #61).
- Odpověď na přihlašovací otázku jen z azbuky nebo symbolů: nasazení teď řekne proč, místo „není odpověď“.
- Hlavička `SKILL.md` je platný YAML – hlásil ji jako chybnou GitHub i GitHub Copilot (#131).
- Indikační skici stabilního katastru: v budově je červeně číslo popisné a černě číslo stavební parcely, ne
  naopak (#132).

**Návody**
- Vlastní server: úklid starého image po přestavbě, příprava webu bez Node.js, přihlášení jen přes https,
  za reverse proxy subdoména místo podadresáře.

Děkuji všem, kdo poslali poznámky a opravy – hlavně za zkušenosti s Cloudflare a Dockerem.

## 0.8.2 – 5. 11. 2026

**Opravy**
- SOA Plzeň (Porta fontium): nástroje se ptají nejvýš jednou za 10 sekund, jak archiv žádá ve svém robots.txt.
  Stahování je pomalejší, hlavně mapa knihy (#129).

## 0.8.1 – 5. 11. 2026

V dnešním vydání jsem se zaměřil na nejčastěji hlášené problémy a vylepšení.

**Nové**
- Porta fontium: `portafontium.py obec "<obec>"` vypíše všechny knihy obce seskupené podle fary a seřazené podle let.
  Je z toho vidět i přechod obce mezi farami a stejnojmenné obce jiných far.
- FamilySearch: snímek z přihlášeného prohlížeče (Playwright) jde uložit do mezipaměti a do projektu v plném
  rozlišení (`cache.py uloz`) a dál normálně vyříznout. Nový postup pro **Slovensko**: najít faru v katalogu,
  zjistit, do kdy jsou knihy natočené (často jen do 1895), a jak pracovat s neúplným indexem.
- Vybledlé snímky: `vyrez.py` a `overit.py` mají přepínač `--kontrast`. Bledá stránka se už nemá prohlásit za prázdnou.
- Vojáci 1. světové války: `anno.py --ztraty` hledá jen v rakouských seznamech ztrát (pluk, domovská obec, ročník,
  raněn/zajat/padl).
- Netlify: po `npm run nasadit` se web sám otevře bez přihlášení a pozná, jestli ho místo rodinné otázky chrání
  přihlášení k Netlify (ochrana týmu u nových webů). Vypíše, jak ji vypnout. Ručně `npm run overit`.

**Opravy**
- Brzda se zastaví i tehdy, když archiv přijme spojení, ale neodpovídá (noční výpadky). Dřív každé volání čekalo
  přes dvě minuty.
- `anno.py`: filtr podle listu (`ANNO_TITLE`) vracel vždy 0 výsledků.

**Návody**
- ZA Opava: detail svazku neotvírat přímou adresou (ukáže jiný svazek), raději trvalým odkazem `permalink?xid`.
  Vestavěný prohlížeč aplikace Claude archiv odmítne, okno aspoň 1400×900, CAPTCHA řeší uživatel.
- SOA Litoměřice: hledání přes pole Místo, vyzkoušený úryvek pro adresy snímků, jak poznat blokaci.
- MZA: sčítací operáty 1857–1921 (jen v prohlížeči). Nástroj na stahování snímků z MZA nebude, archiv to zakázal.
- Claude in Chrome: výstup JavaScriptu s adresou rozšíření zablokuje – jak to obejít.
- Svazky „dosud uložené na matričním úřadě“, knihy řazené po vsích (neúplný popis, samostatné knihy vsí, pasti
  rejstříků) a posun mezi číslem v rejstříku a snímkem.
- Mapy stabilního katastru: jak se dostat k indikační skice a jak ji číst.
- Výpadky archivů: co dělat, když archiv večer nebo v noci neodpovídá.

Děkuji všem, kdo poslali zkušenosti e-mailem.

## 0.8.0 – 4. 11. 2026

Bezpečná aktualizace projektu (vlastní úpravy zůstanou), rychlé stahování z ARONu a přesnější kontrola dat.

**Nové**
- Aktualizace projektu už nepřepisuje vlastní úpravy webu a nástrojů. Projekt si pamatuje šablonu, ze které vznikl,
  a při aktualizaci každý soubor buď přepíše (neupravený), nechá (šablona se nezměnila), nebo sloučí obě změny.
  Kde to nejde, nechá soubor beze změny a Claude s vámi projde, co je nového a co je vaše úprava. Projekt ze starší
  verze se při první aktualizaci přepíše jako dřív, ale původní soubory (nově i `tools/`) zůstanou v záloze
  v `pracovni/` (#79, PR #88).
- ARON: snímek se stahuje celý jedním požadavkem (jako tlačítko „stáhnout“) místo desítek dlaždic. Stránka, která
  trvala minuty, je tu za sekundu, v plném rozlišení přesně původní sken. Zmenšení a výřez se dělají z disku a další
  výřezy téže stránky už archiv nezatěžují.
- `kontrola.py` hlásí sňatek, který nejmenuje partnera z rodokmenu (druhý sňatek vdovce u první ženy), a číslo domu,
  které žádný citovaný zápis nedokládá (#80, PR #86). U předků bez obce na mapě ukáže slova, která vypadají jako obec
  (#81).

**Opravy**
- `mista.py` hledá jen sídla – už nenajde bar nebo kadeřnictví stejného jména – a varuje, když je nové místo přes
  50 km od ostatních (stejnojmenná obec jinde) (#81, PR #85).
- Mezipaměť obrázků ukládá jen celé obrázky: přerušené stažení se neuloží a zkrácený snímek se stáhne znovu.
- Aktualizace projektu neslučuje `package-lock.json`, vezme nový.

**Návody**
- SOA Třeboň: nástroj `trebon.py` je na žádost archivu odstraněn (licence DigiArchivu nepovoluje stahování
  snímků skripty, #91). Matriky se čtou v prohlížeči jako dosud.

Aktualizaci projektu napsal pavelzbornik (PR #88), stejně jako opravu `mista.py` (PR #85) a nové kontroly
(PR #86). Děkuji i všem, kdo poslali zkušenosti e-mailem.

## 0.7.0 – 3. 11. 2026

Sdílená mezipaměť obrázků: každý snímek se z archivu stáhne jen jednou. A kontrola, která nenechá prázdné rody a mapu.

**Nové**
- Mezipaměť obrázků pro všechny projekty na počítači (`~/.cache/rodokmen_snimky`, nejvýš 5 GB, staré se mažou
  samy). Snímek nebo dlaždici, kterou už nějaký nástroj stáhl, vezme příště z disku bez dotazu na archiv. Porta
  fontium dělá výřezy a náhledy z uloženého snímku. Kolik se ušetřilo, ukáže `cache.py stav` (#71, PR #60).
- eBadatelna (SOA Praha): snímek načtený v prohlížeči se uloží do mezipaměti a dál se čte z disku. Při návratu
  ke snímku (rejstřík, opakované čtení) už archiv nedostane žádný dotaz. `cache.py uloz … --nahled x.jpg` uloží
  snímek a rovnou udělá náhled 1600 px.
- `kontrola.py` hlásí známé pradědečky a prababičky (8–15) bez rodu v `LINES` a doložené předky, jejichž obec
  chybí na mapě. Upozornění, že je čas napsat příběh rodu, přijde i bez vyplněných rodů.

**Opravy**
- Hlídač sítě už nezamítá heredoc, který jen obsahuje text „import http.client“ v řetězci.
- `aron_img.py` si vytvoří výstupní složku sám.

**Návody**
- MZA: listovat v otevřené stránce (návrat je z mezipaměti prohlížeče), stránku neobnovovat. SOA Třeboň stahuje
  při každém zobrazení snímku všechno znovu – přečíst všechny potřebné zápisy najednou.
- Fáze 2: rod do `LINES` hned, jak je znám pradědeček nebo prababička, a každou novou obec do mapy.
- `matriky.md`: náboženství dětí ze smíšených manželství, jiné křestní jméno než v dospělosti, jméno opravené
  v zápisu, ale původní v rejstříku.

Mezipaměť navrhl MarekLu (#71) a první verzi napsal AdamFiser (PR #60). Děkuji i všem, kdo poslali zkušenosti
e-mailem.

## 0.6.4 – 3. 11. 2026

SOA Praha jen přes prohlížeč, orientace v knihách řazených po vsích, opravy nástrojů.

**Nové**
- SOA Praha (eBadatelna) od 2. 11. nástroj rodokmen zakazuje (robots.txt, HTTP 403). Skill proto čte středočeské
  matriky a archiválie jen v prohlížeči eBadatelny: výřez zápisu vykreslí ze snímku, který prohlížeč už načetl,
  a uloží snímek obrazovky. `ebadatelna.py` je zatím vypnutý (kromě odkazů) a brzda skripty na soapraha.cz
  zastaví (#72).
- Nástroj `mapa_knihy.py` pro knihy řazené po vsích: horní pruhy každého N-tého snímku pod sebou (stavba knihy
  na jednom obrázku) nebo sloupec se jmény z několika snímků vedle sebe. ARON, Porta fontium, AHMP, nebo
  z uložených snímků obrazovky (#12).
- Brzda: `slusne.py zastav <web>` – když archiv odmítne prohlížeč, stopka platí i pro skripty a pomocníky.

**Opravy**
- Policejní přihlášky: když portál přiškrtí přístup, umí vrátit kartu úplně jiné osoby. Nástroj teď ověří,
  že karta patří k hledání, jinak skončí chybou a nic neuloží. Brzda pro digi.nacr.cz 1 dotaz za 4 s.
- Vějíř: předek, který je v rodokmenu dvakrát, má na obou místech celou větev předků (#31). Velký plakát
  na pomalejším počítači už nehlásí falešnou chybu.
- Import GEDCOM z MyHeritage: český znak rozdělený na konci řádku se už nerozbije.
- `aron_img.py`: méně souběžných stahování (na macOS padal překlad adres), srozumitelné hlášky u svazku bez
  snímků, neexistujícího svazku a výpadku certifikátu ARONu; bez argumentů vypíše nápovědu (stejně
  `kramerius.py`).
- `kontrola.py`: žádné falešné poplachy u „nejsou dluhy“ a u data dovětku.
- `overit.py` si vytvoří výstupní složku sám.

**Návody**
- Čtení v prohlížeči: tempo 5–10 s mezi stránkami, jeden prohlížeč na archiv, při 403/429/503 hned skončit;
  když nejde ani prohlížeč, pošle snímky obrazovky uživatel.
- `matriky.md`: knihy řazené po vsích – nejdřív popis knihy a rejstřík, mapa knihy, montáž sloupců, pasti.
- MZA: doména actapublica.eu archivu nepatří.

Blokaci eBadatelny nahlásil george190321 (#72), chybu vějíře michalspondr (#31). Děkuji i všem, kdo poslali
zkušenosti e-mailem.

## 0.6.3 – 3. 11. 2026

Opravy po hlášeních z praxe.

**Opravy**
- Brzda: `slusne.py curl` se bez `-A` představí stejně jako nástroje. Porta fontium výchozí „curl“ odmítá (403)
  a brzda to brala jako zablokování archivu.
- SOA Litoměřice změnil koncem října cesty k obrázkům – `soal_zoomify.py` je potřeba dávat celou adresu
  obrázku (návod upraven).

**Návody**
- Příprava (Fáze 0): na macOS ověřit https – Python z python.org po instalaci nemá certifikáty.
- Prohlížeč pro Clauda: jak nainstalovat doplněk Playwright (README a příprava).
- Archivní mapy ČÚZK na nové adrese ags.cuzk.gov.cz/archiv.

Děkuji všem, kdo poslali hlášení e-mailem.

## 0.6.2 – 2. 11. 2026

SOA Třeboň jen přes prohlížeč.

**Nové**
- SOA Třeboň od 2. 11. odmítá stahovací nástroje (`trebon.py` dostává HTTP 403). Skill proto čte jihočeské
  matriky jen v prohlížeči archivu: přiblíží zápis a uloží snímek obrazovky, výřez pak jako u jiných archivů.
  `trebon.py` je zatím vypnutý a brzda skripty na digi.ceskearchivy.cz zastaví.

**Návody**
- `portaly.md`: SOA Třeboň a MZA Brno – vyzkoušené úryvky pro přiblížení zápisu v prohlížeči archivu,
  u Třeboně i trvalý odkaz přímo na zápis.

Kdo pracoval s `trebon.py`: Claude teď místo něj otevře prohlížeč (Playwright). Bez prohlížeče pošlete
snímky obrazovky sami. Děkuji všem, kdo na blokaci upozornili e-mailem.

## 0.6.1 – 2. 11. 2026

MZA Brno jen přes prohlížeč, opravy brzdy a hlídače na Windows.

**Nové**
- MZA Brno (Acta Publica) od 2. 11. blokuje stahovací skripty. Skill proto čte snímky jen v jejich prohlížeči:
  přiblíží zápis a uloží snímek obrazovky (Playwright), výřez pak jako u jiných archivů. Bez prohlížeče pošle
  snímky obrazovky uživatel sám. Skriptem jde jen hledání knih, ostatní adresy MZA brzda zastaví (#64).
- Brzda: když archiv odmítne podruhé za 24 hodin, stopka trvá 2 hodiny, potřetí 8 hodin (#53).
- Brzda hlídá i `curl`, `python` a `bash` spuštěné z Pythonu (#53).

**Opravy**
- Windows: hlídač sítě bez Git for Windows zamítal každý příkaz. Nově se spouští bez shellu, takže funguje
  v Git Bashi i v PowerShellu, i v projektu sdíleném přes OneDrive.
- Windows: brzda nepoznala u `curl` odmítnutí archivu (429/503) a po zablokování poslala další dotaz;
  `slusne.py bash` spuštěný z PowerShellu nebrzdil `curl` uvnitř skriptu (#53).
- Windows se Smart App Control: když `curl` z Gitu nejde spustit, brzda použije systémový `curl.exe`.
- Hlášky brzdy a hlídače na Windows bez rozsypané češtiny.
- Hlídač pozná i `import json, urllib.request`, `python -c "…"`, `bash -c "curl …"` a nástroj Monitor.

**Návody**
- `portaly.md`: MZA – postup v prohlížeči a tipy, jak listovat méně (části matriky, rejstříky, strana → snímek).
- `portaly.md`: židovské matriky Národního archivu ve VadeMeCum místo badatelna.eu (#54).
- README: jak aktualizovat skill (#58).

Kdo má na Windows zapnutý hlídač a Claude mu zamítá každý příkaz: nechte Claude aktualizovat projekt
(nabídne to sám), nebo hlídač vypněte příkazem `novy_projekt.py <projekt> --bez-hlidace`.

Opravy pro Windows a testy připravil svamberk (#53), blokaci MZA nahlásil HonzinaThor (#64).
Děkuji i všem, kdo e-mailem poslali zkušenosti z Windows a nápady k MZA.

## 0.6.0 – 2. 11. 2026

Brzda proti zablokování archivem.

**Nové**
- Brzda `tools/slusne.py`: společný limit dotazů pro každý archiv a všechny procesy na počítači
  (stránky 1 za 2 s, obrázky 10 za s). Když archiv dá najevo, že ho zatěžujeme, stahování se na 30 minut
  zastaví. Nástroje ji mají samy, vlastní skripty a `curl` se spouštějí přes ni (#45).
- Volitelný hlídač sítě (`novy_projekt.py --hlidac`): zamítne příkazy, které by šly na archiv mimo brzdu.
- Projekt má v `.claude/settings.json` zakázané přímé `curl` a `wget`.

**Opravy**
- Úvodní stránka webu s prázdným úvodem už nevypíše „0“.
- `kontrola.py`: žádné falešné poplachy u obce Petrovice nebo kontaktu „Petrovi“, zápisy z hypotéz
  se počítají jako citované, chybějící přihlašovací otázku hlídá až nasazení.
- Legenda vějíře neusekne popis rodu na „čp.“, „roz.“ a podobně.
- `novy_projekt.py --help` už nezaloží složku „--help“.

**Návody**
- SKILL.md: „Šetrně k archivům“ – síť jen přes brzdu, i u pomocníků, na jeden archiv nejvýš jeden pomocník.

Brzdu navrhl MarekLu (#45). Děkuji i všem, kdo poslali vlastní vyzkoušená řešení a zkušenosti s blokacemi.

## 0.5.0 – 24. 10. 2026

Zpětná vazba uživatelů (přes čtyřicet podnětů od šesti lidí).

**Nové**
- `zapis.py` – změní jednu položku dat a formát souboru nechá beze změny.
- `kontrola.py`: schválené citlivé zmínky (`citlive_schvaleno` ve `web.json`) a hranice 100 let.
- `mista.py` zkusí i sousední země.

**Opravy**
- Bezpečnost: otevřené přesměrování po přihlášení na webu.
- Konce řádků LF ve všech zápisech nástrojů.
- `soal_zoomify` bez `montage` (padal na ImageMagick 7.1.2), 4 vlákna, úklid dočasné složky.
- ImageMagick 6 (`convert`) mimo Windows.
- `vyrez` a `overit` odmítnou souřadnice v pixelech.
- `aron_search` při chybě opakuje dotaz.
- Mapa na webu přes celou šířku.

**Návody**
- ZA Opava (přepsáno), MZA Acta Publica, Geneteka API, rejstříky v Matricule.
- Druhopisy, roční výtahy, obce mezi farami, nejisté datum, chybějící nejmladší svazky.
- Přihlášení k Netlify v agentovi, oběti 2. světové války.

## 0.4.7 – 22. 10. 2026

**Opravy**
- Roky „– před 1888“ / „po 1921“ ve vějíři i na webu.
- `policie_prihlasky.py`: karta i pro pořadí nad 20.
- Konce řádků LF (`.gitattributes`, `novy_projekt` převede `.sh`).

**Návody**
- Příbuzenství doslova, datum sňatku ve křtu, špatný měsíc v oddacím zápisu, posun snímek–strana, Windows.

## 0.4.6 – 22. 10. 2026

**Opravy**
- UTF-8 výstup ve všech nástrojích (#11).
- Certifikát Porta fontium.
- `ged_import` čte Brother's Keeper (ANSI, česká data).
- `trebon`: hláška pro neznámá místa.

**Návody**
- winget, kontrola Pythonu, rejstřík místo chybějící matriky, pomocníci, Geneteka.

## 0.4.5 – 22. 10. 2026

**Opravy**
- `trebon.py`: místo bez diakritiky a mezer.
- `soal_zoomify` stahuje jen ze serverů archivů.
- `ramecek` ověří ImageMagick před zápisem.
- `.claude/launch.json` pro náhled webu v Claude desktop.

**Návody**
- Netlify Team protection, civilní matriky v Třeboni, posun stran v eBadatelně, víceznačné obce, heredoc ve Windows.

## 0.4.4 – 22. 10. 2026

**Opravy**
- Kontrola ImageMagicku před stahováním.
- `aron_search`: víc slov a řazení podle fary.
- Kontrola nefunkčních odkazů v textech webu.
- ZA Opava přes `soal_zoomify`.

**Návody**
- Rejstříky podle německého pravopisu.

## 0.4.3 – 21. 10. 2026

**Opravy**
- `overit.py` bere souřadnice jako zlomky.

**Návody**
- Rejstříky o pár stran vedle, evangelické a židovské matriky, údaje z cizích stromů ověřit jménem.

## 0.4.2 – 21. 10. 2026

**Nové**
- Claude sám nabídne aktualizaci projektu (verze skillu v `VERZE`, projekt si ji pamatuje v `.skill_verze`).
- Aktualizace projektu přepíše i změněné šablony webu (se zálohou do `pracovni/`); export odmítne starou šablonu přihlášení (#9).

**Opravy**
- `ftb_export`: vazby v rodinách jen na osoby, které jsou v exportu (#4).
- Porta fontium: odkaz spárovaný přímo se snímkem, kontrola výřezu, čekání po HTTP 429 a pauza mezi požadavky (#5).

## 0.4.1 – 21. 10. 2026

**Nové**
- Vedlejší nálezy se nezahazují (jedna věta v deníku).
- Hřbitovy jako doplňující otázka k úmrtí; formulace k hrobům bez návrhů na otevírání.
- FamilySearch: snímky filmů a limit 429.

**Bezpečnost** (podle externí analýzy)
- Nasazení bez přihlašovací otázky skončí chybou, v cookie jen otisk odpovědi.
- Escapování v mapě, v tooltipu mapy a v legendě vějíře.
- Cache ARON ve složce projektu, `novy_projekt` nepíše přes symlinky.

## 0.4.0 – 21. 10. 2026

**Nové**
- `portafontium.py` – matriky SOA Plzeň bez prohlížeče.
- `ebadatelna.py` – matriky a archiválie SOA Praha bez prohlížeče.
- `ftb_export.py` – záloha MyHeritage (`.ftb`) → GEDCOM a přehled přímé linie.
- Podpora Windows (Python bez `python3`, UTF-8, limit délky příkazu, Chrome/Edge).
- Bohatší ukázková rodina, licence MIT, upozornění v README, odkazy na genealogické společnosti, hlášení chyb přes issues.

**Opravy**
- `ged_import --osoby` escapuje jména (uvozovky ve jménu rozbily `osoby.py`).
- `vyrez.py` maže EXIF/GPS z fotek a otáčí je podle orientace.
- `fan_chart.py`: předek starší než 10. generace neshodí vějíř ani export webu.
- `ebadatelna.py`: stránkování u obcí s víc než 50 knihami; `portafontium.py`: název fary s diakritikou.

## 0.3.0 – 20. 10. 2026

- Oprava roků u neznámého narození.
- Policejní přihlášky, SOA Litoměřice.
- Pomocníci na modelu Sonnet, sporná čtení.

## 0.2.0 – 16. 10. 2026

Poučení z prvního ostrého projektu.

- Nové nástroje: `trebon.py`, `ahmp_*`, `matricula_*`, `anno*`, `kramerius.py`, `overit.py`, `ged_import.py`, `napady.py`.
- Metodika: začínat od nejmladšího zápisu, ověřování pomocníků, noviny u úředníků a vojáků.
- Zajímavosti průběžně a „Příběh rodu“ s konceptem ke schválení.
- `kontrola.py`: citlivé údaje z 20. století na webu.

## 0.1.0 – 16. 10. 2026

První verze: průvodce, nástroje, šablona webu a ukázka.
