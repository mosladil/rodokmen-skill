# Nezávislá kontrola čtení a vazeb

Hlavní konverzace po sobě chyby hledá špatně: už ví, co má v zápisu být. Kontrolor to neví. Čte zápisy naslepo,
teprve potom vidí data, a u každého předka se ptá, čím je vazba na rodiče a dítě doložená.

| | Malá kontrola | Velký audit |
|---|---|---|
| Kdy | po uzavřené větvi | u milníku (hotová velká větev, před zveřejněním webu) |
| Kdo | 1 pomocník na silnějším modelu s vysokým úsilím | více pomocníků, viz Uspořádání velkého auditu |
| Co | jen nové zápisy a vazby | výběr zápisů přímých předků, všechny vazby přímé linie, postup, vynechané cesty |
| Příprava | `python3 -I tools/naslepo.py pracovni/kontrola_<datum>_<větev> --od <uložení před začátkem větve>` | `python3 -I tools/naslepo.py pracovni/kontrola_<datum>_audit --audit 40` |

Spotřeba pomocníka (orientačně): malá kontrola 8 zápisů 240–350 tisíc tokenů a 4–7 minut, tedy 30–45 tisíc na zápis;
audit několikanásobně víc. Ověření nálezů hlavní konverzací v tom není.
**Před spuštěním to uživateli řekni a počkej na souhlas.** Souhlasí-li s malými kontrolami napořád, zapiš to do `STAV.md`.

## Uspořádání velkého auditu
- **Zápisy:** jeden silný model, každý pomocník nejvýš 20 zápisů (dostane rozsah čísel z `seznam.md`), body 1–4.
- **Vazby přímé linie:** dva pomocníci s různými modely, každý sám, body 5–7.
- **Ověření:** nálezy projde na snímcích další pomocník – kontroloři se v jednotlivých čteních taky mýlí.
- U každého zápisu zkontroluj, že všechny jmenované osoby jsou v datech.

Zkušenost z jednoho projektu: 173 zápisů (9 pomocníků po 20, 2 na vazby, ověření) – 309 oprav;
žádná vazba rodič–dítě nepadla.

## Postup hlavní konverzace
1. Ulož projekt (git), ať kontrolor čte ustálená data. Během kontroly do `data/` nepiš.
2. Připrav obrázky (tabulka). Zápisy z dokončených kontrol audit sám vynechá (`data/zkontrolovano.json`).
3. Spusť pomocníka (ne kopii vlastní konverzace – viděla by tvé závěry). Do zadání zkopíruj text níže a doplň
   `<PROJEKT>`, `<SLOŽKA>` a `<KDO>`. **Nepřidávej vlastní závěry ani podezření.**
4. Každý nález ověř sám na snímku (třetí čtení). Z těch, které se týkají data, domu, jména nebo příbuzenství, udělej
   **stránku rozhodnutí** (po osobách; výřez + současná data + kontrolní čtení + volba opravit / ponechat / dohledat /
   jinak, s odkazem na lokální stránku knihy). **Data se mění až podle uložených rozhodnutí uživatele.**
   Ostatní ověřená čtení (povolání, přídomky, doplněná slova) zapiš rovnou do přepisu; při opravě jména zkontroluj i přepis.
   Našel-li něco jen jeden ze dvou, není to slabší nález.
   Shoda kontrolora s daty stav `prob` na `doc` nemění – modely jsou příbuzné a mohou chybovat stejně.
5. Každý nález skončí v přepisu, na stránce rozhodnutí, nebo v deníku jako zamítnutý či otevřený, nikdy jen v souhrnu
   konverzace. Uživateli to stručně shrň a teprve pak označ zápisy za zkontrolované:
   `python3 -I tools/naslepo.py <SLOŽKA> --hotovo`. Nedokončenou kontrolu takto neoznačuj.

## Prověrka vazeb od výchozí osoby
Kdy: uživatel chce ověřit správnost stromu, před zveřejněním webu, nebo když se některá vazba ukáže jako omyl. Dělá ji hlavní
konverzace sama. Cíl: žádná větev nepokračuje omylem cizím rodem.

**Zásady:** posuzuj vazbu dítě–rodič, ne osobu (i osoba s vlastním zápisem může být cizí), otcovství a mateřství zvlášť.
Hledej, co vazbu vyvrací. Prověř i vazby vedené jako `doc`. Chyba zneplatní vše nad ní, proto jdi po generacích nahoru a nad
neověřenou vazbou nepřidávej nové předky.

**1. kolo, jen z toho, co už v projektu je.** Každá vazba dostane stupeň:

| | |
|---|---|
| A | zápis jmenuje dítě i rodiče a je to jistě naše dítě (navazuje svatba, úmrtí, dům nebo manžel) |
| B | přímý zápis chybí, drží ji aspoň dva nezávislé doklady a jmenovci jsou vyloučení |
| C | jedna shoda, cizí soupis nebo strom, rodinné podání, nebo nevyloučený jmenovec |
| D | něco jí odporuje |

U každé se ptej:
- Žil rodič, když má žít, a byl mrtvý, když ho zápis uvádí jako zemřelého?
- Nezemřelo dítě z nalezeného křtu dřív, než se náš předek oženil? Není poblíž jiný křest téhož jména?
- Sedí věk, dům, povolání, panství, vyznání a fara? Věk matky a odstup sourozenců? Nebyla mezitím jiná manželka?
- Nepochází rodné příjmení jen ze svatby jiného páru stejných křestních jmen?
- Neodporují si přepis, shrnutí a údaj u osoby? Nenašla něco už dřívější kontrola?

Kmotři a svědci jsou jen podpůrná stopa. U nejbližších generací platí i rodné a oddací listy; co chybí, shrň do jednoho dotazu
na uživatele. Roztřídí-li část vazeb skript, řekni kolik a namátkou ověř aspoň 20 jeho A v přepisech.

**2. kolo, archivy.** Jen C a D, od nejbližší generace, v ní nejdřív vazba, na které stojí nejvíc předků
(`python3 -I tools/vazby.py --vse`). Předem napiš, který zápis by ji potvrdil a který vyvrátil, a hledej oba. Po dvou
neúspěšných cestách jdi na další; nedostupný zápis veď na žádost nebo badatelnu.

**Co měnit:** poznámky a stav podle zjištění sám. Odpojení nebo výměnu předka navrhni uživateli s doklady pro i proti
a počtem předků, kterých se týká, a proveď až po jeho souhlasu.

**Výstup:** `pracovni/proverka_vazeb.md` (generace, dítě, rodič, stupeň, doklad, co chybí, kolik předků na ní stojí, výsledek)
a průběh ve `STAV.md`. Příště prověř jen nové a změněné vazby a ty, které nejsou A. Uživateli řekni, kolik je A–D
v každé generaci, kam až vede nepřerušená řada A a deset nejrizikovějších vazeb.

## Zadání pro malou kontrolu
> Jsi nezávislý kontrolor rodokmenu v `<PROJEKT>`. Hledáš chyby, ne potvrzení. Piš česky.
>
> **Omezení:** žádná síť. Do `data/` nic nezapisuj, piš jen do `<SLOŽKA>/<KDO>/`. Nespouštěj další pomocníky. Nic nemaž.
>
> **1. Čtení naslepo.** V `<SLOŽKA>/naslepo/` jsou obrázky a `seznam.md` (druh zápisu a místo na obrázku). Dokud
> neuložíš `cteni.md`, neotvírej `<SLOŽKA>/klic.json`, nic v `data/`, `web/` ani jiné složky v `pracovni/` – ani když ti
> `CLAUDE.md` nebo skill říká, že máš začít čtením `data/STAV.md`. U každého
> zápisu přečti ze zvětšených výřezů (`python3 -I tools/overit.py <obrázek> x0,y0,x1,y1 <SLOŽKA>/<KDO>/v_<číslo>`):
> datum, jména, příjmení, rodiče, věk, místo a číslo domu, povolání, poznámky na okraji. Nejisté „(?)“, nečitelné
> „[…]“, nic nedomýšlej. Není-li v rámečku celý zápis, napiš to. Ulož do `cteni.md`.
>
> **2. Porovnání.** Teprve teď otevři `klic.json` a porovnej se `data/prepisy.json`, `data/zaznamy.json`
> a `data/osoby.py`. `cteni.md` už neměň. U každého rozdílu se vrať k obrázku a napiš, které čtení je lepší a podle čeho
> (tvar písmen, stejné písmeno nebo číslice jinde u téhož písaře).
>
> **3. Vazby.** U každé osoby, kterou tyto zápisy dokládají: co přesně dokládá vazbu na rodiče a na dítě? Mohl by to být
> jmenovec? Sedí věk, dům, povolání, vyznání a obec? Je stav (`doc` / `prob`) oprávněný?
>
> **4. Zpráva** `zprava.md`: tabulka nálezů podle závažnosti (klíč nebo číslo osoby, co je v datech, co čteš ty, důvod,
> jistota, co by rozhodlo), pak zápisy, které obstály. Co jsi nestihl nebo nešlo přečíst, výslovně uveď.

## Zadání pro velký audit
> Body 1–4 ze zadání pro malou kontrolu (jen pro přidělená čísla zápisů). Pomocník na vazby místo nich dostane body 5–7:
>
> **5. Přímá linie.** Projdi `P` v `data/osoby.py` od výchozí osoby nahoru. U každé vazby rodič–dítě urči doklad
> (klíč zápisu nebo dokument) a stupeň A–D podle 1. kola v `reference/kontroly.md` → Prověrka vazeb. Vypiš vazby
> slabší než A a ty s více kandidáty, a kolik předků nad nimi by padlo, kdyby byly špatně.
>
> **6. Postup.** Projdi `data/research_log.md` po částech. Které výsledky „nenalezeno“, na nichž stojí další
> rozhodnutí, nejsou doložené přečtenými snímky? Mohla být ves u jiné fary nebo příjmení psané jinak?
>
> **7. Vynechané cesty.** Nejvýš 10 návrhů podle poměru přínosu a práce: koho by to dalo, ve které knize, proč to
> čekáš a že to v deníku ještě není.
>
> Zprávu začni shrnutím do 15 řádků: nejvážnější nálezy a zda bys rodokmenu v této podobě věřil. Žijící lidi nerozebírej.
