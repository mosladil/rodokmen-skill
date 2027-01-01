# Zajímavosti a příběh rodu

Kvůli tomuhle rodina web čte. Tabulka jmen a dat nikoho nechytí, ale „prapradědeček se narodil 267 dní po svatbě“
nebo „rod žil sto let v jednom domě“ ano. Nečekej s tím až na konec výzkumu.

## Jak psát, aby se to četlo
Platí pro vyprávění u osob, zajímavosti, příběhy, popisy rodů v `LINES` i úvod webu. Přesné údaje mají své místo ve
faktech, tady jen překážejí.
- Místo dne a měsíce **roční doba, věk nebo odstup**: „na jaře 1835“, „bylo jí devatenáct“, „o dva roky později“. V odstavci
  nejvýš jeden dva letopočty. Přesný den jen tehdy, když je sám pointou (zemřel v den synových narozenin).
- Krátké věty, jedna myšlenka v každé. Závorky, pomlčky, značky `* × †`, zkratky „roz.“ a „č. p.“ do vyprávění nepatří.
- Kmotři, svědci, kněží, signatury a různé podoby jména jen tehdy, když o nich příběh je.
- Začni tím, co je na člověku zvláštní, ne narozením. Řekni, co údaj znamenal („na plnoletost to nestačilo, svatbu musel povolit otec“).
- **Nic nedomýšlej**: pocity, počasí ani důvody, které v zápisu nejsou. Nejistotu řekni slovem („nejspíš“, „podle rodiny“).
- Věk a odstupy spočítej z dat, neodhaduj. O smrti piš prostě a citlivě.
- **Přepisuješ-li starší text, nic neztrať:** než z něj přesný údaj vypustíš, ověř, že je ve faktech osoby, v `SIDE` nebo
  v kronice, a chybí-li, doplň ho tam.

## Vyprávění u osob
Stránka osoby má dvě části: nahoře **Příběh** (vyprávění a její zajímavosti), pod ním **Fakta** bod po bodu. Vyprávění
píšeš do `data/vypraveni.md` (formát v hlavičce `tools/vypraveni.py`), fakta v `osoby.py` kvůli němu neměň – web z nich
počítá kalendář, osu života i statistiky.
- Každý předek kromě žijících: 1–3 krátké odstavce, u osob s málo údaji stačí dvě věty.
- Odkazy na jména a čísla faktů nepiš, web je doplní sám (`web.md`). Pomůže mu celé jméno, nebo příbuzenství před křestním
  jménem („syn Josef“).
- Piš ho hned s nálezem, a když přibude něco podstatného, uprav ho. Bez vyprávění stránka funguje, začíná fakty.
- Podklady: `python3 -I tools/vypraveni.py podklady 16-31`, komu chybí: `… chybi`, kontrola čísel, jmen a dat:
  `… kontrola` (volá ji i `kontrola.py`).
- Ve starším projektu piš po generacích od nejmladších; velké množství rozděl na dávky a po každé spusť kontrolu.

## Zajímavosti: výběr toho, co překvapí
Každá věc má jeden domov: velké téma příběh, drobnost ze života vyprávění osoby, zajímavost to, co z řady vybočuje.
Přidávat jde bez omezení, všechny jsou na stránce Všechny zajímavosti (po stoletích, s hledáním) a u osob. Hlavní stránka je **výběr nejvýš
40 kousků**, které zaujmou i člověka mimo rodinu; přijde-li lepší, slabšímu smaž `Téma:`, text nech.

**1. Co se opakuje** je nejcennější a na stránce první:
nemanželské děti a děti před svatbou, mrtvě narozené a brzy zemřelé děti, brzká ztráta rodiče, násilné smrti, druhé svatby, dvojčata, řemeslo,
příčina smrti. Po každém větším kole spusť
`python3 -I tools/zajimavosti.py vzorce` a `… svatby` (svatba kvůli dítěti, dítě před svatbou a kdo se hlásil za otce, dítě počaté za předchozího vztahu nebo narozené po smrti otce; otcovství
z dat jen naznačí, nikdy ho nepiš jako jisté) a `… benjaminci` (poslední dítě dlouho po ostatních). `python3 -I tools/spolu.py` najde rodiny, které se znaly už před svatbou
(kmotr nebo svědek), kdo se dožil pravnoučat, víc úmrtí v rodině krátce po sobě a dlouhé vdovství. Rozliš, jinak zkreslíš závěr:
- **Vzorce v rodině**: jedna linie, aspoň tři generace po sobě, nebo víc případů u jednoho páru. Stranu rodiny, vztah a cestu k výchozí osobě doplní web sám, v textu
  je neopakuj; řadu jen přes muže nebo jen přes ženy popisuj „z otce na syna“, „z matky na dceru“ („po otci“ si čtenář splete se stranou tatínka);
- **Osudy, které se opakovaly**: totéž v různých rodinách. O rodu nic netvrď, řekni, že spolu rodiny nesouvisely;
- jen rodič a dítě: věta k osobám („stalo se matce i dceři“), do výběru ne.

**Mužská a ženská linie** (`zajimavosti.py linie`): po mužích šlo příjmení, usedlost a řemeslo, po ženách ne, ty se stěhovaly. Hledej, kde se
příjmení změnilo (jméno po usedlosti, dítě svobodné matky), kolik příjmení vystřídala jedna řada matek a dcer, kde se větve spojily. O pokrevnosti
nic netvrď: matrika zná zapsané rodiče.

U obojího:
- každý případ v řadě ověř v zápisu, nejisté vazby vynech nebo přiznej;
- řekni, kolikrát z kolika známých a jestli to v té době nebylo běžné. Napiš, co se opakovalo, ne proč: řada nedokazuje dědičnost ani příčinu;
- hledej i to, co nástroj neumí: stejný osud matky a dcery, odchody z domova, spory, čím se jedna větev liší od druhé;
- chybí-li děti nebo úmrtí, doplň je (`rozsireni.md` → Doplnění celých rodin); o mrtvě narozených piš citlivě, nikdy jako o kuriozitě;
- u lidí z posledních 100 let platí `soukromi.md`.

**2. Výjimečnosti**: dramatická chvíle, osobní věta písaře, záhada, omyl, slavný člověk, zvyk, který dnes udiví. Kdo čím v rodině
vybočuje, vypíše `python3 -I tools/zajimavosti.py vyjimky` (dramata, tresty, neštěstí, krajní hodnoty), drobnější náměty
`python3 -I tools/napady.py`. Víc stejných případů spoj do jedné zajímavosti („Šest nevěst, které to stihly“).
**Slabé** jsou shody jmen, jeden svědek z rodiny budoucího partnera (silné je, když se rodiny stýkaly opakovaně nebo dlouho předem), dva stejnojmenní sousedé, běžné dispense a stáří. Hodí se jen na začátku,
když má rodokmen pár osob a nic lepšího není. Pak je z výběru vyřaď.

**Zápis** v `data/zajimavosti.md`:
```markdown
## Tři učitelé po sobě
Téma: Vzorce v rodině
Řada: jan-novak-1799 | školník; josef-novak-1831 | první s dekretem; karel-novak-1859 | řídící učitel
Pointa v první větě. Pak jedna dvě věty k souvislosti a odkaz na [celý příběh](/pribehy/skola/).
```
- `Téma:` = je ve výběru. Přesně „Vzorce v rodině“ a „Osudy, které se opakovaly“, ostatní 3–5 témat podle rodiny (Láska a svatby, Nemoci a války,
  Jména, Úřad a víra…). **Bez tématu** se ukáže u osoby, na kterou vede první odkaz, a mezi všemi; století pozná web z roku v nadpisu nebo textu; zprávy o místě bez osoby patří do kroniky.
- `Řada:` = lidé, u kterých se to opakuje, od nejstaršího: `slug | co se u něj stalo`; u jednoho páru jen jeden z rodičů. Šipka je jen mezi rodičem a dítětem.
- Nejvýš 45 slov, vzorec a osud 80; jedna až dvě osoby. Dál platí Jak psát, aby se to četlo.
- Co stojí na zápisu, dostane výřez přesného místa (`data.md` → `zajimavosti_doklady.json`).
- Citlivé věci z 20. století jen se souhlasem (`soukromi.md`), `kontrola.py` je hlídá.

**Údržba:** nový nález hned řekni uživateli a rozhodni, kam patří. Vznikne-li z tématu příběh, zajímavost zkrať na návnadu s odkazem, nebo
ji vyřaď. Před nasazením `python3 -I tools/zajimavosti.py kontrola`: hlásí vzorec, který není v jedné linii, přeplněný výběr, dlouhé texty a opakování příběhu nebo vyprávění.
**Dlouhá stará stránka:** navrhni uživateli výběr (zůstane, spojit, k osobě, smazat jako opakování) a přepiš ji až po schválení. Než něco
smažeš, ověř, že údaj je ve faktech, vyprávění nebo příběhu.

## Kronika (volitelné) – časová osa napříč rody
`data/kronika.md` je kronika rodu **v čase**: od nejstaršího známého předka po současnost, napříč všemi rody. Na webu
je to stránka **Kronika rodu** se stejnou časovou osou jako u osob a domů: vlevo rok a uzel se znakem (`* × †`, `•` ostatní,
`◆` doba z `doby.json`), vpravo karta v barvě rodu s celým datem. Uzel poslední události drží při posouvání nahoře. Ke každé události všechno, co zápis uvádí (povolání,
čísla domů, kmotři, svědci, příčiny smrti, nejistoty „(?)“) a co zatím chybí. Vede se, jen když si ji uživatel přeje;
pak ji doplňuj s každým nálezem **na správné místo v čase**. Stránka a položka v menu se ukáží samy (`npm run data`).

Formát (kontroluje `python3 -I tools/kronika.py kontrola`):
```
# Kronika rodu Novákových
Krátký úvod.

## 24. 7. 1698 | Brokešové | Matěj Brokeš umírá v osmdesáti
Vyprávění v markdownu, odkazy [Jméno](/osoba/<slug>/), odrážky s detaily.
Zápisy: hermanice_umrti_matej_brokes_1698
```
- Nadpis události: `datum | rod | titulek` (rod a titulek nepovinné; místo `|` jde i `·`). Datum: `1618`, `asi 1618`,
  `1666–1669`, `VII 1698`, `24. 7. 1698`, `dnes` (konec osy, např. „Co zatím nevíme“). Události jdou od nejstarší; kontrola hlásí přeházené pořadí a zápisy,
  které nejsou v `zaznamy.json`.
- Rod pojmenuj stejně jako v `LINES` (pak dostane barvu rodu), jinak dostane barvu z palety.
- `Zápisy:` udělá odkazy na stránky zápisů – místo citací v textu.
- Na stránce jde vybrat rod, století a druh události (lišta nad osou). Týká-li se událost víc rodů, odděl je čárkou („Novákovi,
  Dvořákovi“), najde se u obou; odkaz s výběrem: `/kronika/#rod=Novákové&st=18`.
- Starší kronika po liniích (`## linie`, `### téma`) se zobrazí jako dřív; převod: projdi ji celou a přepiš do událostí
  bez ztráty jediného údaje.

## Příběhy
Web má víc krátkých příběhů, každý o jedné věci, a čtou se za sebou podle doby. **Příběh hlavního rodu** (rod výchozí osoby,
většinou č. 8 v `LINES`, jinak `web.json` → `pribeh.rod`) je jen první z nich: „Příběh Novákových“, `data/pribeh.md`, hlavní
tlačítko na úvodu. Vypráví jen hlavní linii, odbočky dostanou vlastní příběh. **Příběh rodu má mít každý ze čtyř prarodičů** (karty rodů: `web.md`):
vede od nejstaršího předka po dnešek a na krátké příběhy rodu odkazuje, nepřevypravuje je.

**Kdy psát**
- Rod prarodiče: jakmile má asi 5 generací doložených matrikou. Nečekej, až bude „hotovo“.
- **Rodová výjimečnost** je vzácná a patří jí vlastní vyprávění, ne jen zajímavost. Zaslouží si ho člověk, rodina nebo rod, který vyniká
  **dějem** (soud, neštěstí, cesta za moře), **osudem** (co musel unést a jak žil dál), **postavením** (rychtář, učitel, zámecký úředník, vzestup
  i pád) nebo **dobou** (válka, hlad, epidemie, zánik vsi). Po každém nálezu a z výpisu `zajimavosti.py vyjimky` se ptej: je tu víc než jeden
  zápis, zlom a co se stalo potom? Pak piš; jinak zůstane u osoby.
- **Místo s vlastními dějinami** (mlýn, zámek, hospoda, škola, slavný člověk ve vsi): sám dohledej, co se o nich ví (knihy,
  weby obcí, kroniky, závěrečné práce, archivy), a napiš samostatný příběh. Projdi tak i starší nálezy a zajímavosti.
- Nedal-li uživatel trvalé svolení (zapiš ho do `data/STAV.md`), ukaž mu nejdřív koncept v chatu: co je z matrik, co od rodiny a co jsi vynechal jako citlivé.

**Jak má vypadat**
- 500–1000 slov (hlavní rod do 1500), 6–9 krátkých kapitol, v kapitole 1–4 odstavce po 25–45 slovech.
- Začni scénou, ne rodokmenem: jeden člověk, jedno místo, jedna chvíle. Pak teprve souvislosti, a zpátky k našim.
- Nadpis kapitoly láká („Šest švestek“, „Dítě z roku 1771“). Roky v nadpisech jen u příběhu hlavního rodu, ten jde po
  generacích od nejstaršího k dnešku a o žijících řekne jen jména a vztahy.
- Vysvětli, co znamenalo slovo, úřad nebo cena, jednou větou hned na místě. Krátké citace ze zápisu v uvozovkách.
- Odkazuj jen na podstatné: osobu poprvé `[Jméno](/osoba/<slug>/)`, hlavní událost na její zápis `[se vdala](/zdroj/<klíč>/)`,
  cizí údaj na jeho zdroj, jiný příběh `/pribehy/<slug>/` (hlavní `/pribehy/<slug rodu>/`). Slugy jsou ve `web/src/data/site.json`.
- Řekni, kdo není příbuzný a co je jen pravděpodobné. Konec: „Co ještě nevíme“ a „Odkud to víme“ (kdo co zjistil, běžnou řečí).
- Obce piš tak, jak je píše rodina („Velíš“, ne „Veliš“ z archivu), všude stejně.

**Soubor** `data/pribeh_<slug>.md` (zápis do `web.json` → `dalsi_pribehy`: `web.md`):
```markdown
---
title: Mlýn pod hrází
doba: 1757–1795
lead: Jedna až tři věty, které chytí a neprozradí konec.
obrazek: mlyn.svg
obrazek_popis: "Mlýn se dvěma koly. Volná kresba."
---

## Kámen ve dveřích
…

Zápisy: klic1, klic2
Zdroj: kniha, web nebo vyprávění, co není zápis
```
`doba` = roky, o kterých příběh vypráví; podle prvního se řadí a přechází na další. Řádky `Zápisy:` a `Zdroj:` (konec oddílu)
ukáže web i s odkazy z textu sbalené pod příběhem; uváděj jen to, z čeho oddíl opravdu vychází.
U hlavního rodu nastav i `web.json` → `"pribeh": {"menu": "Příběh Novákových", "rod": 8, "tlacitko": "Přečíst příběh Novákových"}`
a úvod (`uvod.nadpis`, 2–3 odstavce).

### Obrázky
1. **Kresba nahoře** má každý příběh, tatáž je i na kartě v přehledu; fotografie patří jen do textu. Skládej ji z dílů `tools/kresba.py`
   v `data/kresby.py` (postup v hlavičce nástroje), chybějící věc dokresli stejně.
   - Ukazuje okamžik, kterým se příběh liší od ostatních, ne místo děje: má jít poznat i bez názvu.
   - Střídej rozvržení (`KOMPOZICE` v nástroji): sousední příběhy mají různé, žádné nemá víc než třetina kreseb. Výhled z okna a domek
     na kopci jsou nouzovka, ne pozadí ke všemu. Rozvržení vyber podle děje: cesta je krajina, hlad stůl shora.
   - Ať kresby drží pohromadě: pozadí jen z palety `NEBE`, výrazná je jedna věc. Téma se opakovat smí, obraz ne.
   - Žádná podoba skutečného člověka. Do `obrazek_popis` napiš, co na ní je, a „Volná kresba“.
   - Hotovou porovnej s ostatními: `kresba.py srovnani` je dá vedle sebe.
   `obrazek_tvar: erb` = obrázek na výšku.
2. **Dobové obrázky v textu**, 1–4 na příběh, tam, kde se o nich mluví: výřez zápisu, stará mapa, pohlednice, rytina, fotografie.
   Jen takové, které k místu, době nebo osobě opravdu patří; je-li z jiné doby, řekni to v popisku. Hledej na Wikimedia Commons,
   v eSbírkách, muzeích, sbírkách pohlednic a digitálních knihovnách. Kopíruj jen díla volná nebo s licencí, která to dovoluje;
   na ostatní odkaž, nebo ať je uživatel uloží sám. Soubor do `data/ilustrace/` (nejvýš 1400 px), do textu:
   ```html
   <figure class="pribeh-foto"><img src="/img/ilustrace/zapis-1772.jpg" alt="Čtyři řádky latinského textu" loading="lazy" /><figcaption>Farářova poznámka z konce roku 1772. SOA v Plzni. <a href="/zdroj/klic/">Přepis a překlad</a>.</figcaption></figure>
   ```
   `alt` = co je vidět, popisek = co to je, odkdy, autor, odkud a licence. Víc malých vedle sebe obal `<div class="pribeh-fotky">`.

### Udržování
**Mazat jen po schválení:** smazání nebo sloučení příběhu, vypuštění kapitoly i zajímavosti, kterou příběh nahradil, nejdřív předlož uživateli: co,
proč a kam se obsah přesunul. Trvalé svolení psát nové příběhy pro mazání ani pro citlivé věci (`soukromi.md`) neplatí.

Příběhy patří k datům: po nálezu a před nasazením spusť po `npm run data` `python3 -I tools/pribehy_kontrola.py`. Vypíše, co se
u osob v příbězích změnilo, a příběhy bez zdroje, bez kresby, jednotvárné kresby, příběhy zahlcené daty nebo příliš dlouhé. Změny promítni do příběhu, do úvodu
a do příběhů, které na něj navazují, a ulož `--schval`. Příběhy o týchž lidech na sebe odkazují a neodporují si.
**Příběh, který přeroste,** nekrať na úkor děje, ale rozděl na dva nebo víc dílů: každý má vlastní téma, kresbu a konec, díly na sebe odkazují.
**Dlouhý starý příběh** rozděl: hlavní linii přepiš podle pravidel výš, z odboček udělej vlastní příběhy. Žádný údaj neztrať
(Jak psát).
