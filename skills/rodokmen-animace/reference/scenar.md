# Scénář animovaného dílu (zadání pro Fable)

Scénář píše agent s modelem `fable`. Dostane cestu k `sumar.md` dílu podcastu a toto zadání. Nic nedohledává.

## Podoba
- Jeden vypravěč mimo obraz, plochá kreslená animace. Hrdinou bývá rod, ne jeden člověk; u tematického dílu samo téma.
- Délka 3–5 minut, asi 2 slova za vteřinu (480 slov ≈ 4 minuty). Storyboard 6–10 záběrů na minutu.
- **Žádné bleskové záběry.** Každý obraz je vidět aspoň 2,5 vteřiny, lépe 4 a víc; kratší divák nestihne přečíst. Krátká věta nedostane
  vlastní obraz: vypravěč ji řekne k předchozímu záběru. Výčet („nejdřív…, pak…, nakonec…“) jde do jednoho obrazu, kde obrázky
  postupně přibývají a zůstanou stát. Ani rychlé střídání dne a noci nebo ročních dob, stačí jedna pomalá proměna.
- **Čeština** podle `reference/cestina.md` skillu `rodokmen-podcast`, autor ji dostane v zadání.
- **Má to být zábava:** vtipné, živé a přirozené vyprávění, ne výklad. To má přednost před úplností.
- **Vypravěč nepopisuje, co je vidět.** Dodává, co obraz sám neřekne: jméno, důvod, cenu, citát, pointu. Když kamera jede po cestě,
  neříká „vydáme se po cestě“, stačí „a teď kousek časem“. Přesun v čase a místě nese obraz. Výjimka: vtip z rozporu slova a obrazu.
- **Humor se nevymýšlí od nuly**, stojí na osvědčených postupech a na prameni: running gag (třeba ceny v kravách a „krávy mlčí“),
  kontrast velkých dějin a malého člověka, obraz doslova ilustruje citát z pramene, suchý vypravěč, trojí opakování
  s překvapivou třetí položkou, úřednická pedanterie.
- **Srovnání** velikosti, ceny nebo vzdálenosti s něčím, co si dnešní dítě představí (fotbalové hřiště, autobus), ale jen tam, kde pomáhá.
- Nesměje se smrti, nemoci, chudobě ani trestům.
- **Citát z pamětí a dopisů doslova**, i s chybou nebo zvláštností pisatele („MY MÁMA MASO“ neopravovat na „my máme maso“).
  U vzpomínek je původní znění to podstatné; text kolem citátu ho nepřepisuje.
- **Drobnosti pro pozorné (easter eggs):** 5–7 na díl, nikdy v každém záběru. Malá němá gesta vedle hlavního děje:
  někdo šlápne na hrábě, jeden zlaťák pro faráře upadne a odkutálí se, písař se šťourá brkem v nose, z vah odpadne prkno,
  za oknem projde kazatel, který „ještě nedorazil“, kráva vykoukne, když se počítá do pěti, kráva se zděšeně dívá,
  když ji mají rozdělit na čtvrtiny. Smí jen to, co neodporuje faktům a nesměje se smrti, nemoci, chudobě ani trestům.
- **Dobu ukazuje obraz:** u dílů z historie je pořád vlevo dole letopočet (neznámý jako „cca 1800“); ve storyboardu u každého záběru rok.
- **Kdo komu:** u koupě a předání napiš do storyboardu, co jde kterým směrem, aby to bylo vidět i bez slov.

## Aby se děti neztratily (doporučení, ne seznam k odškrtání)
Cíl je jediný: dítě ví, kde jsme a o kom je řeč. Jak to zařídit, vyber podle scény. Často stačí obraz, jmenovka nebo mapka
a vypravěč nemusí říct nic. **Když vysvětlení zdržuje nebo zní jako učebnice, vyhrává příběh.**
- Každý díl má hlavní příběh nebo téma. Může to být rodina, ale i řemeslo, ves nebo událost. Scéna k němu má patřit:
  posouvá děj, něco dovysvětlí, navodí dobu a atmosféru nebo pobaví. Rodina v ní být nemusí.
- Ubrat nebo zkrátit stojí za úvahu jen scénu, která od hlavního příběhu odvádí a dítě po ní neví, proč tam byla.
  Často stačí ji s příběhem spojit jednou větou nebo obrazem.
- Osvědčily se nejvýš dvě generace hrdinů. Starší předek jednou větou a obrazem, třeba cestou po časové ose rovnou na místo děje.
- Začni klidně: kde jsme, kdy a o kom to bude. I to může být vtipné.
- Vzdálenost řekni jednou, u místa, na kterém záleží („tři čtvrtě hodiny pěšky“). Jinde ji ukáže mapka.
- Vztah řekni, když postava přijde a dítě by ji neznalo. Znovu jen po velkém skoku v čase nebo když se plete s jinou,
  a pokaždé jinak: jednou věta, podruhé narážka („ten tříletý kluk“), potřetí jen barva vesty.
- Kdo se vrátí dospělý, ať je vidět už jako dítě.
- Přirovnání k dnešku jen tam, kde pomůže nebo pobaví.

## Řekni to jednou
Film má pár minut, dítě si pamatuje, co slyšelo před chvílí. Každý fakt má jedno místo, tam, kde nejvíc působí. Podruhé smí
zaznít, jen když přidá něco nového nebo je to pointa (vracející se vtip). Totéž platí pro formu: neuváděj každou ves, rok
a postavu stejnou větou.
Před odevzdáním:
1. `python3 -I ANIMACE_DIR/tools/opakovani.py <rod>/<díl>/vypravec.txt` vypíše opakované obraty, začátky vět a kolikrát zazní
   vzdálenost, rok, věk a příbuzenství. Jsou to místa k přečtení, ne zákazy.
2. Přečti text nahlas vcelku. Co zní jako výčet nebo odškrtávání bodů, přepiš nebo přesuň do obrazu.
3. U každé věty: ukáže to obraz i beze slov? Pak ji škrtni nebo řekni něco, co v obraze není.
4. U každého odstavce: je tu něco, kvůli čemu se dítě usměje nebo zbystří? Když dva za sebou nemají nic, přepiš je.

## Nejistota
V textu ani v obraze není „nevíme“, „není zapsané“, „možná“ ani otazník. Místo toho:
- Je-li nejpravděpodobnější výklad opřený o sumář (koupil místo „pro vystavení chalupy“ a později chalupu prodával), řekni ho rovnou:
  „Tak si postavil chalupu.“ Totéž platí pro práci doloženou u stejně postavených sousedů.
- Nemá-li oporu, celou věc vynech. Nic se kvůli tomu nevymýšlí: jména, čísla, data ani důvody jednání.
- Každé takové zjednodušení zapiš do `scenar.md` (oddíl 4) i s tím, co je doložené, a řekni ho uživateli při schvalování.
  Do dat rodokmenu se nepřenáší.
- Přibližná čísla („asi deset kop“) a pověry a omyly tehdejších lidí v textu být smějí.

## Co odevzdá do `animace/<rod>/<díl>/`
`scenar.md` s oddíly:
1. **Epizody** – tabulka rok, epizoda, bloky textu.
2. **Storyboard** – č., odhad času, rok, text vypravěče, co je vidět, co se hýbe, komický postup, drobnost (jen u 5–7 záběrů).
3. **Postavy a předměty k nakreslení** – oblečení a barvy podle doby a stavu.
4. **Fakta a odkud jsou** – každé tvrzení s řádkem sumáře.
5. **Výslovnost a čísla** – slova, která hlas může zkomolit, a náhrada pro každé.
6. **Studované zdroje** – krátké řádky do závěrečných titulků (pramen, roky, archiv).
7. **Značky AI Studia** – které použil a proč.
8. **Kdo a kde** – po scénách: kdo je v záběru, jak divák ví, kdo to je, kde jsme a čím scéna patří k příběhu
   (děj, vysvětlení, atmosféra, vtip).
   Jen pracovní kontrola srozumitelnosti: stačí, že to dítě vidí v obraze. Do textu se kvůli tabulce nic nepřidává.

`vypravec.txt` (čistý text) a `vypravec_ai_studio.txt` (stejný text se značkami výrazu). Vždy obě verze.

## Text pro hlas
- Číslovky a letopočty slovy a jednoznačně: „jeden zlatý“, ne holé „zlatý“ (hlas přečte „pět zlatých“); „Josef Druhý“, ne „II.“.
- Slova, která hlas komolí („napraví“ → „napaví“), obejde jiným slovem („dá do pořádku“).
- Díl je bez titulků, čísla tedy slyší divák jen od hlasu: musí znít jednoznačně.

## Značky Google AI Studia (prosinec 2026)
- **Gemini 3.8 Flash TTS:** značky ve špičatých závorkách, jen pauzy a zvuky hlasu: `<short pause>`, `<long pause>`, `<whispers>`,
  `<chuckle>`, `<sigh>`, `<gasp>`. Tón a tempo jen stylem na celý text (krátký anglický pokyn; dlouhý pokyn hlas rozhazuje).
- **Gemini 3.1 Flash TTS Preview:** hranaté závorky i pro tón a tempo uprostřed textu: `[slow]`, `[neutral]`, `[amusement]`, `[short pause]`.
- Značky vždy anglicky, i v českém textu, nikdy dvě těsně za sebou. Důraz: slovo VELKÝMI písmeny. Zaváhání: `...`, `--`.
- Místo, které má znít klidně (vážná zpráva po vtipu), dostane značku tónu nebo pauzu před sebou.
- Zdroj: https://ai.google.dev/gemini-api/docs/speech-generation. Modely se mění: Fable si dokumentaci před psaním přečte znovu.
