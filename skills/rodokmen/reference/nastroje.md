# Nástroje, které nepotřebuješ pokaždé

Nejčastější jsou v `SKILL.md`. Všechny se spouštějí z kořene projektu `python3 -I tools/<nástroj>`.

## Zápis nálezu
**Jedním příkazem** (kroky 1–5, odkazy u osob a řádek deníku): `python3 -I tools/nalez.py nahled pracovni/x.json`
zkontroluje vstup a udělá výřez s rámečkem, po prohlédnutí `nalez.py zapis pracovni/x.json` zapíše data (formát vstupu
vypíše `nalez.py` bez parametrů). Osoby a fakta v `osoby.py` doplň předtím, nástroj k nim přidá jen odkaz.

**Děti rodičů:** jakmile máš u páru přečtené křty dětí (dítě v přímé linii + sourozenci v `SIDE`), zapiš rodiči fakt
`děti: Jan 1820, Marie 1822` – čte ho stránka Statistiky. Větu **nepiš z hlavy**: `python3 -I tools/deti.py <číslo | jméno>`
ji navrhne z dat (`--zapsat` ji zapíše, `--vse` projde všechny páry); `kontrola.py` varuje, když fakt nemá tento tvar.
**Víc zápisů najednou** (kroky 1–4, přepis a odkaz z osoby): `python3 -I tools/davka_zapisu.py pracovni/davka.json`
– jeden soubor se seznamem zápisů (snímek z Porta fontium nebo soubor, výřez, záznam, přepis, rámeček), `--zkouska`
jen vypíše příkazy. Zápis přes dvě stránky: `vyrez.py … --pripoj <druhý snímek> [x0,y0,x1,y1]`.

## Kontroly
`tools/kontrola_dat.py` (volá ho `kontrola.py`, nebo samostatně)
hlídá obsahové chyby: roky v `y` × fakta, roky z cizího stromu u `doc`, kandidátní zápis citovaný jako doklad,
zastaralé věty („neověřeno“, „křest se nečetl“), ženich „ledig“ v přepisu × „vdovec“ ve faktech
a svatby v pátek nebo v sobotu před rokem 1900 (datum možná špatně přečtené).
`tools/chronologie.py` (také ho volá `kontrola.py`) hlídá časovou návaznost u přímých předků: věk rodičů, dítě po smrti
rodiče, sňatek po úmrtí, věk zapsaný u úmrtí proti narození. Nález je důvod znovu ověřit ztotožnění (otec × syn stejného jména), ne přepsat rok. Ověřený
neobvyklý údaj odškrtni polem `overeno` (`reference/data.md`).

## Přehled
| Nástroj | K čemu |
|---|---|
| `badatelna.py` | osobní návštěva archivu: co tam čeká, uložení fotek z chatu (`badatelna.md`) |
| `narp.py` | který archiv má fondy k obci nebo panství (`zadosti.md`) |
| `kniha.py`, `sazba.py`, `kniha_podklady.py`, `stara_mapa.py` | tištěná rodinná kniha (PDF A4), stará mapa i na stránce obce; česká typografie pro tisk; staré mapy obcí, reliéf a řeky pro knihu (`kniha.md`) |
| `oprav_odkazy.py` | opraví v `data/pribeh.md` odkazy na osoby, jejichž adresa se změnila (po `npm run data`) |
| `digiarchiv.js` | pomocník do prohlížeče DigiArchivu: přiblížení zápisu, poznámky dobrovolníků, rozpis oddílů (`portaly.md`) |
| `zesil_snimek.py` | vybledlé písmo: originál a zesílená verze pod sebou |
| `naslepo.py` | zápisy bez jmen souborů pro nezávislou kontrolu (`kontroly.md`) |
| `vypraveni.py kontrola\|chybi\|podklady` | čtivé texty u osob: kontrola, komu chybí, fakta k psaní |
| `mailto.py <koncept.md> [--gmail] [--outlook] [--seznam]` | koncept žádosti → odkaz, který otevře hotový e-mail (nic neodesílá) |
| `dnes_domy.py` | k domu v `data/domy.json` s výřezem skici a třemi rohy (`mapa.georef`) stáhne z ČÚZK dnešní letecký snímek ve stejném rámci (posuvník tehdy/dnes na stránce obce) |
| `mezery.py` | mapa mezer: kolik předků známe v každé generaci po čtvrtinách stromu, hranice výzkumu a díry (chybí jeden rodič) – podklad pro výběr další větve |
| `datumy.py "text"` | ukáže, jak `chronologie.py` čte datum nebo `y` (rozmezí od–do) |
| `pribuznost.py` | předci, jejichž rodiče byli příbuzní: podle stromu, podle dispensu, a kde to nevíme; `--prijmeni` přidá stopy, `--pridej 350=140` vyzkouší ztotožnění bez zápisu do dat |
| `pribehy_kontrola.py [--schval]` | po `npm run data`: změny u osob z příběhů a co příběhu chybí (`pribehy.md`) |
| `kresba.py dily`, `srovnani` | díly a styl kreseb k příběhům, všechny kresby vedle sebe (`pribehy.md` → Obrázky) |
| `node web/scripts/povolani-kontrola.mjs [--schval]` | před nasazením: která povolání si web z faktů nově vyčetl a odkud |
