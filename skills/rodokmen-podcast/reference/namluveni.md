# Namluvení v AI Studiu přes prohlížeč

Pro uživatele bez API klíče. Claude ovládá stránku přes Playwright, uživatel jen přihlásí svůj účet Google. Vyzkoušeno v prosinci 2026
na řadě 14 dílů (přes 20 nahrávek za sebou). `T` = `PODCAST_DIR/tools`, `<model>` = model pro faster-whisper.

## Příprava
1. `python3 -I T/cely_dil.py text podcast/<rod>/<díl> [--deleni 01-07,08-14]`. Nahrávka do 50 minut prošla, kratší se lépe opravuje.
2. Otevři https://aistudio.google.com/generate-speech?model=gemini-3.8-flash-tts. Přihlášení nech na uživateli.
3. Nastav mluvčího a styl: „Create new dialog“, „Open voice settings“, vyhledat Algieba a kliknout, Escape, pak Style → Podcast.
   **Po každém načtení stránky se obojí vrátí na výchozí**, proto stránku mezi díly neobnovuj.

## Smyčka
Generování trvá asi šestinu až sedminu délky zvuku. Kontrola přepisem na procesoru je pomalejší, proto běží souběžně s dalším generováním.
1. `python3 -I T/namluveni.py skript <text.txt> <stažená.wav> <skript.js>`. Playwright čte skripty jen ze složky, kterou má povolenou.
2. Spusť ho (`browser_run_code_unsafe`, parametr `filename`). Po dvou minutách přejde do pozadí, výsledek přijde sám.
   - `STOP` = nesedí model, mluvčí, styl nebo vložený text. Oprav nastavení, nic se negenerovalo.
   - `CHYBA` = nahrávka nevznikla, v odpovědi je text stránky. „Failed to generate content“ bývá dočasné: zkus jednou totéž, pak kratší text.
     Píše-li stránka o kvótě nebo limitu, přestaň, řekni to uživateli a nezkoušej to obejít.
3. Hned pusť další text. Hotovou nahrávku mezitím zpracuj:
   `python T/cely_dil.py rozdel podcast/<rod>/<díl> <model> <nahrávka>` a `python T/namluveni.py cisla <text.txt> <model> <nahrávka>`.
   Přepis celé nahrávky se dělá jen jednou, uloží se vedle ní. **Přepisy pouštěj po jednom**, tři najednou se navzájem zdrží.
4. Slep díl (SKILL.md, krok 8) a ulož do gitu (jen MP3 a texty, WAV ne). Pak teprve další.

## Kontrola
Hlas zní plynule i tam, kde se splete, poslechem se chyba snadno přehlédne. Na 14 dílech řekl asi v každém druhém špatný letopočet
nebo počet (o rok, o deset), výjimečně vynechal větu nebo zopakoval odstavec.
- `rozdel` hlásí chybějící a přebývající věty, čísla ale přeskakuje. Na ta je `cisla`.
- Nález je jen podezření, většinou se spletl přepis. Rozhodne `python T/namluveni.py presne <model> <nahrávka> <od> <do>`:
  shodnou-li se všechny tři přepisy s vysokou jistotou na jiném čísle, spletl se hlas.
- Čas u nálezu ukazuje na nejbližší rozpoznané číslo. Je-li u hlasu `[]`, hledej i o půl minuty dřív.

## Opravy
Nepřemlouvej celý díl. Chybné části z celé řady sesbírej a namluv je najednou:
1. `python3 -I T/namluveni.py opravy <složka oprav> podcast/<rod>/<díl>:06 podcast/<rod>/<jiný díl>:04 …`
2. Namluv `<složka oprav>/cely_dil.txt` stejnou smyčkou, pak `cely_dil.py rozdel <složka oprav> …` a `cisla`.
3. **Opravu zkontroluj stejně přísně, než ji vložíš.** Může v ní být nová chyba nebo znovu tatáž. Vrátí-li se tatáž, další pokus se stejným
   textem nepomůže. Napiš číslo jiným tvarem jen v textu k namluvení („šedesát dva“ → „dvaašedesát“), scénář se nemění.
   Jiná formulace už je změna textu: nejdřív ji ukaž uživateli (dřív / teď).
4. `python3 -I T/namluveni.py vloz <složka oprav>` přepíše části ve `zvuk/`. Dotčené díly znovu slep.

Uživateli dej jen cesty k hotovým MP3 a místa, která má poslechnout (minuta a co tam má zaznít).

## Zkušenosti z prvního velkého běhu
- **Prázdná nahrávka vypadá jako úspěch.** Po selhání šlo „stáhnout“ soubor o 0,03 s. Skript proto hlídá délku i hlášku na stránce.
- **Stará nahrávka vypadá jako nová.** Po chybě zůstane v přehrávači předchozí. Skript porovnává délku před spuštěním a po něm.
- **Denní limit počítá spuštění, ne délku.** Došel asi po 25 spuštěních, obnovuje se až další den. Stránka píše
  „Quota exceeded“ a za jak dlouho se obnoví. Nech si pár spuštění na opravy a nic nepouštěj zbytečně.
- **Před Run ověř, že `<skript.js>` je opravdu nový.** Když příprava selže, zůstane v něm předchozí text a spuštění přijde vniveč.
- **Selhání neznamená kvótu.** Stejný text prošel napotřetí, mezitím prošel jiný. Text o 29 000 znacích prošel, o 33 000 selhal,
  příčinou ale délka být nemusela.
- **Vynechaná věta v přepisu nemusí chybět v nahrávce.** Přepis celé nahrávky občas větu přeskočí. Před přemluvením vždy `presne`.
- **Tatáž chyba se umí vrátit.** Jeden letopočet řekl hlas třikrát po sobě o rok jinak, stejně sebejistě. Jiný tvar číslovky zabral hned.
- **Spor o jedno slovo rozhodne krátký výřez** s nápovědou pro přepis (`initial_prompt` s čísly psanými slovy), končící hned za číslem.
- **Zlozvyky přepisu, které nejsou chybou hlasu:** „osma čtyřicet“, 840 místo osmačtyřiceti, „5 5 tisíce“ místo pěti a půl tisíce, „přesto“ místo „přes sto“.
- **„Bez pauzy“ v `rozdel`** znamená jen kratší ticho. Poslechni šev, v tomto běhu byl vždy v pořádku.
- **Slepení najednou s přepisem** se vlekly minuty místo vteřin, protože si braly stejná jádra. Nejdřív zkontroluj vytížení, pak teprve hledej chybu.
- **Staré MP3 ve složce dílu** si uživatel splete s novým. Nové slep pod stejným jménem, nebo staré hned odstraň, a řekni, které platí.
- Po každém dílu zapiš do poznámek projektu, co je namluvené, zkontrolované, slepené a co čeká na opravu. Běh trvá hodiny a konverzace se může přerušit.
