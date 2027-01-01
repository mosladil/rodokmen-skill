// Test třídění povolání pro stránku Statistiky (vymyšlené osoby a povolání, žádná skutečná data).
// Z kořene repozitáře:  node tests/povolani/test_povolani.mjs
import { sestavSkupiny, trid, pocetSlov, SKUPINY, vlastniText, slovaPovolani } from '../../skills/rodokmen/template/web/src/lib/povolani.js';

let chyby = 0;
const ma = (nazev, ok, detail = '') => { if (!ok) chyby++; console.log((ok ? 'OK   ' : 'CHYBA ') + nazev + (ok ? '' : '\n    ' + detail)); };

// každé povolání = jedna osoba; vrací { skupina → [povolání] } a řádky navíc
function zkus(povolani, cfg) {
  const osoby = povolani.map((t, i) => ({ slug: 'o' + i, facts: ['* 1800', 'povolání: ' + t] }));
  const r = trid(osoby, sestavSkupiny(cfg));
  const kam = {};
  for (const row of r.rows) for (const s of row.people) (kam[osoby.find((o) => o.slug === s).facts[1].slice(10)] ??= []).push(row.name);
  return { r, kam };
}
const skup = (kam, t) => (kam[t] || []).join(' | ');

// povolání jiného člověka ze stejného zápisu
for (const [f, je] of [['křtil farář Jan Malý', 0], ['oddával kaplan Josef Bílý; svědek mlynář', 0], ['porodní bába Anna, vdova po kováři', 0], ['1801 porodní bába v Lhotě', 1], ['1801 kovář v Lhotě; pohřbil farář Malý', 1]])
  ma('jiný člověk: ' + f, slovaPovolani(['* 1780', f], sestavSkupiny()).length === je, JSON.stringify(slovaPovolani(['* 1780', f], sestavSkupiny())));

ma('porodní bába celým názvem', slovaPovolani(['povolání: porodní bába (1759)'], sestavSkupiny())[0]?.slovo === 'porodní bába');

// 1. tři jazyky
const PRIKLADY = [
  // [povolání, začátek názvu skupiny]
  ['sedlák', 'Sedláci'], ['Bauer', 'Sedláci'], ['agricola', 'Sedláci'],
  ['chalupník', 'Chalupníci'], ['baráčník', 'Chalupníci'], ['Häusler', 'Chalupníci'], ['Gärtner', 'Chalupníci'], ['hortulanus', 'Chalupníci'],
  ['nádeník', 'Podruzi'], ['Tagelöhner', 'Podruzi'], ['Inwohner', 'Podruzi'], ['inquilinus', 'Podruzi'], ['Dienstmagd', 'Podruzi'],
  ['kovář', 'Kováři'], ['Hufschmied', 'Kováři'], ['faber ferrarius', 'Kováři'], ['faber', 'Kováři'],
  ['tkadlec', 'Tkalci'], ['Leinweber', 'Tkalci'], ['textor', 'Tkalci'],
  ['krejčí', 'Krejčí'], ['Schneider', 'Krejčí'], ['sartor', 'Krejčí'],
  ['švec', 'Ševci'], ['obuvník', 'Ševci'], ['Schuhmacher', 'Ševci'], ['sutor', 'Ševci'],
  ['gazarius', 'Chalupníci'], ['fotograf', 'Ostatní'], ['elektrikář', 'Ostatní'],
  ['mlynář', 'Mlynáři'], ['Müller', 'Mlynáři'], ['molitor', 'Mlynáři'],
  ['zedník', 'Kameníci'], ['Maurer', 'Kameníci'], ['murarius', 'Kameníci'],
  ['truhlář', 'Tesaři'], ['Zimmermann', 'Tesaři'], ['faber lignarius', 'Tesaři'],
  ['řezník', 'Řezníci'], ['Fleischhauer', 'Řezníci'], ['pistor', 'Řezníci'],
  ['hostinský', 'Hostinští'], ['Gastwirt', 'Hostinští'], ['caupo', 'Hostinští'], ['Kaufmann', 'Hostinští'],
  ['voják', 'Vojáci'], ['Soldat', 'Vojáci'], ['miles', 'Vojáci'],
  ['horník', 'Dělníci'], ['Bergmann', 'Dělníci'], ['Kohlenbrenner', 'Dělníci'], ['carbonarius', 'Dělníci'],
  ['hajný', 'Lesníci'], ['Förster', 'Lesníci'], ['Fischer', 'Lesníci'], ['venator', 'Lesníci'],
  ['pastýř', 'Šafáři'], ['Hirt', 'Šafáři'], ['Schafhirt', 'Šafáři'], ['opilio', 'Šafáři'],
  ['formán', 'Doprava'], ['Fuhrmann', 'Doprava'], ['auriga', 'Doprava'],
  ['rychtář', 'Úředníci'], ['Richter', 'Úředníci'], ['scriba', 'Úředníci'],
  ['učitel', 'Učitelé'], ['Kirchendiener', 'Učitelé'], ['Totengräber', 'Učitelé'], ['kostelník', 'Učitelé'], ['parochus', 'Učitelé'],
  ['porodní bába', 'Lékaři'], ['Hebamme', 'Lékaři'], ['obstetrix', 'Lékaři'],
  ['Ausgedinger', 'Výměnkáři'], ['výměnkář', 'Výměnkáři'],
];
const { r: r1, kam } = zkus(PRIKLADY.map((x) => x[0]));
for (const [t, g] of PRIKLADY) {
  const got = kam[t] || [];
  ma(`„${t}“ → ${g}`, got.some((n) => n.startsWith(g)), `skupiny: ${got.join(' | ') || '(žádná)'}`);
}
ma('všechna povolání z příkladu jsou v nějaké skupině (žádný řádek navíc)', r1.rows.every((x) => !x.own), r1.rows.filter((x) => x.own).map((x) => x.name).join(', '));

// 2. nejednoznačnosti: faber lignarius není kovář, „Magdalena“ není služka, „Bürgermeister“ není měšťan
ma('„faber lignarius“ není mezi kováři', !skup(kam, 'faber lignarius').includes('Kováři'), skup(kam, 'faber lignarius'));
{
  const { kam: k } = zkus(['Magdalena', 'Bürgermeister', 'Wirtschafter', 'Hausknecht']);
  ma('„Magdalena“ není služebnictvo', !skup(k, 'Magdalena').includes('Podruzi'), skup(k, 'Magdalena'));
  ma('„Bürgermeister“ není měšťan', !skup(k, 'Bürgermeister').includes('Měšťané') && skup(k, 'Bürgermeister').includes('Úředníci'), skup(k, 'Bürgermeister'));
  ma('„Wirtschafter“ není hostinský', !skup(k, 'Wirtschafter').includes('Hostinští'), skup(k, 'Wirtschafter'));
  ma('„Hausknecht“ (složenina) je služebnictvo', skup(k, 'Hausknecht').includes('Podruzi'), skup(k, 'Hausknecht'));
}

// 3. neznámé povolání dostane vlastní řádek, nikdy se neztratí
{
  const osoby = [
    { slug: 'a', facts: ['* 1800', 'povolání: Kolovrátkář'] },
    { slug: 'b', facts: ['povolání: kolovrátkář (1850)'] },
    { slug: 'c', facts: ['povolání: Lampář, sedlák'] },     // jedna skupina sedí → neznámé „Lampář“ se nevytváří
    { slug: 'd', facts: ['povolání: Lampář'] },
    { slug: 'e', facts: ['povolání: Brusič skla; Kolovrátkář'] },
    { slug: 'f', facts: ['pomáhal rodičům', 'děti: Jan 1820', '† 1850', '× 1820', 'Matka: Marie'] },  // není povolání
  ];
  const r = trid(osoby, sestavSkupiny());
  const row = (n) => r.rows.find((x) => x.name === n);
  ma('neznámé „Kolovrátkář“ má vlastní řádek se 3 osobami (velikost písmen a závorka nevadí)', row('Kolovrátkář')?.people.length === 3, JSON.stringify(r.rows.map((x) => [x.name, x.people])));
  ma('neznámé „Lampář“ má vlastní řádek jen u osoby bez známé skupiny', row('Lampář')?.people.join() === 'd', JSON.stringify(row('Lampář')));
  ma('„Brusič skla“ (část za středníkem) má vlastní řádek', row('Brusič skla')?.people.join() === 'e');
  ma('osoba bez povolání se nepočítá (děti, ×, †, pomáhal …)', !r.rows.some((x) => x.people.includes('f')) && r.known === 5, `known=${r.known}`);
  ma('řádky navíc jsou označené own', row('Kolovrátkář')?.own === true && row('Sedláci, rolníci, statkáři')?.own === false);
}

// 4. konfigurace projektu
{
  const cfg = { skupiny: [
    { nazev: 'Kolovrátkáři', slova: ['kolovrátkář', 'Drehorgelspieler'] },           // nová skupina
    { nazev: 'mlynáři', slova: ['moučník'] },                                         // doplnění (název bez ohledu na velikost)
    { nazev: 'Vojáci a četníci', slova: ['legionář'], nahradit: true },                // přepsání
  ], odstranit: ['Žebráci a chudí'] };
  const { kam: k } = zkus(['Kolovrátkář', 'Drehorgelspieler', 'moučník', 'voják', 'legionář', 'žebrák'], cfg);
  ma('nová skupina z konfigurace', skup(k, 'Kolovrátkář') === 'Kolovrátkáři' && skup(k, 'Drehorgelspieler') === 'Kolovrátkáři', skup(k, 'Kolovrátkář'));
  ma('doplněná slova výchozí skupiny', skup(k, 'moučník') === 'Mlynáři', skup(k, 'moučník'));
  ma('nahrazená slova: nové platí, staré ne', skup(k, 'legionář') === 'Vojáci a četníci' && skup(k, 'voják') === 'Voják', `${skup(k, 'legionář')} / ${skup(k, 'voják')}`);
  ma('odstraněná skupina: povolání dostane vlastní řádek', skup(k, 'žebrák') === 'Žebrák');
  const g0 = sestavSkupiny();
  ma('bez konfigurace platí výchozí skupiny', g0.length === SKUPINY.length && sestavSkupiny({}).length === SKUPINY.length);
  ma('sestavSkupiny nemění výchozí seznam', SKUPINY.find((s) => s.nazev === 'Mlynáři').slova.cs.every((x) => x !== 'moučník'));
}

// 5. povolání jiných lidí ve faktu se osobě nepřipisuje; povolání ve faktu o úmrtí se počítá
{
  const osoby = [
    { slug: 'zemrel', facts: ['† 28. 8. 1778 Ves č. 23, sedlák (zapsáno 68 let)'] },
    { slug: 'vdova', facts: ['† 6. 7. 1820 Ves č. 23, 63 let, souchotiny (vdova po sedlákovi Janu)'] },
    { slug: 'citace', facts: ['v zápisech „Magdalena, Tochter des Johann Bauers Nro 47“ (1810)'] },
    { slug: 'snatek', facts: ['1. × Jan Novák, rychtář (1716), † před 1718'] },
    { slug: 'manzelka', facts: ['1651 v obci, žena podruha a tkadlece Jakuba, 18 let', '1700 manželka mlynáře Jana'] },
    { slug: 'deti', facts: ['Žofie (* 9. 1. 1712) je v rejstříku chybně; Augustin (* 8. 3. 1714) se stal farářem'] },
    { slug: 'skola', facts: ['elektrikář; 5 tříd obecné a 3 měšťanské školy'] },
    { slug: 'podruh', facts: ['1651 nádeník v obci (podruhem u Jana Nováka, sedláka), 28 let'] },
    { slug: 'hostitel', facts: ['1651 podruh a tkadlec v obci (v domě sedláka Matěje), 20 let'] },
  ];
  const r = trid(osoby, sestavSkupiny());
  const sk = (slug) => r.rows.filter((x) => x.people.includes(slug)).map((x) => x.name.split(',')[0].split(' ')[0]);
  ma('povolání ve faktu o úmrtí se počítá (sedlák)', sk('zemrel').join() === 'Sedláci', sk('zemrel').join());
  ma('„vdova po sedlákovi“ není sedlák', sk('vdova').length === 0, sk('vdova').join());
  ma('povolání v citaci (otcovo) se nepočítá', sk('citace').length === 0, sk('citace').join());
  ma('povolání manžela za „×“ se nepočítá', sk('snatek').length === 0, sk('snatek').join());
  ma('„manželka mlynáře“ uprostřed faktu se nepočítá', !sk('manzelka').includes('Mlynáři'), sk('manzelka').join());
  ma('fakt o dětech („(* …)“) se nepočítá', sk('deti').length === 0, sk('deti').join());
  ma('„měšťanská škola“ není měšťan; elektrikář se pozná', sk('skola').join() === 'Ostatní', sk('skola').join());
  ma('nádeník u sedláka: jen nádeník', sk('podruh').join() === 'Podruzi', sk('podruh').join());
  ma('tkadlec v domě sedláka: podruh a tkadlec, ne sedlák', !sk('hostitel').includes('Sedláci') && sk('hostitel').includes('Tkalci'), sk('hostitel').join());
  ma('vlastniText: fakt o narození je prázdný', vlastniText('* 1. 1. 1800 Ves, syn sedláka') === '');
}

// 6. fakt o události (začíná rokem nebo datem) nese povolání osoby jen hned za rokem; kněz, svědek a bába ze zápisu ne
{
  const F = {
    elektrikar: ['elektrikář', '1930 při sňatku svobodný, ohlášky 1. a 8. 6. 1930; oddal zástupce faráře Karel Malý (zápis 1930)'],
    krest: ['1860 křest: křtil farář Jan Malý; porodní bába Marie Nová; místo kmotra Petr Dub, malíř'],
    oddana: ['1910 svobodná, 24 let; sňatek oddal kaplan Jan Malý; svědek Petr Dub (?), železniční zřízenec, a Jan Lípa, dělník'],
    svatosti: ['1740 označena jako selka; svátosti přijala od faráře Jana Malého'],
    uveden: ['1875 uveden jako domkář ve Vsi č. 3'],
    dvaRoky: ['1880 a 1910 podruh ve Vsi'],
    casti: ['1850 šenkýř ve Vsi; 1860 měšťan, 1865 hospodský'],
    rula: ['1654 sedlák ve Vsi – berní rula'],
    pastyr: ['1790–1795 slouha (obecní pastýř) ve Vsi'],
    chot: ['1900–1905 přihlášena jako choť kováře a hostinského', 'choť kováře'],
    vojna: ['na vojně 1. 4. – 30. 9. 1960 písař', '1. 10. – 20. 12. 1959 základní vojenský výcvik', '5. 6. – 15. 6. 1965 vojenské cvičení'],
    datum: ['3. 10. 1880 pokřtěn farářem Janem Malým; kmotr Petr Dub, sedlák'],
    zeny: ['úřednice, korespondentka pojišťovny'],
    podruhe: ['oženil se podruhé ve Vsi'],
  };
  const g = sestavSkupiny();
  const r = trid(Object.entries(F).map(([slug, facts]) => ({ slug, facts })), g);
  const sk = (slug) => r.rows.filter((x) => x.people.includes(slug)).map((x) => x.name.split(',')[0].split(' ')[0]).sort().join();
  const CEKAM = { elektrikar: 'Ostatní', krest: '', oddana: '', svatosti: 'Sedláci', uveden: 'Chalupníci', dvaRoky: 'Podruzi', casti: 'Hostinští,Měšťané',
    rula: 'Sedláci', pastyr: 'Šafáři', chot: '', vojna: '', datum: '', zeny: 'Úředníci', podruhe: '' };
  for (const [slug, ma2] of Object.entries(CEKAM)) ma(`událost v zápisu, „${slug}“ → ${ma2 || 'nic'}`, sk(slug) === ma2, sk(slug));
  // Statistiky a stránka osoby se nesmějí rozejít: kdo je ve skupině, má na své stránce odpovídající slovo
  for (const row of r.rows) for (const slug of row.people) ma(`${slug}: „${row.name}“ je i na stránce osoby`, slovaPovolani(F[slug], g).some((x) => row.rx.test(x.slovo)), JSON.stringify(slovaPovolani(F[slug], g)));
  ma('rok patří k povolání za ním („sedlák …, 1820 rychtář“)', JSON.stringify(slovaPovolani(['sedlák ve Vsi č. 6, 1820 rychtář'], g).map((x) => [x.slovo, x.rok])) === '[["sedlák",null],["rychtář",1820]]', JSON.stringify(slovaPovolani(['sedlák ve Vsi č. 6, 1820 rychtář'], g)));
  ma('rok u povolání je z jeho části faktu', slovaPovolani(F.casti, g).map((x) => x.slovo + x.rok).sort().join() === 'hospodský1865,měšťan1860,šenkýř1850', JSON.stringify(slovaPovolani(F.casti, g)));
}

const n = pocetSlov();
console.log(`\nSkupin: ${SKUPINY.length}; slov česky ${n.cs}, německy ${n.de}, latinsky ${n.la}`);
// stav (měšťan, výměnkář) se pozná i po sestavení s úpravami projektu
ma('stav', sestavSkupiny({ skupiny: [{ nazev: 'Měšťané, šlechta a soukromníci', slova: ['zkouška'] }] }).filter((s) => s.stav).length === 2);
{ const { kam } = zkus(['štěpař', 'půlláník', 'obecní sluha', 'fossor']);
  ma('štěpař není držitel', skup(kam, 'štěpař').startsWith('Šafáři'), skup(kam, 'štěpař'));
  ma('půlláník je sedlák', skup(kam, 'půlláník').startsWith('Sedláci'), skup(kam, 'půlláník'));
  ma('obecní sluha není úředník', skup(kam, 'obecní sluha').startsWith('Podruzi'), skup(kam, 'obecní sluha'));
  ma('fossor je nejednoznačný', !/Učitelé|Dělníci/.test(skup(kam, 'fossor')), skup(kam, 'fossor')); }
for (const f of ['bydliště: Lhota, Kupeckého 5', 'narozen v rodině sedláka', 'dům čp. 5 držel sedlák Jan', 'kostel opravil kovář Malý']) ma('cizí povolání: ' + f, vlastniText(f) === '');
ma('kostelník zůstává', vlastniText('kostelník ve Lhotě') !== '');
console.log(chyby ? `\n${chyby} CHYB` : '\nVšechno prošlo.');
process.exit(chyby ? 1 : 0);
