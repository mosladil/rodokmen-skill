---
name: rodokmen-animace
description: Krátký kreslený animovaný film (3–5 minut) k dílu rodinného podcastu, hlavně pro děti. Scénář s vtipem napíše Fable ze sumáře dílu, uživatel ho namluví v Google AI Studiu a Claude nakreslí scény (SVG + GSAP), načasuje je podle nahrávky, přidá úvodní pohlednici se znělkou a závěr se zdroji a vyrenderuje MP4. Spuštění „/rodokmen-animace <rod> <díl>“. Spouštěcí fráze: „animovaný díl“, „kreslené video“, „animace pro děti“, „video k podcastu“.
---

# Animovaný díl k podcastu

Krátké kreslené video k dílu podcastu (skill `rodokmen-podcast`). Fakta jen ze sumáře toho dílu, rešerše se neopakuje.
Pracuje se v kořeni projektu rodokmenu, ve složce `animace/`. `ANIMACE_DIR` = složka tohoto skillu („Base directory“).
Scénář (podoba, tabulka faktů, výslovnost, značky AI Studia): `reference/scenar.md`. Kreslení a časování: `reference/kresba.md`.

## Příprava (jednou na projekt)
1. Zkopíruj `ANIMACE_DIR/tools/*` do `animace/` (bez `sablona/`, ta se kopíruje do každého dílu). Ve `animace/` spusť `npm install`.
2. Potřeba: Node ≥ 22, systémový Google Chrome (Playwright ho bere přes `channel: 'chrome'`), `ffmpeg`, ImageMagick (`montage` na náhledy),
   na časování Python s `faster-whisper`.
3. Znělka úvodu je `spolecne/znelka.wav` (závěr Menuetu G dur na cembalo, stejná jako ve `slep.py` podcastu). Má-li projekt vlastní
   znělku podcastu (`podcast/znelka.wav`), použij tu.

## Kroky
1. **Scénář píše Fable** (agent `model: "fable"`), nikdy hlavní model. Zadání podle `reference/scenar.md`. Odevzdá
   `<rod>/<díl>/scenar.md`, `vypravec.txt` a `vypravec_ai_studio.txt`.
2. **Uživatel schválí osnovu a storyboard** dřív, než se kreslí. Předtím projdi tabulku „Kdo a kde“ (`reference/scenar.md`, oddíl 8) očima dítěte, které rodinu nezná. Spusť `tools/opakovani.py` na text a přečti ho vcelku, jestli baví a neopakuje se. U prvního dílu rodu ať nejdřív namluví asi minutu (pilot) a potvrdí hlas a tón.
3. **Namluvení:** uživatel vloží text do Google AI Studia (https://aistudio.google.com/generate-speech) a stáhne WAV
   jako `<rod>/<díl>/vypravec.wav`. Nebo namluv sám přes prohlížeč: `reference/namluveni.md` skillu rodokmen-podcast
   (`namluveni.py skript … --mluvci <hlas> --styl <styl>`). Letopočty vždy ověř (`namluveni.py cisla`), hlas je občas řekne špatně. Hlas a styl, které si vybral, zapiš do `animace/POSTUP.md` projektu; další díly stejně. Doporučení: animace jiným hlasem než podcast, aby se od něj odlišila; osvědčil se mluvčí Fenrir se stylem Promote (živý vypravěč pro děti).
   Zvuk k animaci patří do gitu i jako WAV, video se často překresluje (na rozdíl od nahrávek podcastu; výjimka `!animace/**/*.wav` v `.gitignore`).
4. **Kreslení:** zkopíruj `ANIMACE_DIR/tools/sablona/*` do `animace/<rod>/<díl>/` a scény piš podle `reference/kresba.md`.
5. **Časování:** `<python s faster-whisper> casy.py <díl>/vypravec.wav <model>` vypíše začátky vět. Dvojice
   [čas v nahrávce, čas ve scéně] dej do `O.hotovo`. Pauzy do `pauzy.js`, pak `python3 -I pauzy.py <díl>/vypravec.wav <díl>/pauzy.js <díl>/vypravec_pauzy.wav`.
   Při přepisu si všímej míst, kde hlas zkomolil slovo, a řekni je uživateli (čas a co slyšíš).
   `pauzy.py` posune pauzu do nejbližšího ticha mezi větami, vyplní ji šumem z nahrávky a zkrátí ji, když nahrávka
   sama mlčí dlouho; opravené časy zapíše zpět do `pauzy.js`. Jeho výpis projdi.
6. **Kontrola animace (povinná, před každým celým renderem i po každé opravě):**
   a) `node kontrola.mjs <díl>/scena.html` projde celý díl po půl vteřině. Musí skončit „nálezů: 0“. Hlídá, že věci skončí, kde mají
      (klíč v ruce příjemce, mince na hromádce), že nejsou vidět dřív, než mají naskočit, že texty nepřetékají, nic je nezakrývá
      a letopočet nestojí před postavou. Co hlídat, zapisuje scéna sama (`reference/kresba.md` → Kontrola).
   b) Pohled: `node nahled.mjs <díl>/scena.html <složka> --scena 5 12 30` uloží snímky v daných vteřinách; skládej je
   `montage` do jednoho obrázku a prohlédni. Každý záběr aspoň dvakrát (před
      hlavním dějem a po něm), nejdelší titulky, začátek, prostředek a konec každé pauzy. Automatika nepozná, že je obraz divný.
   c) Délka záběrů: spočítej, jak dlouho je každý obraz vidět (i výměny uvnitř scény). Pod 2,5 vteřiny ho zruš a větu nech
      k předchozímu záběru, nebo ho prodluž pauzou v tichu na jeho konci (`reference/scenar.md` → Podoba).
   Hlášky `CHYBA:` (pauza uprostřed přechodu, chyba skriptu, u titulků přetečení a rok slovy) oprav před renderem.
7. **Úvod a závěr:** `uvod.html` (`uvod({rod, dil})`, živá pohlednice vesnice s názvem, 7 s) a `zaver.html`
   (`zaver({nazev, zdroje, radky})`, pergamen se zdroji ze scénáře a datem).
8. **Video** (po renderu prohlédni i snímky z hotového MP4 a ověř délku a zvuk):
   `node render.mjs <díl>/uvod.html <díl>/uvod.mp4 --audio spolecne/znelka.wav`,
   `node render.mjs <díl>/zaver.html <díl>/zaver.mp4`,
   `node render.mjs <díl>/scena.html <díl>/dil.mp4 --audio <díl>/vypravec_pauzy.wav`,
   `bash spoj.sh <díl>/uvod.mp4 <díl>/dil.mp4 <díl>/zaver.mp4 <díl>/<rod>-<číslo>-<název>.mp4`.
   Render běží asi 30 s na minutu videa; spouštěj ho na pozadí. Celé video renderuj až po všech připomínkách uživatele,
   mezi nimi stačí náhledy.
9. **Na web:** video se dá na stránku podcastů (seznam videí v generátoru stránek projektu), s přehrávačem a odkazem ke stažení.
   Cloudflare má limit 25 MiB na soubor. Každé video dostane vlastní obrázek před spuštěním (`<video poster="…">`), úvodní pohlednice
   je u všech dílů stejná: `bash obrazek.sh <video> <vteřina> "<Rod 1>" "<Název dílu>" <výstup.jpg>`. Vyber typický záběr dílu;
   horních 180 px zakryje název, dole jsou tlačítka přehrávače.
   Ve videu musí jít přeskakovat: server k tomu musí umět části souboru (odpověď 206).
   Po nasazení to vyzkoušej; nejde-li to, řekni to uživateli.

## Zásady
- **Zábava na prvním místě:** vtipné, živé a přirozené vyprávění. Děti mají vědět, kdo je kdo a kde jsme, ale bez odříkávání:
  co jde, ukáže obraz, a žádný fakt nezazní dvakrát bez důvodu (`reference/scenar.md` → Aby se děti neztratily, Řekni to jednou).
- **Fakta jen ze sumáře** dílu podcastu. Co v něm není, ve scénáři ani v obraze nebude (ani „pro vtip“).
- **Žádné „nevíme“:** vypravěč dětem říká, jak to bylo. Věty „kdo to postavil, nevíme“ nebo „zapsané to není“ do textu nepatří,
  do obrazu ani otazníky. Postup je v `reference/scenar.md` → Nejistota.
- **Nesměje se** smrti, nemoci, chudobě ani trestům. Úmrtí se řekne věcně a bez vtipu.
- **Bez titulků:** díl je česky a namluvený, titulky se nedělají. Jen na výslovné přání `osa(titulek, { titulky: true })`;
  pak letopočty a čísla v titulku číslicemi a nejvýš dva řádky. Bez titulků mají pozadí scén celou výšku 720 px.
- **Čas na pochopení:** po informativní scéně nech větu doznít a obraz asi 1 s stát, pak přechod. Pauza je i s mezerou
  v nahrávce nejvýš 1,8 s. Po vtipu ne; pointa, která má vyznít (zvuk, gesto), dostane 3–4 s a musí začít hned za větou.
- **Ticho není ticho:** do pauzy patří šum místnosti z nahrávky, nikdy digitální nula. Náhlé vypnutí šumu nebo řez
  uprostřed zvuku je slyšet jako lupnutí (`pauzy.py` to řeší samo).
- **Drobnosti pro pozorné (easter eggs):** 5–7 na díl, víc jen když jsou opravdu dobré, nikdy v každé scéně.
  Malý vtip vedle hlavního děje, ne místo něj; nepřekryje to, o čem vypravěč mluví. Navrhuje je Fable ve storyboardu.
- **Letopočet v rohu:** u dílů z historie je vlevo dole pergamen s rokem (`rokVRohu`), v každé scéně na očích.
  Mění se s dějem; neznámý přesný rok jako „cca 1800“. U dílů z dneška nebo bez roku ne.
- **Co letí, někam doletí:** číslo, mince nebo papír, který se rozletí, skončí na místě, kde ho divák vidí a pochopí
  (nejlépe tam, kde se objeví v další scéně), a zůstane tam.
- **Kdo komu:** při koupi, prodeji nebo předání musí být z obrazu jasné, kdo dává a kdo dostává (peníze jedním směrem,
  věc druhým), i bez titulků.
- **Dobové reálie správně:** kdo neuměl psát, podepsal se třemi šikmými křížky „×××“, ne „+++“. Pečeť, ne razítko.
- Připomínky uživatele k jednomu dílu, které platí obecně, zapiš do `animace/POSTUP.md` projektu a navrhni je do tohoto skillu.
