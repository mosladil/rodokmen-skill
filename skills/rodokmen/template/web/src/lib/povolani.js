// Povolání pro stránku Statistiky: skupiny, klíčová slova a třídění. Čistý modul bez závislosti na datech webu
// (aby šel zkoušet samostatně: node tests/povolani/test_povolani.mjs).
//
// Tři vrstvy:
//  1. Široké skupiny inspirované hlavními skupinami klasifikace HISCO (zemědělství, řemesla, obchod, služby, doprava,
//     úřady a církev, armáda, těžba a hutě, zdravotnictví …) s klíčovými slovy česky, německy a latinsky – tak je
//     matriky píšou. Slova jsou jen názvy povolání, sestavená z veřejných slovníků a odborné literatury (viz ZDROJE).
//  2. Povolání, které žádná skupina nezná, se neztratí: dostane vlastní řádek podle textu („Kostelník“ …).
//  3. Projekt smí skupiny a slova doplnit nebo přepsat v data/web.json, položka „povolani“ (viz reference/web.md).
//
// ZDROJE slov (jen názvy povolání, nic se neopisuje):
//  - HISCO, Historical International Standard Classification of Occupations – hlavní skupiny: odborná a technická
//    povolání, správa a úřady, kancelářská práce, obchod, služby, zemědělci/rybáři/lovci/lesníci, výroba, doprava,
//    dělníci (iisg.amsterdam, History of Work; https://iisg.amsterdam/en/data/data-websites/history-of-work).
//  - WikiTree, Help:Glossary Czech (https://www.wikitree.com/wiki/Help:Glossary_Czech).
//  - FEEFHS, Czech word list (https://former.feefhs.org/guides/Czech-wordlist.pdf) – české, německé a anglické názvy
//    povolání z matrik.
//  - Běžná latinská a německá terminologie farních matrik 18.–19. století (příručky k čtení matrik, např. Archivní
//    správa, „Latinsko-německo-český slovníček pro čtení matrik“).
//
// Zápis slova (porovnává se bez ohledu na velikost písmen, vždy s kmenem, aby se chytily pády a rody):
//   „kovář“    slovo (kmen) začínající na začátku slova: kovář, kováře, kovářský …
//   „*schmied“ slovo se smí vyskytnout i uvnitř složeniny: Hufschmied, Kupferschmied
//   „magd$“    na konci slova musí slovo skončit (aby „magd“ nechytilo „Magdalena“)
//   „/regex/“  vlastní regulární výraz (bez ohraničení slova), když to jinak nejde
// Nejde-li o skupinu jednoznačně (např. latinské „pastor“ je pastýř i farář), slovo radši vynecháme –
// povolání se pak neztratí, objeví se jako vlastní řádek.

const w = (cs, de, la) => ({ cs, de, la });

/** Výchozí skupiny: { nazev, slova: { cs, de, la } }. */
export const SKUPINY = [
  { nazev: 'Sedláci, rolníci, statkáři', slova: w(
    ['sedlák', 'polosedlák', 'půlláník', 'polodvorník', 'sedlač', 'selk', 'sedlk', 'rolník', 'rolnick', 'hospodář', 'statkář', 'velkostatkář', 'gruntovník', 'usedlík', 'zemědělec', 'zemědělsk', 'držitel'],
    ['bauer', 'ackerbauer', 'landwirt', 'gutsbesitzer', 'gutsherr', 'grundbesitzer', 'hofbesitzer', 'wirtschaftsbesitzer', 'ökonom', 'oekonom', 'landmann', 'halbbauer', 'halblehner'],
    ['agricola', 'agricultor', 'rusticus', 'colonus', 'possessor', 'oeconomus', 'fundi possessor']) },
  { nazev: 'Chalupníci, domkáři, zahradníci (drobní držitelé)', slova: w(
    ['chalupník', 'chalupnic', 'domkář', 'čtvrtláník', 'baráčn', 'zahradník', 'zahrádkář', 'zahradnick'],
    ['häusler', 'kleinhäusler', 'chalupner', 'gärtner', 'kleinbauer', 'viertelbauer', 'viertellehner', 'gaertner'],
    ['hortulanus', 'casarius', 'gazarius', 'gazuarius']) },
  { nazev: 'Podruzi, nádeníci, čeleď a služebnictvo', slova: w(
    ['/(?<!\\p{L})podruh(?!é(?!\\p{L}))/', 'podruž', 'nádeník', 'čeledín', 'čeleď', 'služebn', 'služka', 'sluha', 'děvečka', 'pacholek', 'hospodyně', 'kuchařka', 'chůva', 'pradlena', 'posluhovačk', 'chovanec'],
    ['tagelöhner', 'taglöhner', 'inwohner', 'inmann', 'inlieger', 'dienstbote', 'dienstknecht', '*knecht', 'magd$', 'dienstmagd', 'dienstmädchen', 'hausgenoss', 'einwohner', 'köchin', 'kinderfrau', 'wäscherin', 'haushälterin'],
    ['inquilinus', 'mercenarius', 'famulus', 'famula', 'servus', 'serva', 'ancilla', 'operarius', 'jornalis', 'nutrix', 'coqua']) },
  { nazev: 'Výměnkáři a penzisté', stav: true, slova: w(
    ['výměnkář', 'výminkář', 'vejminkář', 'vejměnek', 'důchodce', 'penzista'],
    ['ausgedinger', 'auszügler', 'ausnehmer', 'austrägler', 'altsitzer', 'pensionist'],
    ['emeritus', 'pensionista']) },
  { nazev: 'Kováři a kovodělci', slova: w(
    ['kovář', 'podkovář', 'zámečník', 'klempíř', 'kotlář', 'hřebíkář', 'nožíř', 'cvokař', 'pasíř', 'puškař', 'kovářsk'],
    ['*schmied', 'schlosser', 'spengler', 'klempner', 'nagler', 'zinngießer', 'büchsenmacher'],
    ['/(?<!\\p{L})faber(?! +(?:lign|mur|lapid|textor|sutor|tign))/', 'ferrarius', 'ferrari', 'fabri ferr', 'serrarius', 'faber ferr']) },
  { nazev: 'Tkalci a soukeníci', slova: w(
    ['tkadlec', 'tkadlc', 'tkalec', 'tkalc', 'soukeník', 'soukenick', 'přadlen', 'přadlák', 'plátenník', 'barvíř', 'valchář', 'punčochář', 'kloboučník', 'pletař'],
    ['*weber', 'tuchmacher', 'tuchscherer', 'spinner', 'färber', 'strumpfwirker', 'hutmacher', 'leinweber', 'weberei'],
    ['textor', 'pannifex', 'lanifex', 'tinctor', 'fullo', 'linifex']) },
  { nazev: 'Krejčí a švadleny', slova: w(
    ['krejčí', 'krejčov', 'švadlen', 'šička', 'módní'],
    ['*schneider', 'näherin', 'schneiderin'],
    ['sartor', 'sartrix']) },
  { nazev: 'Ševci, koželuzi a kožedělníci', slova: w(
    ['švec', 'ševc', 'ševcovsk', 'obuvník', 'obuvnick', 'koželuh', 'kožišník', 'sedlář', 'řemenář', 'rukavičkář', 'tobolář'],
    ['schuster', 'schuhmacher', 'schuhmach', 'gerber', 'lederer', 'sattler', 'kürschner', 'riemer', 'schuhflicker'],
    ['sutor', 'coriarius', 'cerdo', 'pellio', 'sellarius', 'corrigiarius']) },
  { nazev: 'Mlynáři', slova: w(
    ['mlynář', 'mlynářsk', 'mlýnsk', 'mlynářsk'],
    ['müller', '*müller', 'mühlknappe', 'mahlmüller', 'müllerknecht'],
    ['molitor', 'molendinarius', 'molinarius', 'molendin']) },
  { nazev: 'Kameníci, zedníci a cihláři', slova: w(
    ['kameník', 'zedník', 'zednick', 'cihlář', 'štukatér', 'pokrývač', 'lomař', 'vápeník'],
    ['maurer', 'steinmetz', 'steinbrecher', 'ziegelbrenner', 'ziegler', 'dachdecker', 'kalkbrenner'],
    ['murarius', 'lapicida', 'caementarius', 'latomus', 'laterarius', 'faber murarius', 'faber lapidarius']) },
  { nazev: 'Tesaři, truhláři, bednáři a kováři kol', slova: w(
    ['tesař', 'truhlář', 'stolař', 'kolář', 'bednář', 'sudař', 'dřevař', 'soustružník', 'řezbář'],
    ['zimmermann', 'zimmerer', 'tischler', 'schreiner', 'wagner', 'binder', 'fassbinder', 'faßbinder', 'böttcher', 'drechsler', 'rädermacher', 'schnitzer'],
    ['carpentarius', 'lignarius', 'faber lignarius', 'tignarius', 'doliarius', 'cuparius', 'rotarius', 'tornator']) },
  { nazev: 'Řezníci, pekaři a cukráři', slova: w(
    ['řezník', 'pekař', 'uzenář', 'cukrář', 'perníkář', 'řeznick', 'pekařsk'],
    ['fleischhauer', 'fleischer', 'fleischhacker', 'metzger', 'selcher', 'bäcker', '*bäcker', 'konditor', 'lebzelter'],
    ['lanio', 'carnifex', 'macellarius', 'pistor', 'pistrinarius', 'panifex']) },
  { nazev: 'Hostinští, šenkýři a obchod', slova: w(
    ['šenkýř', 'hostinsk', 'hostinec', 'hospodsk', 'krčmář', 'výčepní', 'pivovarník', 'sladovník', 'palírník', 'kupec', 'obchodník', 'obchodní', 'trhovec', 'hokynář', 'kramář', 'handlíř', 'překupník', 'podomní'],
    ['*wirt$', 'wirtin$', 'gastwirt', 'schankwirt', 'schenker', 'kretschmer', 'brauer', 'bierbrauer', 'bräuer', 'branntweinbrenner', 'kaufmann', 'kaufleute', '*händler', 'krämer', 'hausierer', 'handelsmann'],
    ['caupo', 'cauponarius', 'tabernarius', 'propinator', 'braxator', 'cerevisiarius', 'mercator', 'institor', 'negotiator', 'caupona']) },
  { nazev: 'Ostatní řemesla (hrnčíři, sklenáři, hodináři, holiči, kominíci …)', slova: w(
    ['hrnčíř', 'sklář', 'sklenář', 'hodinář', 'knihař', 'tiskař', 'malíř', 'holič', 'provazník', 'svíčkař', 'mydlář', 'kominík', 'kuchař', 'řemeslník', 'varhanář', 'zlatník', 'hudebník', 'muzikant', 'fotograf', 'elektrikář', 'elektromontér', 'elektromechanik', 'strojník', 'elektrotechnik', 'technik'],
    ['töpfer', 'hafner', 'glaser', 'glasmacher', 'uhrmacher', 'buchbinder', 'buchdrucker', 'seifensieder', 'seiler', 'rauchfangkehrer', 'kaminfeger', 'barbier', 'friseur', 'maler', 'goldschmied', 'musikant', 'musiker', 'handwerker', 'photograph', 'elektriker', 'elektromonteur'],
    ['figulus', 'vitrarius', 'horologiarius', 'bibliopegus', 'typographus', 'pictor', 'funarius', 'tonsor', 'cocus', 'artifex', 'musicus']) },
  { nazev: 'Vojáci a četníci', slova: w(
    ['voják', 'vojín', 'vojensk', 'pluk', 'důstojník', 'setník', 'četník', 'granátník', 'dragoun', 'husar', 'kanonýr', 'invalida', 'poručík'],
    ['soldat', 'militär', 'infanterist', 'husar', 'dragoner', 'kanonier', 'gendarm', 'feldwebel', 'korporal', 'grenadier', 'invalide', 'offizier', 'regiment', 'wachtmeister', 'unteroffizier'],
    ['miles$', 'milit', 'gregarius', 'caporalis', 'veteranus', 'centurio', 'tribunus', 'tormentarius']) },
  { nazev: 'Dělníci, horníci, hutníci a uhlíři', slova: w(
    ['horník', 'havíř', 'mistr hutnick', 'hutnick', 'dílovedouc', 'dělník', 'dělnice', 'továrn', 'tovární', 'hutník', 'uhlíř', 'kamenolom'],
    ['bergmann', 'bergknappe', 'bergarbeiter', 'knappe', 'hüttenarbeiter', 'hüttenmann', 'arbeiter', 'fabriksarbeiter', 'fabrikarbeiter', 'kohlenbrenner', 'köhler'],
    ['minerarius', 'metallifodinarius', 'carbonarius', 'fodinarius', 'fabricator']) },
  { nazev: 'Lesníci, myslivci, rybáři', slova: w(
    ['lesník', 'lesní', 'hajný', 'hajn', 'myslivec', 'polesn', 'revírník', 'lovec', 'dřevorubec', 'drvoštěp', 'rybář', 'rybníkář', 'voraři'],
    ['förster', 'jäger', 'heger', 'waldheger', 'holzhauer', 'holzknecht', 'holzfäller', 'forstwart', 'fischer', '*fischer', 'teichwärter', 'flößer'],
    ['forestarius', 'venator', 'piscator', 'lignator', 'custos silvae', 'silvicola']) },
  { nazev: 'Šafáři, ovčáci a pastýři', slova: w(
    ['šafář', 'ovčák', 'slouha', 'slouhy', 'pastýř', 'pastevec', 'pasák', 'pasáček', 'koňař', 'kolmistr', 'volař', 'kravař', 'honák', 'včelař', 'štěpař'],
    ['hirt', '*hirt', 'schäfer', 'schafhirt', 'kuhhirt', 'gänsehirt', 'schweinehirt', 'meier', 'schafmeister', 'pferdeknecht'],
    ['villicus', 'opilio', 'bubulcus', 'subulcus', 'porcarius', 'caprarius', 'pastor ovium', 'pastor gregis']) },
  { nazev: 'Doprava a pošta (formani, železničáři)', slova: w(
    ['železničář', 'výpravčí', 'strojvedoucí', 'topič', 'cestář', 'formán', 'forman', 'povozník', 'vozka', 'kočí', 'lodník', 'plavec', 'poštmistr', 'listonoš', 'poštovní', 'průvodčí', 'traťový', 'brzdař', 'drážní'],
    ['fuhrmann', '*fuhrmann', 'fuhrwerker', 'kutscher', 'postillon', 'postmeister', 'briefträger', 'bahn', 'eisenbahner', 'heizer', 'lokomotivführer', 'schiffer', 'zugführer'],
    ['auriga', 'vector', 'nauta', 'portitor', 'cursor', 'tabellarius', 'vehiculator']) },
  { nazev: 'Úředníci, rychtáři, písaři', slova: w(
    ['rychtář', 'písař', 'úředník', 'úřednic', 'úřední', 'korespondent', 'advokátní solicitátor', 'solicitátor', 'purkmistr', 'perkmistr', 'starosta', 'radní', 'konšel', 'soudce', 'právník', 'notář', 'advokát', 'účetní', 'ředitel', 'správce', '/(?<!\\p{L})berní(?! +rul)/', 'celník', '/(?<!\\p{L})obecní(?! +(?:past|slouh|sluh|chud|škol|kronik))/'],
    ['richter', 'schultheiß', 'schultheiss', 'bürgermeister', 'gemeindevorsteher', 'gemeindediener', 'schreiber', 'beamter', 'beamte', 'rentmeister', 'verwalter', 'amtmann', 'notar', 'advokat', 'rechtsanwalt', 'rechnungs', 'zöllner', 'amtsdiener'],
    ['judex', 'scriba', 'notarius', 'consul', 'praefectus', 'iudex', 'praetor', 'syndicus', 'provisor']) },
  { nazev: 'Učitelé, duchovní, kostelníci a hrobníci', slova: w(
    ['učitel', 'podučitel', 'řídící', 'kněz', 'farář', 'kaplan', 'děkan', 'biskup', 'duchovní', 'kostelník', 'hrobník', 'zvoník', 'varhaník', 'kantor', 'ministrant', 'student'],
    ['lehrer', 'schullehrer', 'oberlehrer', 'schulmeister', 'unterlehrer', 'pfarrer', 'kaplan', 'dechant', 'priester', 'kooperator', 'kirchendiener', 'kirchenvater', 'mesner', 'messner', 'küster', 'glöckner', 'totengräber', 'organist', 'kantor', 'student'],
    ['ludimagister', 'rector scholae', 'magister scholae', 'parochus', 'capellanus', 'sacerdos', 'presbyter', 'decanus', 'episcopus', 'cantor', 'organista', 'aedituus', 'custos', 'campanarius', 'sepulturarius', 'studiosus']) },
  { nazev: 'Lékaři, lékárníci a porodní báby', slova: w(
    ['porodní bába', 'porodní', 'porodnic', 'bába porodní', 'babice', 'lékař', 'felčar', 'ranhojič', 'ranhoj', 'chirurg', 'lékárník', 'ošetřovatel', 'zdravotní', 'zvěrolékař'],
    ['hebamme', 'wehmutter', 'arzt', 'wundarzt', 'chirurg', 'apotheker', 'bader', 'krankenpfleger', 'krankenschwester', 'tierarzt', 'heilgehilfe'],
    ['obstetrix', 'medicus', 'chirurgus', 'pharmacopola', 'apothecarius', 'balneator', 'medicinae']) },
  { nazev: 'Měšťané, šlechta a soukromníci', stav: true, slova: w(
    ['měšťan', 'měšťansk', 'šlechtic', 'rytíř', 'hrabě', 'svobodný pán', 'soukromník', 'rentiér', 'majitel domu', 'majitelka domu', 'majitel realit'],
    ['bürger$', 'edler', 'ritter', 'graf$', 'freiherr', 'baron', 'privatier', 'rentier', 'realitätenbesitzer', 'hausbesitzer'],
    ['civis', 'nobilis', 'generosus', 'baro$', 'privatus', 'eques']) },
  { nazev: 'Žebráci a chudí', slova: w(
    ['žebrák', 'žebrav', 'almužn', 'chuďas', 'vandrák', 'tulák', 'starobinec', 'chudobinec'],
    ['bettler', 'almosen', 'pfründner', 'pfründler', 'armenhaus', 'vagabund', 'landstreicher'],
    ['mendicus', 'mendic', 'pauper', 'eleemosyn']) },
];

/** Text slova z klíčových slov → regulární výraz (viz zápis nahoře). */
function slovoRx(s) {
  const t = String(s).trim();
  if (t.length > 2 && t.startsWith('/') && t.endsWith('/')) return t.slice(1, -1);
  let begin = true, end = false, x = t;
  if (x.startsWith('*')) { begin = false; x = x.slice(1); }
  if (x.endsWith('$')) { end = true; x = x.slice(0, -1); }
  const esc = x.toLowerCase().replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/ +/g, '\\s+');
  return (begin ? '(?<![\\p{L}])' : '') + esc + (end ? '(?![\\p{L}])' : '');
}
export function slovaRx(slova) {
  const parts = slova.filter((s) => String(s).trim()).map(slovoRx);
  return parts.length ? new RegExp('(?:' + parts.join('|') + ')', 'iu') : /(?!)/;
}

const klic = (s) => String(s).trim().toLocaleLowerCase('cs');
const ploche = (s) => (Array.isArray(s) ? s : Object.values(s || {}).flat());

/**
 * Výchozí skupiny + úpravy projektu (data/web.json → „povolani“):
 *   { "skupiny": [ { "nazev": "Uhlíři", "slova": ["uhlíř", "Köhler"] },                 // nová skupina
 *                  { "nazev": "Mlynáři", "slova": ["moučník"] },                          // doplní slova do výchozí skupiny
 *                  { "nazev": "Vojáci a četníci", "slova": ["voják"], "nahradit": true } ],// slova výchozí skupiny nahradí
 *     "odstranit": ["Žebráci a chudí"] }                                                  // výchozí skupinu vypustí
 * Vrací [{ name, rx }].
 */
export function sestavSkupiny(cfg) {
  let g = SKUPINY.map((s) => ({ ...s, slova: ploche(s.slova) }));
  const out = (cfg && cfg.odstranit) || [];
  if (out.length) { const ox = new Set(out.map(klic)); g = g.filter((s) => !ox.has(klic(s.nazev))); }
  for (const u of (cfg && cfg.skupiny) || []) {
    if (!u || !u.nazev) continue;
    const slova = ploche(u.slova);
    const ex = g.find((s) => klic(s.nazev) === klic(u.nazev));
    if (ex) ex.slova = u.nahradit ? slova : [...ex.slova, ...slova];
    else g.push({ nazev: String(u.nazev).trim(), slova });
  }
  return g.map((s) => ({ name: s.nazev, stav: s.stav, rx: slovaRx(s.slova) }));
}

/** Počty slov výchozích skupin podle jazyků: { cs, de, la } (do statistiky a testů). */
export const pocetSlov = () => ({
  cs: SKUPINY.reduce((n, s) => n + s.slova.cs.length, 0),
  de: SKUPINY.reduce((n, s) => n + s.slova.de.length, 0),
  la: SKUPINY.reduce((n, s) => n + s.slova.la.length, 0),
});

/** Fakty, které nejsou povolání vlastní osoby (pomáhal, děti, rodina, svědek …). */
// „okolnosti zápisu:“ = jednotný tvar údajů o jiných lidech u zápisu (křtitel, oddávající, bába, svědci, kmotři, úřad);
// „v zápisu/zápisech (rok) psán…“ = tvar jména v pramenu – povolání se z nich nebere (patří do faktu „povolání: …“).
export const notOwn = /^(okolnosti zápisu|v zápis\p{L}*(?:\s+\d{4})?\s+psán|u křtů dětí|pomáhal|v domácnosti|sloužil|manželka|syn|dcera|děti|vdova|vdovec|z |ze |otec|matka|rodiče|dcery|bra[tř]|sest[rř]|sourozen|nemanželsk|kmot[rř]|svěd(?:ek|c|k)|bydliště|narozen\p{L}* v rodině|dům(?!\p{L})|kostel(?!\p{L}))/iu;

// Části věty, které mluví o jiných lidech nebo o něčem, co povolání není – povolání v nich nepatří osobě:
// citace z matriky („… Tochter des Bauers …“), sňatek (× Jan Beran, rychtář …), zmínka o příbuzném nebo hostiteli
// (… manželka sedláka Jana, vdova po sedlákovi, podruhem u Jana, sedláka …) až do středníku, pomlčky nebo závorky.
const CITACE = /„[^“”]*[“”]|"[^"]*"/gu;
const SNATEK = /[×⚭][^;]*/gu;
const PRIBUZNY = /(?<![\p{L}])(?:manžel\p{L}*|cho(?:ť|ti|tě|tí)|vdov\p{L}*|syn(?:a|em|ovi|ové|ů)?|dcer\p{L}*|otc\p{L}*|otec|matk\p{L}*|matce|brat[rř]\p{L}*|sest[rř]\p{L}*|kmot[rř]\p{L}*|svěd\p{L}*|zeť|zet[ěi]\p{L}*|snach\p{L}*|tchán\p{L}*|tchyn\p{L}*|vnuk\p{L}*|vnučk\p{L}*|švagr\p{L}*|u|po|v domě)(?![\p{L}])[^;()–]*/giu;
// Kdo křtil, oddával nebo zaopatřoval, je kněz, ne naše osoba („křtil farář …“, „oddal zástupce faráře …“).
const OBRAD = /(?<![\p{L}])(?:(?:po)?křt(?:il|ěn)\p{L}*|odd(?:al|áv|án)\p{L}*|zaopat[rř]\p{L}*)(?![\p{L}])[^;()–]*/giu;
const NE_POVOLANI = /(?<![\p{L}])(?:(?:měšťansk|obecn)\p{L}*\s+škol|vojensk\p{L}*\s+(?:cvičen|výcvik|služb|knížk))\p{L}*/giu;   // „měšťanská škola“ není měšťan, „vojenské cvičení“ není voják
// Kdo osobu křtil, oddával, pohřbil, porodní bába, úřad, který vydal list … – povolání patří jinému člověku.
const BABA = /(?:[Pp]orodní\s+)?[Bb]ába:?\s+\p{Lu}[^;]*/gu;   // bába jménem; „porodní bába v Lhotě“ může být sama osoba
const JINY_CLOVEK = /(?<![\p{L}])(?:po)?(?:křtil\p{L}*|oddáva\p{L}*|odda\p{L}*|pohřb\p{L}*|pochova\p{L}*|zaopatři\p{L}*|\p{L}*sk\p{L}*\s+úřad\p{L}*|úřad\p{L}*|listem\s+\p{L}+|podepsa\p{L}*|podle|vysvědčen\p{L}*|družb\p{L}*|družičk\p{L}*|děkansk\p{L}*|svolen\p{L}*)(?![\p{L}])[^;]*/giu;
/** Fakt o jiné osobě: obsahuje údaj o narození někoho dalšího, např. „Žofie (* 1712) …; Augustin (* 1714) se stal farářem“. */
const CIZI_NAROZENI = /\(\s*\*\s*\d/u;

/** Text faktu, ve kterém se hledá povolání osoby; prázdný řetězec, když fakt povolání osoby nenese. */
export function vlastniText(f) {
  const t = String(f || '').trim();
  if (!t || /^[*×⚭]/u.test(t) || notOwn.test(t) || CIZI_NAROZENI.test(t)) return '';
  return t.replace(CITACE, ' ').replace(SNATEK, ' ').replace(NE_POVOLANI, ' ').replace(BABA, ' ').replace(JINY_CLOVEK, ' ').replace(PRIBUZNY, ' ').replace(OBRAD, ' ');
}

// Fakt, který začíná rokem, vypráví o události („1930 při sňatku …; oddal zástupce faráře …“, „1860 křtil farář …“). Povolání
// osoby nese jen tehdy, když stojí hned za rokem („1880 zahradník …“, „1875 uveden jako domkář …“, „1880 a 1910 podruh …“).
// Totéž platí pro fakt, který začíná celým datem, a pro každou další část takového faktu za středníkem.
const ROK = /^(?:(?:\d{1,2}\.\s*(?:\d{1,2}\.\s*)?(?:\d{4}\s*)?[–-]\s*)?\d{1,2}\.\s*\d{1,2}\.\s*)?\d{4}(?!\d)(?:\s*(?:[–-]|,|a)\s*\d{4}(?!\d))*[\s:,]*(?:(?:uváděn|uveden|zapsán|označen|psán|byl)\p{L}*\s+)?(?:jako\s+)?/iu;
const VOJNA = /^(v legi|odveden|narukoval|na vojně)/iu;

/**
 * Fakty, ze kterých se bere povolání osoby: [{ fakt, text }] – text je jen ta část, která mluví o ní (vlastniText).
 * Společný základ pro stránku osoby (slovaPovolani) i Statistiky (trid), aby se nikdy nerozešly.
 */
export function faktyPovolani(facts, skupiny) {
  const hned = (t) => { const z = t.match(ROK); return !!z && skupiny.some((s) => t.slice(z[0].length).search(s.rx) === 0); };
  const out = [];
  for (const fakt of facts || []) {
    if (VOJNA.test(fakt)) continue;
    let text = vlastniText(fakt);
    if (ROK.test(String(fakt).trim())) text = text.split(';').map((x) => x.trim()).filter(hned).join('; ');
    if (text.trim()) out.push({ fakt, text });
  }
  return out;
}

/**
 * Rozdělení osob do skupin.
 * osoby: [{ slug, facts }] (jen zemřelé – žijící filtruje volající); skupiny: výstup sestavSkupiny().
 * Osoba se počítá ve všech skupinách, které sedí na některý její fakt (jen na tu část faktu, která mluví o ní – viz faktyPovolani). Když nesedí žádná, a osoba má fakt
 * „povolání: …“, dostane povolání vlastní řádek podle textu (nikdy se neztratí).
 * Vrací { known, rows: [{ name, rx, people: [slug], own }] } seřazené podle počtu osob.
 */
export function trid(osoby, skupiny) {
  const rows = skupiny.map((s) => ({ name: s.name, rx: s.rx, people: [], own: false }));
  const base = rows.length;
  let known = 0;
  for (const p of osoby) {
    // povolání se hledá i ve faktu o úmrtí („† 1778 …, sedlák“), ne ve faktu o narození a sňatku
    const texts = faktyPovolani(p.facts, skupiny).map((x) => x.text);
    if (!texts.length) continue;
    let hit = false;
    for (let i = 0; i < base; i++) {
      if (texts.some((f) => rows[i].rx.test(f))) { rows[i].people.push(p.slug); hit = true; }
    }
    if (!hit) {
      // povolání, které žádná skupina nezná: neztratí se, dostane vlastní řádek podle textu („Kostelník“ …)
      for (const f of (p.facts || []).filter((x) => /^povolání:/iu.test(x))) {
        for (const part of f.replace(/^povolání:\s*/iu, '').replace(/\s*\([^)]*\)/g, '').split(/[,;]/)) {
          const t = part.trim().replace(/\s+/g, ' ');
          if (!t) continue;
          const name = t.charAt(0).toLocaleUpperCase('cs') + t.slice(1);
          let r = rows.find((x, i) => i >= base && klic(x.name) === klic(name));
          if (!r) { r = { name, rx: /(?!)/, people: [], own: true }; rows.push(r); }
          if (!r.people.includes(p.slug)) r.people.push(p.slug);
          hit = true;
        }
      }
    }
    if (hit) known++;
  }
  return { known, rows: rows.filter((r) => r.people.length).sort((a, b) => b.people.length - a.people.length) };
}

/**
 * Povolání jedné osoby slovy z jejích faktů: [{ slovo, rok }] („mlynář“, 1763) – ne názvy skupin.
 * Hledá se jen v té části faktu, která mluví o osobě (vlastniText); překlad nebo latina v závorce se bere, jen když mimo
 * závorku nic není. Ve faktu, který začíná rokem, musí povolání stát hned za ním („1880 zahradník …“ ano, „1931 zvolen do
 * zastupitelstva, rolník“ ne); vojenská služba se vynechává.
 */
export function slovaPovolani(facts, skupiny) {
  const par = faktyPovolani(facts, skupiny).map((x) => [x.fakt, x.text]);   // [původní fakt, text o osobě]
  const vlastni = par.map((x) => x[0]);
  const texty = par.map((x) => x[1]);
  const bezZavorek = (t) => t.replace(/\((?![^)]*\d{4})[^)]*\)/g, (z) => ' '.repeat(z.length));
  const out = [];
  const pridej = (slovo, rok, zdroj) => {
    const ma = out.find((x) => x.slovo.startsWith(slovo) || slovo.startsWith(x.slovo));
    if (!ma) out.push({ slovo, rok, zdroje: zdroj ? [zdroj] : [] });
    else {
      if (slovo.length < ma.slovo.length) ma.slovo = slovo;
      if (rok && (!ma.rok || rok < ma.rok)) ma.rok = rok;
      if (zdroj && !ma.zdroje.includes(zdroj)) ma.zdroje.push(zdroj);
    }
  };
  for (const r of trid([{ slug: 'x', facts: vlastni }], skupiny).rows) {
    if (r.own) { pridej(r.name.toLocaleLowerCase('cs'), null, vlastni.find((f) => /^povolání:/iu.test(f) && klic(f).includes(klic(r.name)))); continue; }
    const rx = new RegExp(`\\p{L}*${r.rx.source}\\p{L}*(?:\\s+(?:pomocník|dělník|tovaryš|mistr|učeň))?(?!\\p{L})`, 'giu');   // celé slovo, ne jen hledaný začátek („hostinsk“)
    for (const uprava of [bezZavorek, (t) => t]) {
      let nasel = false;
      for (const [i, t] of texty.map(uprava).entries()) {
        for (const m of t.matchAll(rx)) {
          // rok patří k povolání, které stojí hned za ním: „sedlák ve Vsi, 1820 rychtář“, „1850 šenkýř …; 1860 měšťan, 1865 hospodský“
          const pred = [...t.slice(0, m.index).split(';').pop().matchAll(/(?:^|,)\s*(\d{4})(?!\d)/g)].pop()?.[1];
          const za = t.slice(m.index + m[0].length).split(/;|,\s*(?=\d{4}(?:\s*[–-]\s*\d{4})?\s+\p{L})/u)[0].match(/(?<!\d)(1[4-9]\d\d)(?!\d)/);
          const umrti = t.match(/^†\s*(?:\d{1,2}\.\s*\d{1,2}\.\s*)?(\d{4})(?!\d)/);
          pridej(m[0].trim().toLocaleLowerCase('cs'), +(pred ?? za?.[1] ?? umrti?.[1] ?? 0) || null, par[i][0]);
          nasel = true;
        }
      }
      if (nasel) break;
    }
  }
  return out;
}
