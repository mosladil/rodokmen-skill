# Sumář dílu (`sumar.md`)

Jediný soubor, který autor scénáře dostane. Projekt ani rešerši nevidí, takže v něm musí být všechno.

- **Odrážky, ne příběh.** Data, souvislosti a podrobnosti, stručně a věcně. Formulace ladí autor.
- **Od dějin k člověku.** Látka je seřazená po obdobích. Každé začíná obrazem doby (Čechy, místo, jak se žilo, co to znamenalo pro člověka) a teprve
  v něm jsou události rodiny. Časová osa je jen rejstřík, vyprávět se musí dát z oddílu 5.
- **Celý kontext do detailu.** Když autorovi něco chybí, je to chyba sumáře.
- **Zásobárna, ne osnova.** Obsahuje všechno použitelné, i když se to do dílu nevejde. Kvůli délce dílu se nic nekrátí
  a látka se nedělí na části. Běžně 8 000–15 000 slov.
- **Každý údaj má druh a zdroj se stranou**, i ten, který zní samozřejmě. Návrh musí být od údaje poznat.

## Druhy tvrzení
| Značka | Co to je | Co u toho musí být |
|---|---|---|
| `D` | doložené o naší rodině | zdroj |
| `O` | dovozené ze stejného stavu, místa a doby | zdroj, koho a kde popisuje, kdy to neplatilo |
| `R` | rodinné vyprávění | kdo to vyprávěl a kde je to zapsané |
| `K` | obecné dějiny | zdroj |

## Osnova souboru
```
---
rod: …            dil: 2 z 5        nazev: …
obdobi: 1701–1799 verze: 1 (datum)  delka: asi 40 minut
predci: číslo, jméno, roky, role v dílu
druh: časový / podrobný / vzpomínkový / o místě
tempo: desetiletí / měsíce   (podle něj autor říká věk, pro_autora.md)
tema: věcná otázka na dobu, ke které se díl vrací; u vzpomínkového „žádné“
---
## 1. Pokyny pro autora        text z pro_autora.md, přání uživatele k dílu, schválené úryvky jako vzor tónu
## 2. O čem díl je              **svět jako zařazení století: 4–5 velkých věcí do zásoby (v dílu zazní 2–3), které zná každý, a jak spolu souvisely, na 6–8 vět; totéž kratší pro další století**; jaké období českých dějin to je a co se v něm změnilo; co rodina na začátku a na konci měla, co se změnilo, co si má posluchač odnést
## 3. Kdo je kdo a kde je doma  předci, příbuzní, sousedé (věk, dům, vztah, výslovnost jména); vsi a vzdálenosti
## 4. Časová osa                tabulka: rok | Čechy | kraj a panství | rodina (věky)
                               a co posluchač zná ze školy
                               a pod tím „### Kdo z nás tehdy žil“: ke každé velké události jeden, nejvýš dva předci a jejich věk nebo chvíle života,
                               nad tabulkou řádek „- jména pro kontrolu: …“ (výraz se jmény rodiny, bez cizích jmenovců)
## 5. Látka                     po obdobích: nejdřív obraz doby, pak předci a události, viz vzory
## 6. Jak se tehdy žilo         co platí pro celý díl: dům, jídlo, práce, dávky, peníze, svatba, dědění, nemoc, víra; koho se to týkalo a koho ne
## 7. Míry a peníze             každé číslo z dílu a jeho převody; pro každou dobu řádek „- **Kupní síla <roky>:** …“ (kráva, roční mzda čeledína)
## 8. Návrhy vyprávění          2–3 možné začátky, závěr, pořadí, co kde připomenout
## 9. Co vyložit a co jen ukotvit  tabulka: věc | vyložit podrobně tady / jen ukotvit | ukotvující věta | kde je věc vyložená (z `podcast/REJSTRIK.md`; odkaz na ni jen volitelný)
## 10. Nejistoty a zákazy       otázky bez odpovědi, sporné věci, co neříkat, citlivé věci, časté omyly;
                               „### Otázky pro rodinu“: neznámé pohnutky a rozhodnutí předků (proč odešel, proč se přihlásil).
                               Do dílu nepatří, jdou do úkolů projektu jako otázky pro příbuzné
## 11. Zdroje                   úplný seznam s odkazy
## 12. Změny                    od druhé verze: co je nové a kterých částí scénáře se to týká
```

**Stejná jména (oddíl 3).** Když se jméno v dílu opakuje, dej každému pevné označení, které autor drží od začátku do konce
(„Jan z Loukoviček“, „mladší Jan“, „syn Jan“). Vedlejší osoby téhož jména vynech, nebo je nech beze jména.

**Jedna měna (oddíl 7).** Vyber jednu, ve které se počítají všechny ceny dílu, a ostatní částky do ní převeď. Posluchači se dvě
měny a tři míry slijí.

## Vzor období (oddíl 5)
Vychází z `DOBA.md`. Každé období ho má celý, i když se rodiny dotkl jen nepřímo. Nadpis `### Období` a názvy řádků zachovej,
kontroluje je `podcast.py sumar`. Pod řádkem může být, kolik odrážek látka unese. Události rodiny jsou pod tím jako `####`.
```
### Období 1701–1715: daně na válku a strach z moru
- Čechy: kdo vládne, co nařídil, daně, odvody, mor, úroda; co posluchač zná ze školy (K, zdroj)
- místo: co se stalo ve vsi, na panství a v kraji, co sem dolehlo a jak to tam vypadalo (D/O, zdroj)
- jak se žilo: den a rok chalupníka, co jedl, kolik dní pracoval pro pána (O, zdroj)
- ženy a děti: co dělala hospodyně, nádenice nebo vdova, kolik dětí přežilo, kdy šly do služby; co z toho víme o našich (O/D, zdroj);
  když zdroj nic nemá, „nic doloženého“ a autor o nich mlčí
- co to znamenalo pro člověka: o kolik víc platil na daních, co směl a nesměl kvůli moru, koho odvedli (O, zdroj)
- co posluchače překvapí: …
- most k rodině: příčina / podmínky / souběh – jednou větou, proč tohle vyprávíme u Nováků
```

## Vzor velké události (oddíl 5)
Autor nesmí nic přidat z paměti. **Co tu chybí, to posluchač neuslyší.** Proto má každé období aspoň jednu velkou událost a u každé
všechny řádky, i když jsou to věci, které „každý zná“. Platí i pro misie, mor, neúrodu nebo povstání. Názvy řádků hlídá `podcast.py sumar`.
```
#### Událost: sedmiletá válka 1756–1763
- co to bylo: … (K, zdroj)
- proč vznikla: … (K, zdroj)
- kdo: strany a hlavní lidé, u každého kdo to byl a co chtěl (K, zdroj)
- průběh a konec: jak to šlo za sebou a ve kterých letech, kdo vyhrál, co konec války nebo sporu znamenal pro naši zemi (K, zdroj)
- v našem kraji: kudy vojsko táhlo, co tu nechalo, co bylo vidět a slyšet (O, zdroj)
- pro obyčejného člověka: co musel dát, strpět nebo změnit (O, zdroj)
```

## Vzor „Jak jsme předky našli“ (první díl řady, oddíl 5)
Má ho první díl každé řady. Podrobný výklad o druzích pramenů ale patří jen do prvního rodu, u dalších je v řádku „prameny“
jen ukotvující věta (oddíl 9). Vychází z `PRAMENY.md`. Nadpis a názvy řádků zachovej, kontroluje je `podcast.py sumar`. V oddílu 8 navrhni, kde ve vyprávění
zazní, obvykle u nejstaršího předka. Vykládej na vlastním nálezu rodu, ne obecně.
```
### Jak jsme předky našli
- nejstarší předek: kdo to je, kde a kdy je zapsaný, jak jistá je vazba (D/O, zdroj)
- cesta k němu: krok 1 … krok 4, u každého zápis, který ho dokládá (D, zdroj)
- prameny: matriky / pozemková kniha / soupis: kdo je psal a proč, koho vynechal, odkdy jsou, kde leží (K/D, zdroj)
- proč ne dál: matriky fary začínají 1676, soupis nepsal děti, urbář nepsal podruhy (D, zdroj)
- omyly a nejistoty: koho jsme měli za předka a proč to neplatí
- co by ještě pomohlo: co zbývá projít a jakou to má naději
```

## Vzor rejstříku (`podcast/REJSTRIK.md`)
Jeden řádek na věc. „Hledat“ jsou začátky slov oddělené čárkou, podle nich hledá `podcast.py opakovani`.
```
| věc | hledat | podrobně v | ukotvení jednou větou |
|---|---|---|---|
| gruntovní knihy | gruntov, pozemkov | novakovi/d1-1651-1760 | knihy o tom, kdo který dům držel a za kolik ho koupil |
```

## Vzor jedné události (oddíl 5)
Vychází z listu předka. Rodina, místo i čísla jsou smyšlené.
```
#### 1712 – Novákovi prodávají grunt ve Lhotě
- doba: třetí rok po kruté zimě, daně na válku se zvedly (K, zdroj) – podmínky, příčina doložená není
- D: 3. 4. 1712 koupil Václav Malý grunt čp. 5 od Jana Nováka za 120 kop; dluh 30 strychů žita (pozemková kniha, s. 88)
- D: Janovi je 51 let, synovi Matějovi 19 (matrika, s. 14 a 31)
- D: týž rok prodali pro dluhy i dva sousedé, čp. 3 a 9 (pozemková kniha, s. 85 a 90)
- O: dluhy se strhávaly z ceny; na panství doloženo 1735 (pozemková kniha, s. 102), pro 1712 ne
- převody: 10 ročních dávek téhož gruntu po 3 strychách (urbář, s. 7) / čtvrtina ceny gruntu (cena žita: s. 89)
- ukotvení: grunt stojí na horním konci vsi, čtvrt hodiny od kostela
- citát: „…“ (doslova ze zápisu, s. 88)
- vede k: Matěj se 1715 žení jako podruh
- proč je to zajímavé: další grunt koupí až Matějův syn
- nevíme: proč dluh vznikl; kde rodina bydlela po prodeji
```

Hotový sumář projde koly s oponentem (`reserse.md`).
