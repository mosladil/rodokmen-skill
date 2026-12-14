# Rychlá ukázka

Jeden kratší díl na zkoušku pro někoho, kdo podcast ještě neslyšel. Cíl je **text první části do půl hodiny a celý scénář asi do hodiny**,
bez namluvení. Pravda se nekrátí, krátí se rozsah: méně období, méně zdrojů, méně kol kontroly.

## Co uživatele čeká
Řekni mu to hned na začátku, třemi větami: co dostane, za jak dlouho a že ukázka stojí hlavně na tom, co už v rodokmenu je.
Polož **nejvýš tři otázky naráz**, každou s doporučením a s možností „Souhlasím se vším, pokračuj“:
1. Který rod? Doporuč ten, o kterém je v datech nejvíc.
2. Je v něm něco citlivého, co vynechat?
3. Bude si ukázku jen číst, nebo ji namluví?

Na nic dalšího se neptej a na nic nečekej. Znělka je vestavěná, hlas doporučený, řadu dílů nenavrhuj.

## Který díl
Ukázkou je první díl rodu, zkrácený na **2–3 období, 4–5 částí, 12–18 minut**, i s krátkým „Jak jsme předky našli“ (2–3 minuty).
Když o nejstarších předcích víme jen jména a data, vezmi dobu, o které toho víme nejvíc, a řekni proč. V hlavičce sumáře pak
není `dil: 1`, ale `dil: ukázka`, a hledání předků stačí ukotvit dvěma větami.

Rodokmen musí mít v té větvi aspoň tři generace se zdroji. Nemá-li, řekni to a nabídni nejdřív skill `rodokmen`.

## Postup
| Krok | V ukázce | Co počká na celý díl |
|---|---|---|
| Inventura | jen předci vybrané doby, jejich zápisy a příběhy, stránka obce | ostatní generace |
| Rešerše | co je v projektu, `dejepis.md` a **nejvýš 6 zdrojů z webu, které jdou číst hned**; po dvou na místo, na život lidí včetně žen a dětí a na dobu | archivy, knihy k naskenování, vše za přihlášením, Gemini, celé závěrečné práce (přečti jen kapitoly, které se týkají místa a stavu) |
| Sumář | úplná osnova, ale 3 000–5 000 slov; musí projít `podcast.py sumar` | vyčerpávající zásobárna |
| Oponent | jedno kolo a jen na údaje, které zazní: zdroj, místo, doba, druh tvrzení a „Chyby, které se opakují“ | druhé kolo a dohledávání odpovědí |
| Scénář | pomocník tady, jedna verze | – |
| Kontrola | porovnat se sumářem, `podcast.py zlozvyky`, opravit | první poslech, poměr vrstev, měření |

Místo, život lidí a dobu mohou hledat tři pomocníci naráz. Uživateli **pošli první část hned, jak je zkontrolovaná**, zbytek potom.
Když se něco nenajde napoprvé, nehledej dál: zapiš to do `OTAZKY.md` a v dílu to vynech.

## Co se nezkracuje
- Všechno má zdroj, který jsi otevřel a přečetl. Co zdroj nemá, v ukázce nezazní.
- Dovozené je poznat od doloženého. Žijící osoby se vynechávají.
- Každé období má Čechy, místo, život lidí i rodinu a aspoň jednu velkou událost vysvětlenou celou (vzor v `sumar.md`).

## Po ukázce
Řekni uživateli, kolik zdrojů jsi použil a co se vynechalo. Zeptej se, co se mu líbilo a co ne, a nabídni:
1. **Dodělat tenhle díl pořádně.** Výpisky, sumář i `OTAZKY.md` zůstávají. Pokračuje se krokem 2 tam, kde ukázka skončila.
2. **Celou řadu** od kroku 2. Řekni předem, že je to na víc sezení a že bude potřeba stahovat a číst závěrečné práce a knihy.
3. **Skončit** u ukázky.

Do `RADA.md` zapiš `rozsah: ukázka`, ať ji nikdo později nebere jako hotový díl. Skutečný čas práce zapiš vedle, ať se odhad nahoře dá opravit.
