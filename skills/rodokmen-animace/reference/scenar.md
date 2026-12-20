# Scénář animovaného dílu (zadání pro Fable)

Scénář píše agent s modelem `fable`. Dostane cestu k `sumar.md` dílu podcastu a toto zadání. Nic nedohledává.

## Podoba
- Jeden vypravěč mimo obraz, plochá kreslená animace. Hrdinou je rod, ne jeden člověk.
- Délka 3–5 minut, asi 2 slova za vteřinu (480 slov ≈ 4 minuty). Storyboard 6–10 záběrů na minutu.
- **Humor se nevymýšlí od nuly**, stojí na osvědčených postupech a na prameni: running gag (třeba ceny v kravách a „krávy mlčí“),
  kontrast velkých dějin a malého člověka, obraz doslova ilustruje citát z pramene, suchý vypravěč, trojí opakování
  s překvapivou třetí položkou, úřednická pedanterie.
- **Srovnání** velikosti, ceny nebo vzdálenosti s něčím, co si dnešní dítě představí (fotbalové hřiště, autobus), ale jen tam, kde pomáhá.
- Nesměje se smrti, nemoci, chudobě ani trestům.
- **Drobnosti pro pozorné (easter eggs):** 5–7 na díl, nikdy v každém záběru. Malá němá gesta vedle hlavního děje:
  někdo šlápne na hrábě, jeden zlaťák pro faráře upadne a odkutálí se, písař se šťourá brkem v nose, z vah odpadne prkno,
  za oknem projde kazatel, který „ještě nedorazil“, kráva vykoukne, když se počítá do pěti, kráva se zděšeně dívá,
  když ji mají rozdělit na čtvrtiny. Smí jen to, co neodporuje faktům a nesměje se smrti, nemoci, chudobě ani trestům.
- **Dobu ukazuje obraz:** u dílů z historie je pořád vlevo dole letopočet (neznámý jako „cca 1800“); ve storyboardu u každého záběru rok.
- **Kdo komu:** u koupě a předání napiš do storyboardu, co jde kterým směrem, aby to bylo vidět i bez slov.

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
