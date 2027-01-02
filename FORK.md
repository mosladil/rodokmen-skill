# Fork mosladil/rodokmen-skill

Základ je [sarsonj/rodokmen-skill](https://github.com/sarsonj/rodokmen-skill) (verze 0.13.1). Navíc jsou v něm sloučená
rozšíření z dalších forků. Verze forku: `<verze sarsonje>+mos.<N>` (soubor `skills/rodokmen/VERZE`).

## Co je odkud

| Zdroj | Co přináší |
|---|---|
| [ochaloup](https://github.com/ochaloup/rodokmen-skill), větev `opravy-pro-upstream` | opravy `kontrola.py` (prohozený otec a matka, osoba zapsaná dvakrát, čp. z pozemkové knihy, Mirka), vějíř do 13. generace, strom u předků zapsaných dvakrát (SAME), poznámky k SOA Litoměřice |
| [ochaloup](https://github.com/ochaloup/rodokmen-skill), `main` | skilly **rodokmen-podcast** (`skills/rodokmen-podcast/`, verze 0.3.29, u nás 0.3.30) a **rodokmen-animace** (`skills/rodokmen-animace/`, 0.4.4; vynechána poznámka o bráně Cloudflare pro video); mos.12: v `kontrola.py` matka ve křtu a obec daleko od rodiny, mapa bez knih a panství (`export_web.py`), pravidlo pro častá jména ve vsi (`metodika.md`). mos.21: nápad skillu rodokmen-badatelna (296c3857) napsaný znovu jako `badatelna.py` a `reference/badatelna.md`: s přípravou návštěvy, fotky jdou do chatu místo hlídané složky. Vynecháno: balíky pro Cloudflare, hledání po částech, skilly rodokmen-video-rodu, rodokmen-cteni-knih-opus, rodokmen-prepis-zvuku a nasad, `vejir_tisk.py`, kontrola nezaložených rodičů |
| [jandadik](https://github.com/jandadik/rodokmen-skill), větev `jan` | pravidla uživatele a pomocníci (z micl79), lokální knihovna svazků (`knihovna.py`), nástroje `fronta.py`, `kmotri.py`, `oprav_odkazy.py`, stránka **Celý strom** (`/cely-strom/`), **další příběhy** (`web.json → dalsi_pribehy`), portréty osob, přísnější hlídač sítě u WebFetch |
| [miloslavPansky](https://github.com/miloslavPansky/rodokmen-skill), větev `nastroje/mapa-svazku` a `main` (do fdccb7cf) | `davka_zapisu.py`, `vyrez.py --pripoj`, `portafontium.py scitani-rada`, licence v `kramerius.py` (nahrazuje #168), `dalsi_pribuzni.md`;  `mapa.py` (staré mapy), `listovani.py` + pomocník listovani-matrik, `bernirula.py` (fulltext Berní ruly), `mapa_svazku.py`, `digiarchiv.js`, nástroje a web mimo složku projektu (`RODOKMEN_PROJEKT`…), Porta fontium: sčítání lidu (`portafontium.py scitani`) a kroniky, příběhy rodin z `data/rodiny.md` na stránkách rodů, okres u nového místa v `mista.py`; mos.22: výběr nejbližší stejnojmenné obce (nápad z 78c12340, napsáno znovu) |
| [PR #242 a #243](https://github.com/sarsonj/rodokmen-skill/pulls) originálu (Arcao) | stránka **Domy předků** (`export_domy.py`, `/domy/`, `/dum/…`), fakt „děti“ pro Statistiky (`deti.py`, `zapis.py fakt`, kontrola tvaru); #237 a #241 jsou už v podobě od Albi83 |
| PR originálu #87, #168, #197, #199, #251, #265, #277, #279, #284, #285, #291 | žádosti archivům (`mailto.py`, `data/zadosti.md`), `zayt.py`, nové odkazy AHMP, opravy odkazů ARON, GEDCOM se SAME, Kramerius jen veřejná díla, vějíř, návody (Třeboň, sporná čtení, Slovakiana). #66 (odpověď z interpunkce) vynechán – neladí s branami Apache a Cloudflare |
| [PR #187](https://github.com/sarsonj/rodokmen-skill/pull/187) originálu (Brodek) | `nalez.py`, `denik.py`, `kontrola_dat.py`, vstup `zapis.py`, pasti v `matriky.md`. Vynecháno: `snimky.py` (překrývá se s `mapa_svazku.py`) a pravidelná kontrola nejsilnějším modelem; upraveno čtení rozpětí let a `RODOKMEN_PROJEKT` |
| [PR #201](https://github.com/sarsonj/rodokmen-skill/pull/201) originálu (Jiří Hájek) | `chronologie.py`, `datumy.py`, pole `overeno`. Vynecháno: `graf.py` (vhodné, až se bude importovat strom další linie) a `rodiny.py` |
| [borisbosiak](https://github.com/borisbosiak/rodokmen-skill) (04766e5), překlad zčásti [lunashirley](https://github.com/lunashirley/rodokmen-matrika) (b6bd120) | výzkumná metodika v `metodika.md`, `matriky.md`, `portaly.md`, `pomocnici.md`; `pribuznost.py`; pravidlo „nejdřív vše online“. Vynecháno: `ledger.py`, práce ve více konverzacích, stahování celých knih; po prověření verze 1.3.0 (39ade1b0) i slovenské prameny (`hroby_sk.py`, `kataster_sk.py`, `dom-sk.md`) a `rozpory.py`. Licence v [NOTICE](NOTICE) |
| [arcao](https://github.com/arcao/rodokmen-skill) (7c7fd3a, e3dc950, b6d7ee4, b1186ab, bbb5bb4, 1585de3) | vějíř od osoby (`fan-od.js`), povolání, dům, zajímavosti a osa Život na stránce osoby (`osoba.js`, pravidla osy přepsaná v `osa.js`), další části Statistik. Vynecháno: pravidla soukromí (45b377a), číslování generací a verzí |
| [Albi83](https://github.com/Albi83/rodokmen-skill), `main` | **web**: stránky Strom (vývod a rozrod), Místa (z lunashirley/rodokmen-matrika, MIT), stránka každé obce, Osm rodů, rozcestník Příběhy, Kalendář, Jména, Časová osa, Statistiky, Doby a události, přepínač žijících; nástroje `mezery.py`, `dnes_domy.py`; mos.12: Strom podle šířky okna a úplný **Rozrod** (větev `feature/rozrod-uplny`, `rozrod*.js`, `rozrod-platno.ts`, `data/rodiny.json`), upraveno: skrytí žijící nezanechají ve zdrojovém kódu jméno ani data |
| [PR #296](https://github.com/sarsonj/rodokmen-skill/pull/296) originálu (Michal Tichý) | Vite ≥ 8.3.7 v šabloně webu (CVE-2026-140097) |
| [PR #316](https://github.com/sarsonj/rodokmen-skill/pull/316) originálu (gabbocz) | nezávislá kontrola čtení naslepo a vazeb: `naslepo.py`, `reference/kontroly.md`. Upraveno: `RODOKMEN_PROJEKT`, zápis platí za zkontrolovaný až po dokončení (`--hotovo`, chce zprávu kontrolora), spojeno se slepým druhým čtením z `rozsireni.md` (data se mění až podle rozhodnutí uživatele), spotřeba v tokenech, test `tests/naslepo` |
| [lunashirley](https://github.com/lunashirley/rodokmen-matrika) 1.2.0 (6860855, 308cc6c), základ [borisbosiak](https://github.com/borisbosiak/rodokmen-skill) | **tištěná kniha**: `kniha.py`, `kniha_podklady.py`, `sazba.py`, `stara_mapa.py`, `reference/kniha.md`, písma, podklady a data ukázky; z `main` v mos.12 `precteno.py` (bez `pamet.py`) |
| [PR #365](https://github.com/sarsonj/rodokmen-skill/pull/365) (OPlevka), [PR #367](https://github.com/sarsonj/rodokmen-skill/pull/367) (EMOholcicka) a [#362](https://github.com/sarsonj/rodokmen-skill/issues/362) (Adam Hauner) originálu | `konverzace.py` je napsaný znovu podle `uklid.py`, bez mazání snímků; rámeček ve vějíři; adresáře v `portaly.md`. Nepřevzato: #363 (přehrávání má stránka Místa), PR #366 (strom a osu máme) a PR #364 (vějíř podle větví, zůstává stávající rozložení) |
| mosladil (vlastní) | stránka **Kronika rodu** (`/kronika/` z `data/kronika.md`), od mos.6 jako časová osa napříč rody (`tools/kronika.py`), od mos.10 ve společném vzhledu časových os |
| mosladil (vlastní) | žádosti nad #87: sloupce Kanál a Čeká na, oddíl Podrobnosti, `zadosti.py` (kontrola, přehled), volitelná stránka **Žádosti** s plánem a závislostmi |
| mosladil (vlastní) | stránka osoby na dvě části, **vyprávění u osob** (`data/vypraveni.md`, `tools/vypraveni.py`) a fakta po skupinách (`web/src/lib/skupiny-faktu.js`), odkazy z vyprávění na osoby a fakta (`web/src/lib/odkazy-pribehu.js`) |
| mosladil (vlastní) | doba vedle příběhu na stránce osoby: `doba-osoby.js` (výběr doby), `postava.js` (kresba v oblečení doby), `DobaOsoby.astro`, `udalosti.json` (události za života), `promena.js`, `Postavy.astro` a stránka `/promena/`, `jak_se_zilo` a pět dalších dob v `doby.json`, test `tests/osoba/test_doba.mjs` |
| mosladil (vlastní) | mos.7: menu v rozbalovacích skupinách (`Base.astro`), **Co je nového** (`data/novinky.md`, `tools/novinky.py`, `Novinky.astro`), **Čtení písma** (`slovnicek.json`, `pismo.js`, `Prepis.astro`, `/pismo/`), **Procházka životem** (`zivot.js`, `zivot-osoby.js`, `/zivot/…`), ukázkové zápisy rukopisem, testy `tests/novinky`, `tests/pismo`, `tests/zivot` |
| mosladil (vlastní) | mos.8: opravy stránek Jména a Statistiky (`jmena.js`, `pocty.js`), testy `tests/jmena`; mos.9: osoby se dvěma příjmeními |
| mosladil (vlastní) | mobilní menu pod názvem webu a jeho zavírání (`global.css`, `Base.astro`; první část je oprava chyby originálu), stránky na mobilu bez přetékání, test `tests/web/test_mobil.py` |
| mosladil (vlastní) | mos.23: přestavba stránky osoby, příběhů, zajímavostí a hlavičky (`OsobaPanel`, `PribehHlava`, `PribehTelo`, `ListaSekci`), panel u jmen (`NahledOsoby.astro`), společný výběr podle rodu (`FiltrVetvi.astro`), Statistiky podle rodu a století (`stats.js`, `vyber-statistik.js`, `souvislosti.js`), sourozenci (`sourozenci.js`), `zajimavosti.py svatby` a `benjaminci`, `kresba.py srovnani` |
| mosladil (vlastní) | mos.25: celý život na ose (`osa.js`, `zivot.js`, `IkonyUdalosti.astro`), skok z hledání na místo výskytu (`nalez.js`, `nalez.ts`), propojení stránek (`souvisi.js`, `nositele.js`, `Osudy.astro`), statistiky úmrtí a svátků (`svatky.js`), `spolu.py`, `vek-v-zapisu`, stálé adresy osob (`export_web.py`) |
| mosladil (vlastní) | mos.26: křest a vyznání na stránce předka a ve Statistikách (`vira.js`), veřejný život (`verejny.js`), život v kostce, co ještě nevíme (`nevime.js`), doba a sbalené děti na ose (`deti-na-ose.js`), dědění jmen a podoby jmen (`jmena.js`), jedna barva století (`barvaStoleti` v `pocty.js`), hledání bez planých výsledků (`platiNalez` v `hledani.js`) |
| mosladil (vlastní) | mos.27: karty rodů čtyř prarodičů (`RodovePribehy.astro`, `uvod.rody`, `o_rodu`) místo `OsmRodu.astro`, osm rozvržení kreseb a společná paleta (`KOMPOZICE`, `NEBE` v `kresba.py`) a kontrola jednotvárnosti |
| [PR #369](https://github.com/sarsonj/rodokmen-skill/pull/369) a [#370](https://github.com/sarsonj/rodokmen-skill/pull/370) (tomguta), [issue #368](https://github.com/sarsonj/rodokmen-skill/issues/368) (pesekrobert642-cmd) a [#356](https://github.com/sarsonj/rodokmen-skill/issues/356) (panpropiska-svg) originálu | mos.29: odhad úmrtí ve vějíři, prameny pro učitele a mlynáře a poloha domu v `portaly.md`, období v `kramerius.py`, den svatby v `kontrola_dat.py`. Upraveno: období hledá v poli rok i datum_begin, svatby jsou jeden řádek a jdou odškrtnout. Vynecháno: zbytek #369 (máme) a z #370 jednotlivé případy |
| mosladil (vlastní) | mos.28: `pribuznost.py` čte i zmínky o příbuznosti v oddacích zápisech a hlásí, co nevíme, děti svobodných matek (`puvod-ditete.js`), stránka Všechny zajímavosti, nejisté vazby podle dopadu (`vazby.py`), kontrola kreseb v pořadí webu |
| mosladil (vlastní) | mos.30: fotka u názvu webu a v přepínači rodokmenů (`Avatar.astro`, `avatar` ve `web.json`, `export_web.py`), panel výchozí osoby bez portrétu (`OsobaPanel`, `global.css`) |
| [vzoha/dejiny-domu-skill](https://github.com/vzoha/dejiny-domu-skill) (MIT), přes fork mosladil | `valecne_hroby.py`, `hroby.py`, `narp.py`, `zesil_snimek.py`. Upraveno: `hroby.py` bere jen vrstvy s číslem hrobu (dřív i dopravní značky), `padli --obec` vypíše zvlášť vojáky, u kterých evidence obec nemá |
| [issue #353](https://github.com/sarsonj/rodokmen-skill/issues/353) originálu (Adam Hauner) | mapka na stránce osoby (`PersonMap.astro`, `mapka_osoby` v `export_web.py`). Upraveno: jen od dvou různých míst, bydliště jen z vět o osobě samé, hrob jen z věty o pohřbu, jedna obec = jeden štítek, seznam míst s odkazy, mapa se načte až po dojetí. Ze čtvrté verze (30. 12. 2026): sňatek uprostřed údaje, události slovy, nejistý rok narození není úmrtí. Vynecháno: spojování blízkých štítků, polohy hřbitovů v `mista.json` |
| [issue #357](https://github.com/sarsonj/rodokmen-skill/issues/357) originálu (Adam Hauner) | obce, kde osoba nežila, mimo mapu (`VRCHNOST`, `CITACE`, `KREST_JINDE` v `export_web.py`). Upraveno: každý údaj se posuzuje zvlášť |
| [PR #354](https://github.com/sarsonj/rodokmen-skill/pull/354) originálu (KSonny4) | hledání půlením v knihách bez rejstříku (`matriky.md`, zadání pomocníků). Zkráceno |
| mosladil (vlastní) | odkazy do Google Maps a Mapy.com a plánování cesty u obcí, domů a v okénkách map, **výlet po stopách** předka (trasa přes místa života) na stránce osoby (`web/src/lib/externi-mapa.js`, `MapaVen.astro`) |
| [mplisek](https://github.com/mplisek/rodokmen-skill) 0.13.1-fork.5 (6d46709, MIT) | úmrtí bez pomlčky a rozmezí úmrtí v rocích života, slovo „žijící“ o někom jiném, zámek sestavení (`zamek.mjs`, přepsaný na celý řetěz i s nahráním). `v_datech.py` je podle nápadu `rejstrik.py` (PR #203 originálu, Jiří Hájek), vlastní a bez databáze. Odloženo: `vezni.py` (Památník Terezín), až bude v rodině stopa |

## Jak jsou spojené překryvy

- **Web** má za základ Albi83. Strom od jandadika je jako **Celý strom** na `/cely-strom/` a v menu je hned za Stromem.
- **Příběhy**: hlavní příběh má stránku `/pribehy/<rod>/` (Albi83). Další příběhy z `web.json → dalsi_pribehy` (jandadik)
  mají stránku `/pribehy/<slug>/`. Příběh s polem `rod` se ukáže v kartě svého rodu na `/pribehy/`, pokud ji nezabral jiný
  příběh, ostatní jsou pod kartami.
- **Porta fontium**: úřední knihy se zadávají jako v originálu (`soap-kt/am-kolinec/k05` nebo celá adresa …/amtsbuch/…).
  Navíc jde zadat sčítání lidu (`iipimage/<id>`, `census/…`) a kroniky (`chronicle/…`) z forku miloslavPansky.
- **Sčítání lidu** v `portafontium.py`: `scitani <obec> [okres]` a `domy` jsou z originálu, `scitani <id> <čp>` a `scitani-rada`
  z forku miloslavPansky.
- **Kramerius**: licence a příkazy z forku miloslavPansky, volba `--verejna` z originálu.
- **Mapa**: výběr obcí podle originálu (`vlastni_text`, `zil_v`), navíc bez míst sňatku a pohřbu (miloslavPansky).
- **Vějíř**: 13 generací na webu (ochaloup), generace 11–13 jen když jsou v datech (originál). Úprava roků ve výseči je od miloslavPansky.

## Aktualizace

```bash
git remote add upstream https://github.com/sarsonj/rodokmen-skill.git      # jednou
git remote add Albi83 https://github.com/Albi83/rodokmen-skill.git         # a další forky podle tabulky
git config rerere.enabled true
git fetch --all
git merge upstream/main          # nová verze originálu
git merge Albi83/main            # nové úpravy forku (stejně u ostatních větví z tabulky)
```

README popisuje jen změny forku. Při konfliktu v něm nech naši verzi (`git checkout --ours README.md`), text originálu
do něj nevracej.

Po sloučení zvyš `skills/rodokmen/VERZE` (např. `0.13.2+mos.1`) a spusť testy (`tests/*/test_*.py`, argumenty jsou
v hlavičce každého testu).
