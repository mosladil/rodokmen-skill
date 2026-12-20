# Měření: daří se nám podcast?

Každý díl se měří stejně a výsledek zůstává v `podcast/MERENI.csv`, společném pro všechny rody. Podle něj se rozhoduje, co
změnit v dalším dílu a co si vzít do podcastu o dalším rodu.

**Čísla nikdy nerozhodují o obsahu.** Počítadlo neumí poznat, jestli je událost vysvětlená, jen kolik slov o ní padlo. První díl prvního rodu
měl všechny hodnoty v mezích a posluchači v něm chyběl celý kontext doby.

Jsou tři druhy měření. Když si odporují, platí **posluchač > první poslech > počítadlo**.

## 1. Počítadlo
`podcast.py mereni <díl>` spočítá z textu a z `vrstvy.txt`:

| Údaj | Co hlídá | Výchozí hodnota |
|---|---|---|
| `roky_5min` | letopočty na pět minut | do 8; nad 12 je to výčet |
| `cisla_5min` | všechna čísla na pět minut | do 55; nad 75 je to výčet |
| `nevime_5min` | „nevíme“, „zápis neříká“ a podobné na pět minut | do 2; při 5 to posluchač čeká předem |
| `rodina`, `misto_zivot`, `cechy`, `svet` (v %) | poměr vrstev | bez hranic, jen k porovnání dílů |
| `bez_rodiny_min` | nejdelší úsek, kde rodina nezazní | do 4 minut |

Hranice čísel jsou z devíti dílů dvou rodů: u dílů, které posluchač označil za „jedno datum za druhým“, vycházelo 15 letopočtů
a 80 čísel na pět minut, u pochválených 11 a 71, po přepsání 5–7 a 35–53. Délka vět a počet jmen je nerozlišily, proto se podle
nich nerozhoduje.

## 2. První poslech
Nový agent, který díl nepsal a nezná sumář, přečte scénář **jednou** od začátku do konce a odpovídá zpaměti, bez vracení.
Kontrolor mu předem připraví ze sumáře deset otázek: 3 rodina (kdo, čí syn, co se mu stalo), 3 místo a život lidí,
2 Čechy, 2 „proč“. Dějiny zná líp než posluchač, proto se ho na ně ptej „co o tom řekl díl“, ne „co to bylo“. Do `hodnoceni.txt` zapiš:
- `porozumeni`: kolik z deseti odpověděl správně. Cíl 8.
- `ztraceno`: kolikrát nevěděl, o kom, kde nebo kdy je řeč. Cíl 0, každé místo se opraví.
- `bez_opory`: kolik tvrzení nemá oporu v sumáři (z kroku 7.1). Musí být 0, jinak díl nejde ven.

**„A proč mi to říkáš?“** Po každé části, než začne číst další, agent vypíše věci, u kterých se tak zeptal: zajímavost bez vysvětlení, předmět,
jméno, částku nebo událost, o které v tu chvíli neví, k čemu je. Nehádá, že se to vysvětlí později, a jen cituje větu a dopíše svou otázku. Kontrolor seznam
zapíše do `kontrola.md` a u každé věty rozhodne: vysvětlit hned, přesunout tam, kde dává smysl, nebo vynechat.
Je to zkouška: až díl uslyší uživatel, porovnej jeho výtky s tímhle seznamem a do `RADA.md` napiš, kolik jich agent zachytil předem.

Agent není člověk: pamatuje si víc a nenudí se. Špatný výsledek je varování, dobrý není důkaz.
Ber od něj **místa, kde se ztratil, a obraty, které ruší**. Jeho známky (pozornost, vtažení) se nezapisují: po velké opravě
prvního dílu zůstaly stejné a radily opačně než skutečný posluchač: agent chtěl víc rodiny, člověk víc dějin. Dva poslechy stačí, pak rozhoduje člověk.

## 3. Posluchač
Po poslechu celého dílu se zeptej uživatele, a kdo další z rodiny bude chtít, ať odpoví taky. Známky 1 (vůbec) až 5 (úplně):

| Klíč | Otázka |
|---|---|
| `nit` | Věděl/a jsi pořád, o kom je řeč, kde a kdy? |
| `pozornost` | Udržel tě díl, aniž ses myšlenkami zatoulal/a? |
| `vtazeni` | Uměl/a sis to místo a život v něm představit? |
| `lide` | Zajímalo tě, jak to s těmi lidmi dopadne? |
| `dejiny` | Dozvěděl/a ses něco nového o té době a kraji? |
| `pomer` | Kolik bylo rodiny? 1 málo, 3 tak akorát, 5 moc. |
| `vyhrady` | Všiml/a sis, že se často říká „nevíme“ nebo „nejspíš“? 1 rušilo to, 3 všiml/a, ale nevadilo, 5 nevšiml/a. |
| `dalsi` | Pustil/a by sis další díl? |

Otázky dej do `<díl>/dotaznik.md` se šipkami, ať se dají vyplnit kdykoli nebo nadiktovat. Většina lidí poslouchá na cestě a napůl,
a tak má díl obstát i tam. Proto se ptej i na `poslech` (na cestě, v klidu, po kouskách) a nejdřív na to, co utkvělo.

Otevřené otázky: Které tři věci ti utkvěly? Kde ses ztratil/a nebo nudil/a (stačí přibližná minuta)? Co bys chtěl/a víc?
První čtyři známky odpovídají čtyřem stránkám, které měří ověřený dotazník poutavosti příběhu (Busselle – Bilandzic 2009:
porozumění, pozornost, vtažení, citové zapojení), https://opus.bibliothek.uni-augsburg.de/opus4/files/39512/39512.pdf.
Z víc posluchačů zapiš průměr a jejich počet (`posluchacu`).

Hned pod známky dej otevřenou otázku: **Která událost nebo věc zazněla a ty jsi nevěděl/a, co to bylo?** Chválu i výtku zapiš doslova.

## Zápis
`<díl>/hodnoceni.txt`, řádky `klíč: hodnota`; `typ` je `casovy` nebo `podrobny`, `zmena` říká, co se proti minulému dílu zkouší.
`podcast.py mereni <díl>` je spojí s počítadlem a uloží. Nová verze textu dostane nový řádek, stará zůstane. Známky patří
k té verzi, kterou posluchač slyšel. Otevřené odpovědi napiš do `RADA.md`.

## Jak podle toho rozhodovat
1. Porovnávej jen díly stejného typu a nejdřív v jednom rodu.
2. **Mezi dvěma díly změň nejvýš dvě věci** a předem napiš do `zmena`, co má stoupnout. Jinak nepoznáš, co pomohlo.
3. Kde hledat příčinu:

| Slabé | Nejdřív zkontroluj |
|---|---|
| `nit`, `ztraceno` | ukotvování osob a skoky v čase, pak `roky_5min` |
| `pozornost` | místa, která posluchač jmenoval; `cisla_5min`; jestli události spojuje příčina |
| `vtazeni` | podíl `misto_zivot`, konkrétní obrazy místa |
| `lide` | `bez_rodiny_min`, jestli je u lidí řečeno proč a co je to stálo |
| `dejiny` | jestli je každá událost vysvětlená podle vzoru v `sumar.md`, ne jen zmíněná |

4. Co zabralo, zapiš do `RADA.md` jako pravidlo řady. Výslovné pravidlo od uživatele smí do skillu hned. Co plyne jen z měření a známek, až když to vyjde i u druhého
   rodu, do té doby je to vkus jednoho posluchače nebo vlastnost jedné látky. **Do skillu vždy až se souhlasem uživatele.**
5. Nový rod začíná s hodnotami nejlépe hodnoceného dílu téhož typu. Po jeho prvním dílu se porovná, jestli platí i tam.
6. Čísla nejsou cíl. Autor je nedostává jako zadání nad rámec `pro_autora.md`, jinak bude psát pro počítadlo. Z několika dílů
   nejde počítat statistika, jen poznat směr.
