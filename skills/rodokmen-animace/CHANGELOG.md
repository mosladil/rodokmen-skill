# Co je nového (rodokmen-animace)

## 0.4.4 – 28. 12. 2026
- Čeština scénáře podle společného návodu `cestina.md` skillu rodokmen-podcast.

## 0.4.3 – 21. 12. 2026
- Citát z pamětí a dopisů doslova, i s chybou nebo zvláštností pisatele.

## 0.4.2 – 21. 12. 2026
- Doporučený hlas animací: jiný než u podcastu, osvědčil se Fenrir se stylem Promote.

## 0.4.1 – 20. 12. 2026
- Žádné bleskové záběry: každý obraz je vidět aspoň 2,5 vteřiny. Krátkou větu řekne vypravěč k předchozímu záběru, výčet se ukáže
  v jednom obraze. Délka záběrů se kontroluje před renderem.

## 0.4.0 – 20. 12. 2026
Podle toho, kde se děti při prvním promítání ztrácely.
- Scénář: doporučení, jak dítěti ukázat, kde jsme a kdo je kdo. Přednost má přirozené a vtipné vyprávění, hodně zařídí obraz.
- Vypravěč nepopisuje, co je vidět v obraze; dodává jméno, důvod, cenu, citát nebo pointu.
- „Řekni to jednou“ a nový `opakovani.py`: najde opakované obraty a příliš časté vzdálenosti, roky, věk a příbuzenství.
- Scéna má patřit k hlavnímu příběhu nebo tématu dílu; vysvětlující a náladové scény jsou vítané, i když v nich rodina není. Nový oddíl scénáře „Kdo a kde“.

## 0.3.1 – 18. 12. 2026
- Vypravěč dětem neříká „nevíme“: pravděpodobný výklad opřený o sumář řekne rovnou, ostatní vynechá, zjednodušení se zapíše do scénáře.
- `obrazek.sh`: obrázek před spuštěním videa s názvem dílu, aby se díly na webu nepletly.

## 0.3.0 – 18. 12. 2026
- Povinná kontrola animace před renderem: nový `kontrola.mjs` projde celý díl a ohlásí věci mimo místo, předčasně viditelné,
  přetékající nebo zakryté texty a postavy za letopočtem. K tomu prohlídka snímků.
- `sablona/pomocnici.js`: předání z ruky do ruky, pečeť a objevování věcí, které se samy zapíšou ke kontrole.
- Rámeček bubliny se měří podle textu, `nahled.mjs --scena` bere čas scény bez pauz.

## 0.2.1 – 18. 12. 2026
- Zvuk k animacím se ukládá do gitu i jako WAV, na rozdíl od nahrávek podcastu.

## 0.2.0 – 18. 12. 2026
Podle připomínek k prvnímu dílu.

Nové
- Díl je bez titulků (česky namluvený); titulky zůstávají jako volba `osa(titulek, { titulky: true })`.
- Letopočet vlevo dole na pergamenu u dílů z historie (`rokVRohu`), neznámý rok jako „cca 1800“.
- Drobnosti pro pozorné: 5–7 na díl, navrhuje je Fable ve storyboardu.
- Náhled hlásí pauzu, která by zastavila obraz uprostřed přechodu scén.

Opravy
- Pauzy bez lupnutí a bez náhlého vypnutí zvuku: `pauzy.py` je posune do ticha mezi větami a vyplní šumem z nahrávky.
- Pauza 1 s místo 1,3 s; je-li v nahrávce už dlouhá mezera, pauza se zkrátí (celé ticho nejvýš 1,8 s).
- Co letí, doletí a zůstane vidět; u koupě je vidět, kdo dává peníze a kdo věc.

## 0.1.0 – 16. 12. 2026
První verze podle prvního hotového dílu (4,5 minuty).

Nové
- Scénář s vtipem píše Fable ze sumáře podcastu; dvě verze textu pro hlas (čistá a se značkami AI Studia).
- Knihovna kresby (postava, kráva, chalupa, plot, strom, cedule, bublina) a časová osa s titulky (`lib/kresba.js`).
- Časování podle nahrávky (`casy.py`, `O.hotovo`), pauzy do zvuku i obrazu (`pauzy.py`, `sPauzami`).
- Titulky se samy zalomí do dvou řádků a zmenší; přetečení a rok slovy hlásí náhled i render.
- Úvodní živá pohlednice vesnice se znělkou a závěr na pergamenu se zdroji, spojení prolínačkou (`spoj.sh`).
