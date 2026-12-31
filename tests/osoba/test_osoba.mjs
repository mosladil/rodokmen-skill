// Test povolání a časové osy na stránce osoby a vějíře od osoby (vymyšlené osoby, žádná skutečná data).
// Z kořene repozitáře:  node tests/osoba/test_osoba.mjs
import { sestavOsu } from '../../skills/rodokmen/template/web/src/lib/osa.js';
import { datumZapisu, parseFact } from '../../skills/rodokmen/template/web/src/lib/fakta.js';
import { sestavSkupiny, slovaPovolani } from '../../skills/rodokmen/template/web/src/lib/povolani.js';
import { vejirOd } from '../../skills/rodokmen/template/web/src/lib/fan-od.js';
import { skupinaFaktu, skupinyFaktu, cislaFaktu, textFaktu } from '../../skills/rodokmen/template/web/src/lib/skupiny-faktu.js';
import { detiPary, sourozenec, dalsiManzelstvi, rokNarozeni } from '../../skills/rodokmen/template/web/src/lib/sourozenci.js';
import { faktaVet, pribuzniOsoby, sOdkazy } from '../../skills/rodokmen/template/web/src/lib/odkazy-pribehu.js';

let chyby = 0;
const ma = (nazev, ok, detail = '') => { if (!ok) chyby++; console.log((ok ? 'OK   ' : 'CHYBA ') + nazev + (ok ? '' : '\n    ' + JSON.stringify(detail))); };

// 1. povolání
const sk = sestavSkupiny();
const pov = (...f) => slovaPovolani(f, sk).map((x) => x.slovo + (x.rok ? ` ${x.rok}` : '')).join(', ');
const je = (cekam, ...f) => ma(`${f.join(' | ')} → „${cekam}“`, pov(...f) === cekam, pov(...f));
je('', 'kmotři Jan Novák, sedlák, a Marie Malá, rychtářka');
je('', 'svědci Jan Novák, mlynář', 'bratři Josef a Jan, kováři', 'dcery: Anna, provdaná za krejčího');
je('hostinský', 'povolání: hostinský');
je('sedlák 1777', 'sedlák v Lhotě č. 23 (1777, 1784)');
je('zahradník 1786, domkář 1808', 'zahradník (hortulanus) v Lhotě č. 1 (1786), později domkář (1808–1822)');
je('sedlák 1778', '† 28. 8. 1778 Lhota č. 23, sedlák');
je('', '1931 zvolen do zastupitelstva, rolník', 'odveden 1915 jako voják');
je('zahradník 1888, dělník 1913', '1888 zahradník v Lhotě č. 100', '1898 zahradník v Lhotě č. 36', '1913 uváděn jako dělník v Lhotě');
je('kovářský pomocník', 'kovářský pomocník na železárně');

// 1b. fakta po skupinách (druhá část stránky osoby)
for (const [cekam, f] of [
  ['narozeni', '* 1. 2. 1801 Lhota č. 5'], ['narozeni', 'nejspíš křest 3. 4. 1750 Lhota'], ['narozeni', '1801 křest: otec Jan Nový, sedlák; kmotr Petr Malý'],
  ['narozeni', 'kmotři 1801: Petr Malý, sedlák'], ['svatba', '1. × 5. 6. 1825 Lhota, Anna Malá'], ['svatba', 'okolnosti zápisu: 1825 svatba ve Lhotě; svědci Jan a Petr'],
  ['rodina', 'děti: Jan 1826, Marie 1828'], ['rodina', '1826 syn Jan pokřtěn 7. 8. ve Lhotě'], ['rodina', 'dcera Marie se provdala za Petra Malého'],
  ['rodina', '1830 pokřtěna dcera Anna; kmotra Eva'], ['prace', 'povolání: mlynář (1830)'], ['prace', 'sedlák ve Lhotě č. 5'], ['prace', 'z Horní Lhoty'],
  ['prace', '1830 koupil chalupu č. 5'], ['smrt', '† 1870 Lhota'], ['smrt', 'pohřben 3. 4. 1870'], ['jmeno', 'v zápisech psán „Johann Nowy“ (1801)'],
  ['smrt', 'zemřel jako vdovec po Anně Malé (zápis 1870)'], ['prace', '1. 11. 1900 odjezd ze Lhoty do Vídně'], ['ostatni', 'častý kmotr ve Lhotě'], ['ostatni', 'něco docela jiného'],
]) ma(`skupina: ${f}`, skupinaFaktu(f) === cekam, skupinaFaktu(f));
const vse = ['† 1870 Lhota', '* 1801 Lhota', 'okolnosti zápisu: 1870 pohřbil farář', 'xyz'];
ma('skupiny: žádný fakt se neztratí a jdou od narození', JSON.stringify(skupinyFaktu(vse).map((s) => [s.klic, s.fakta])) ===
  JSON.stringify([['narozeni', ['* 1801 Lhota']], ['smrt', ['† 1870 Lhota', '1870 pohřbil farář']], ['ostatni', ['Xyz']]]), skupinyFaktu(vse));

// 1c. odkazy ve vyprávění: jména na osoby, čísla na fakta
const f1 = ['× 5. 6. 1825 Lhota, Anna Malá', '* 1. 2. 1801 Lhota č. 5', '† 3. 4. 1870 Lhota', '1840 koupil mlýn v Dolní Lhotě', 'sedlák ve Lhotě č. 5'];
const cis = cislaFaktu(f1);
ma('čísla faktů odpovídají pořadí na stránce', skupinyFaktu(f1).every((s) => s.fakta.every((t, i) => s.cisla[i] === cis[f1.findIndex((x) => textFaktu(x) === t)])), cis);
const rodina = {
  jan: { slug: 'jan', name: 'Jan Nový', father: 'otec', mother: null, spouse: 'anna', children: ['karel'], side: [{ name: 'Marie Nová (1803–1880)', text: 'Sestra Jana.' }] },
  otec: { slug: 'otec', name: 'Jan Nový', children: ['jan'] }, anna: { slug: 'anna', name: 'Anna Malá', children: ['karel'] },
  karel: { slug: 'karel', name: 'Karel Nový', children: [], spouse: null },
};
const odkaz = (t) => sOdkazy(t, pribuzniOsoby(rodina.jan, rodina), f1, (i) => cis[i]).text;
const bez = (t) => odkaz(t).replace(/⟦\d+⟧/g, '');
ma('jméno ve 7. pádě', bez('Vzal si ji. Žil s Annou Malou ve vsi.').includes('s [Annou Malou](/osoba/anna/) ve'), bez('Žil s Annou Malou ve vsi.'));
ma('křestní jméno po slově „syn“', bez('Pomáhal mu syn Karel.') === 'Pomáhal mu syn [Karel](/osoba/karel/).', bez('Pomáhal mu syn Karel.'));
ma('samotné křestní jméno bez příbuzenství se neodkáže', bez('Karel byl císař.') === 'Karel byl císař.');
ma('stejnojmenný otec: jen se slovem „otec“', bez('Jan Nový byl sedlák.') === 'Jan Nový byl sedlák.' && bez('Byl to syn, otec Jan Nový mu dal dům.').includes('otec [Jan Nový](/osoba/otec/)'), bez('Byl to syn, otec Jan Nový mu dal dům.'));
ma('sourozenec se neodkazuje', bez('Starala se o něj sestra Marie.') === 'Starala se o něj sestra Marie.');
ma('každý fakt má číslo jen jednou', (odkaz('Zemřel na jaře 1870. Zemřel doma.').match(/⟦/g) || []).length === 1, odkaz('Zemřel na jaře 1870. Zemřel doma.'));
ma('povolání bez data číslo nemá', !odkaz('Byl to sedlák ve Lhotě č. 5.').includes('⟦'), odkaz('Byl to sedlák ve Lhotě č. 5.'));
ma('ruční odkaz zůstane', bez('Vzal si [Annu Malou](/osoba/anna/).') === 'Vzal si [Annu Malou](/osoba/anna/).', bez('Vzal si [Annu Malou](/osoba/anna/).'));
const kam = (veta) => [...odkaz(veta).matchAll(/⟦(\d+)⟧/g)].map((m) => f1[cis.indexOf(+m[1])]);
ma('narození, svatba, smrt vedou na svůj fakt', kam('Jan se narodil v zimě 1801.')[0] === f1[1] && kam('Ve čtyřiadvaceti se oženil s Annou Malou.')[0] === f1[0] && kam('Zemřel na jaře 1870.')[0] === f1[2]);
ma('koupě mlýna vede na svůj fakt', kam('V roce 1840 koupil mlýn.').join() === f1[3], kam('V roce 1840 koupil mlýn.'));
ma('smrt někoho jiného nevede na jeho úmrtí', kam('Jeho otec zemřel mladý.').length === 0, kam('Jeho otec zemřel mladý.'));
const kam2 = (veta, fakta) => faktaVet([veta], fakta)[0].map((i) => fakta[i]);
const f2 = ['× 4. 4. 1903 Lhota, Anna Malá', '1903 sňatek 4. 4. ve Lhotě: ženich 27 let, svobodný', '12. 11. 1903 se mu ve Lhotě narodila dcera Eva', '1925 uveden jako zemřelý otec nevěsty Evy a jeho žena Anna Malá z Lhoty'];
ma('svatba i narození dítěte v jedné větě', kam2('Na jaře 1903 se vzali a na podzim se jim narodila dcera Eva.', f2).join() === [f2[0], f2[2]].join(), kam2('Na jaře 1903 se vzali a na podzim se jim narodila dcera Eva.', f2));
ma('společná jen jména nestačí', kam2('Později za ním přijela Anna Malá ze Lhoty.', f2).length === 0, kam2('Později za ním přijela Anna Malá ze Lhoty.', f2));
ma('věta bez opory nemá číslo', kam('Víc o tom nevíme.').length === 0);

// 2. časová osa
const matka = { name: 'Marie Nová', years: '1856–1898', sex: 'F', facts: ['* 21. 9. 1856 Lhota', '× 25. 8. 1885 Lhota, Jan Starý', '† 4. 11. 1898 Lhota'] };
const syn = { name: 'Jan Starý', years: '1888–1950', sex: 'M', facts: ['* 1. 11. 1888 Lhota', '× 10. 11. 1913 Lhota, Anna Malá'] };
const recs = [
  { key: 'k1', kind: 'N', date: '1856-09-28', title: 'Křest Marie Nové 1856' },
  { key: 'k2', kind: 'O', date: '25. 8. 1885', title: 'Sňatek 1885' },
  { key: 'k3', kind: 'N', date: '1. 11. 1888', title: 'Křest Jana Starého 1888' },
  { key: 'k4', kind: 'Z', date: '6. 11. 1898', title: 'Úmrtí Marie Staré 1898' },
  { key: 'k5', kind: 'O', date: '1913-11-10', title: 'Sňatek Jana Starého 1913' },
  { key: 'k6', kind: 'N', date: '1890-01-02', title: 'Křest Josefa Nového 1890 (synovec)' },
  { key: 'k7', kind: 'O', date: '1850-01-02', title: 'Sňatek rodičů 1850' },
];
const osa = sestavOsu(matka, recs, { deti: [syn], svatby: ['× 25. 8. 1885 Lhota, Marie Nová'] });
const radek = (k) => osa.find((x) => x.zapis === k);
ma('na ose jen události za života osoby', osa.map((x) => x.zapis).join() === 'k1,k2,k3,k6,k4', osa);
ma('věk při vlastní svatbě je přesný (před narozeninami)', radek('k2').vek.let === 28 && !radek('k2').vek.asi, radek('k2'));
ma('věk při smrti podle dne smrti, ne pohřbu', radek('k4').vek.let === 42, radek('k4'));
ma('křest dítěte je označený a bez věku', radek('k3').pribuzny && radek('k3').stitek === 'křest dítěte' && radek('k3').vek === null, radek('k3'));
ma('křest příbuzného je označený a bez věku', radek('k6').stitek === 'křest v příbuzenstvu' && radek('k6').vek === null, radek('k6'));
ma('fakt se zápisem se neopakuje', osa.length === 5, osa);
const otec = { name: 'Jan Starý', years: '≈1780–1850', sex: 'M', facts: ['* asi 1780', '† 1850 Lhota'] };
const osa2 = sestavOsu(otec, [{ key: 'a', kind: 'Z', date: '1850-02-02', title: 'Úmrtí Anny Staré 1850' }], {});
ma('úmrtí manželky ve stejném roce se nebere jako jeho', osa2.find((x) => x.zapis === 'a')?.stitek === 'úmrtí v příbuzenstvu', osa2);
ma('odhad narození → „asi“', osa2.find((x) => !x.zapis && x.znak === '†')?.vek.asi === true, osa2);
const tata = { name: 'Jan Starý', years: '1784–1823', sex: 'M', facts: ['* a křest 16. 1. 1784 Lhota', 'děti: Anna (* 1810), Jan (* 1811)'] };
const osa3 = sestavOsu(tata, [{ key: 'd', kind: 'N', date: '10. 2. 1810', title: 'Křest Anny Staré 1810' }, { key: 'n', kind: 'N', date: '10. 2. 1811', title: 'Křest Petra Nového 1811' }], {});
ma('dítě z faktu „děti“ je křest dítěte, cizí křest téhož roku ne', osa3.map((x) => x.stitek).join() === 'narození,křest dítěte,křest v příbuzenstvu,úmrtí', osa3);
// celý život: děti, rozvod, předchozí manželství, práce a úmrtí známé jen z let života
const zivotJany = sestavOsu({ name: 'Jana Nová', sex: 'F', years: '1901–≈1980', facts: ['* 3. 3. 1901 Lhota', '× 5. 5. 1925 Lhota, Petr Nový', 'poprvé provdaná Malá, rozvedená před rokem 1925', 'manželství rozvedeno rozsudkem soudu ve Lhotě 7. 7. 1950', '1930 bydlela ve Lhotě č. 5'] },
  [{ key: 'k', kind: 'N', date: '9. 9. 1926', title: 'Křest Evy Nové (1926)' }],
  { vsechnyDeti: [{ jmeno: 'Eva Nová', rok: 1926, roky: '* 1926' }, { jmeno: 'Karel', rok: 1928, roky: '1928–1931' }, { jmeno: 'Marie', rok: 1970, roky: '* 1970' }], partner: { name: 'Petr Nový', sex: 'M', years: '1899–1960', facts: ['† 1. 2. 1960 Lhota'] } });
ma('osa ukáže děti, rozvody, práci, ovdovění i přibližné úmrtí', zivotJany.map((x) => `${x.rok} ${x.stitek}`).join() === '1901 narození,1925 rozvod,1925 sňatek,1926 narození dítěte,1928 narození dítěte,1930 práce a bydlení,1931 úmrtí dítěte,1950 rozvod,1960 úmrtí manžela,1980 úmrtí', zivotJany);
ma('u úmrtí blízkých je věk zemřelého, věk předka zůstává vedle', (({ vekZemreleho: z, vek: v }) => z.let === 61 && z.asi && v.let === 58)(zivotJany.find((x) => x.stitek === 'úmrtí manžela')) && zivotJany.find((x) => x.stitek === 'úmrtí dítěte').vekZemreleho.let === 3 && !zivotJany.some((x) => x.pribuzny), zivotJany);
const rokem = sestavOsu({ name: 'Jan Nový', sex: 'M', years: '1900–1970', facts: ['* 3. 3. 1900 Lhota', '1930 bydlel ve Lhotě č. 5'] }, [], { vsechnyDeti: [{ jmeno: 'Eva Nová', rok: 1930, roky: '1930–1930', den: '5. 5. 1930' }] });
ma('údaj jen s rokem je až za přesnými daty: dítě se napřed narodí', rokem.map((x) => x.stitek).join() === 'narození,narození dítěte,úmrtí dítěte,práce a bydlení,úmrtí' && rokem.find((x) => x.stitek === 'úmrtí dítěte').vekZemreleho === null, rokem);
ma('zápis o křtu je na řádku dítěte, ne podruhé', zivotJany.find((x) => x.rok === 1926).zapis === 'k' && zivotJany.find((x) => x.rok === 1926).hlavicka === 'Narodila se dcera Eva', zivotJany);
ma('rok narození jen z narození, ne z úmrtí', ['1824–1880', '≈1662', '* 1950', '1662/1668 – po 1720', '? – asi 1731', '† 1844', '? – 1737', 'před 1668', '– před 1782', '* ?', '* asi 1756'].map((x) => rokNarozeni(x).rok).join() === '1824,1662,1950,1662,,,,,,,1756');
ma('dítě na dvou místech stromu je jednou', detiPary({ linie: [{ slug: 'eva', name: 'Eva', years: '1700' }, { slug: 'eva', name: 'Eva', years: '1700' }] }).length === 1);
const dveEvy = sestavOsu({ name: 'Jan Nový', sex: 'M', years: '1670–1740', facts: [] }, [{ key: 'e', kind: 'N', date: '6. 12. 1700', title: 'Křest Evy Nové (1700)' }], { vsechnyDeti: [{ jmeno: 'Eva', rok: 1699, roky: '* 1699' }, { jmeno: 'Eva', rok: 1700, roky: '* 1700' }] });
ma('zápis patří té ze dvou stejnojmenných dětí, které sedí rok', dveEvy.map((x) => `${x.rok} ${x.zapis}`).join() === '1699 null,1700 e,1740 null', dveEvy);
const bratranec = sestavOsu({ name: 'Petr Nový', sex: 'M', years: '1727–1790', facts: ['× 4. 5. 1750 Lhota, Ida Bílá', '× 4. 5. 1750 Lhota, Ida'] }, [
  { key: 'b', kind: 'N', date: '3. 6. 1762', title: 'Křest Víta, syna Jiřího Nového (1762)' }, { key: 'v', kind: 'N', date: '9. 4. 1763', title: 'Křest Víta, syna Petra Nového (1763)' }], { vsechnyDeti: [{ jmeno: 'Vít', rok: 1763, roky: '* 1763', den: '7. 4. 1763' }] });
ma('křest bratrance se nepřipojí k dítěti a svatba je jednou', bratranec.find((x) => x.stitek === 'narození dítěte').zapis === 'v' && bratranec.filter((x) => x.stitek === 'sňatek').length === 1, bratranec);
ma('křest syna není vlastní křest', !sestavOsu({ name: 'Petr Nový', sex: 'M', years: '– před 1782', facts: ['× 4. 5. 1750 Lhota, Ida Bílá'] }, [{ key: 's', kind: 'N', date: '1. 2. 1752', title: 'Křest Petra, syna Petra Nového (1752)' }], {}).some((x) => x.stitek === 'křest'));
const trojeVity = detiPary({ otec: { name: 'Petr Nový', facts: ['děti: Vít 1839, Vít 1840, Vít 1841, Marie 1843, Eva 1846'] }, linie: [{ slug: 'm', name: 'Markéta Nová', years: '? – 1890', side: [{ name: 'Vít Nový (asi 1841–1855)', text: 'Bratr Markéty.' }, { name: 'Eva Nová (asi 1845–1900)', text: 'Sestra Markéty.' }] }] }).map((x) => `${x.jmeno.split(' ')[0]} ${x.rok}`).join();
ma('stejnojmenné děti po sobě a Marie s Markétou se neslijí, odhad vedle seznamu se nezdvojí', trojeVity === 'Vít 1839,Vít 1840,Vít 1841,Marie 1843,Eva 1845,Markéta null', trojeVity);
const troj = sestavOsu({ name: 'Jan Nový', sex: 'M', years: '1670 – před 1730', facts: [] }, [{ key: 't', kind: 'N', date: '5. 2. 1700', title: 'Křest dvojčat Nových (1700)' }], { vsechnyDeti: [{ jmeno: 'Eva', rok: 1700, roky: '* 1700' }, { jmeno: 'Vít', rok: 1700, roky: '1700–1745' }] });
ma('dvojčata mají společný zápis a po „před 1730“ už nic není', troj.map((x) => `${x.rok} ${x.zapis}`).join() === '1700 t,1700 t', troj);
ma('„† před 1718“ nežil už ani v roce 1718', sestavOsu({ name: 'Jan Nový', sex: 'M', years: '1670 – před 1718', facts: [] }, [], { vsechnyDeti: [1716, 1717, 1718].map((rok) => ({ jmeno: 'Eva', rok, roky: `* ${rok}` })) }).at(-1)?.rok === 1717);
ma('rozvod „před rokem“ nemá datum', zivotJany[1].pred === 'před' && zivotJany[1].datum === null);
const doRoku = sestavOsu({ name: 'Jana Nová', sex: 'F', years: '1901–1980', facts: ['rozvedená před 6. 12. 1925 (zápis o sňatku)'] }, [{ key: 'o', kind: 'O', date: '6. (?) 11. 1935', title: 'Sňatek Petra Nového (1935)' }], { deti: [{ name: 'Petr Nový', facts: ['× listopad 1935 Lhota, Eva Malá'] }] });
ma('rozvod před celým datem je „do“ toho roku a nejistý den nevadí svatbě dítěte', doRoku[0].pred === 'do' && doRoku[1].stitek === 'svatba dítěte' && doRoku[1].datum === '6. (?) 11. 1935', doRoku);
ma('jediná událost: celé datum se ukáže, samotný rok ne', sestavOsu({ name: 'Ota Nový', sex: 'M', years: '* 1950', facts: ['* 2. 3. 1950 Lhota'] }, []).length === 1 && sestavOsu({ name: 'Ota Nový', sex: 'M', years: '* 1950', facts: ['* 1950'] }, []).length === 0);
ma('úmrtí doložené zápisem se z let života neopakuje', sestavOsu({ name: 'Jan Nový', sex: 'M', years: '1801–1853', facts: ['* 1801 Lhota'] }, [{ key: 'u', kind: 'Z', date: '9. 8. 1853', title: 'Úmrtí Jana Nového (1853)' }], {}).filter((x) => x.stitek === 'úmrtí').length === 1);
ma('„* a křest“ je den narození, „* (křest)“ den křtu', parseFact('* a křest 16. 1. 1784 Lhota')?.krest === false && parseFact('* (křest) 2. 2. 1712 Lhota')?.krest === true);
const osa4 = sestavOsu({ name: 'Petr Malý', years: '', facts: ['† 1694 Lhota'] }, [{ key: 's', kind: 'O', date: '1682', title: 'Sňatek Tomáše Malého 1682 (otec Petr Malý)' }], {});
ma('svatba někoho jiného je označená i bez faktu o vlastní svatbě', osa4[0].stitek === 'svatba v příbuzenstvu', osa4);
const osaK = sestavOsu({ name: 'Jan Novák', years: '1700–1760', facts: ['* 1700 Lhota', '† 1760, pohřben 5. 3. 1760'] }, [
  { key: 'kmotr', kind: 'N', date: '1. 2. 1730', title: 'Křest Marie Malé, Jan Novák kmotrem' }, { key: 'svedek', kind: 'O', date: '1. 2. 1731', title: 'Jan Novák svědkem' },
  { key: 'dite', kind: 'Z', date: '1. 1. 1760', title: 'Úmrtí Jana Nováka' }, { key: 'otec', kind: 'Z', date: '5. 3. 1760', title: 'Úmrtí Jana Nováka' }]);
ma('kmotr a svědek není vlastní křest ani svatba', ['kmotr', 'svedek'].every((k) => { const x = osaK.find((r) => r.zapis === k); return x.stitek === 'kmotr nebo svědek' && x.znak === '•' && !x.vek; }), osaK);
ma('jmenovce z téhož roku rozliší den pohřbu', osaK.find((r) => r.zapis === 'otec')?.stitek === 'úmrtí' && osaK.find((r) => r.zapis === 'dite')?.stitek === 'úmrtí v příbuzenstvu', osaK);
const osaN = sestavOsu({ name: 'Jan Novák', years: '≈1700–1760', facts: ['† před 1765', '† 5. 3. 1760 Lhota'] }, [
  { key: 'syn', kind: 'N', date: '1. 2. 1731', title: 'Křest Jana Nováka' }, { key: 'on', kind: 'N', date: '1. 2. 1702', title: 'Křest Jana Nováka' }]);
ma('vlastní křest je jen ten u roku narození', osaN.map((x) => x.stitek).join() === 'křest,křest v příbuzenstvu,úmrtí', osaN);
const krestBezRoku = (facts) => sestavOsu({ name: 'Anna Nová', years: '', facts }, [{ key: 'k', kind: 'N', date: '1. 2. 1731', title: 'Křest Anny Malé' }, { key: 'x', kind: 'N', date: '1. 2. 1735', title: 'Křest Jana Malého' }])[0]?.stitek;
ma('neznámé narození: cizí křest není její, jen když to říká fakt', krestBezRoku(['z Lhoty']) === 'křest v příbuzenstvu' && krestBezRoku(['pravděpodobně pokřtěna 1. 2. 1731 Lhota']) === 'křest');
const osaU = sestavOsu({ name: 'Jan Nový', years: '1700–1760', sex: 'M', facts: ['děti: Anna 1730–1732, Petr 1732'] }, [
  { key: 'u', kind: 'Z', date: '1. 2. 1732', title: 'Úmrtí Anny Nové' }, { key: 'n', kind: 'N', date: '5. 9. 1732', title: 'Křest Petra Nového' }]).filter((e) => e.rok === 1732);
ma('úmrtí dítěte se řadí podle dne v zápisu', osaU.map((e) => e.zapis).join() === 'u,n', osaU);
ma('pořadí v roce: ISO i české datum', JSON.stringify([datumZapisu('1856-09-21'), datumZapisu('10. 11. 1913'), datumZapisu('1651')]) === '[{"y":1856,"m":9,"d":21},{"y":1913,"m":11,"d":10},{"y":1651}]');

// 3. vějíř od osoby: jen její předci
const lide = Object.fromEntries([1, 2, 3, 4, 5, 8, 9].map((k) => [k, { n: `Osoba ${k} <b>`, y: '1800–1860', st: 'doc', h: `/osoba/o${k}/`, t: 1 }]));
const svg = vejirOd(lide, 2, {});
ma('vějíř od osoby 2 má 5 lidí z její větve', (svg.match(/<a href/g) || []).length === 5 && !svg.includes('/osoba/o1/') && !svg.includes('/osoba/o3/'));
ma('vějíř: jména jsou ošetřená a bez NaN', !svg.includes('<b>') && !/NaN|undefined/.test(svg));

console.log(chyby ? `${chyby} chyb` : 'Všechno prošlo.');
// sourozenci a všechny děti rodiny
{
  const jan = { k: 4, slug: 'jan', name: 'Jan Novák', years: '1822–1890', facts: ['* 1822 Lhota'], side: [
    { name: 'Marie Nováková (* 1820)', text: 'Sestra Jana, * 1. 2. 1820 Lhota.' },
    { name: 'Josef Novák (1826)', text: 'Nejspíš bratr Jana (4), křest 3. 3. 1826.' },
    { name: 'Karel Novák (* 1835)', text: 'Nevlastní bratr Jana z otcova druhého manželství.' },
    { name: 'Petr Malý', text: 'Bratr Evy, tedy strýc Jana.' }, { name: 'Adam Malý', text: 'Synovec Jana, syn jeho bratra.' }] };
  const slova = (x) => x.map((d) => `${d.jmeno} ${d.rok}${d.nejiste ? '?' : ''}`).join(', ');
  const otec = { facts: ['× 1819 Lhota, Anna Malá'] }, matka = { facts: ['* 1800'] };
  ma('sourozenci osoby jen z těch, kdo jimi jsou', slova(detiPary({ otec, matka, linie: [jan] })) === 'Marie Nováková 1820, Jan Novák 1822, Josef Novák 1826?, Karel Novák 1835', slova(detiPary({ otec, matka, linie: [jan] })));
  ma('dítě z otcova druhého manželství není u matky', !slova(detiPary({ otec, matka, linie: [jan] }, 'matka')).includes('Karel') && slova(detiPary({ otec, matka, linie: [jan] }, 'otec')).includes('Karel'));
  ma('druhá manželka jen u toho, čí byla', dalsiManzelstvi({ name: 'Jan Novák', side: [{ name: 'Eva Malá', text: 'Druhá manželka Jana Nováka.' }, { name: 'Ida Bílá', text: 'Druhá manželka Karla, bratra Jana.' }] }).map((m) => m.name).join() === 'Eva Malá');
  ma('sourozenec někoho jiného není sourozenec', sourozenec(jan.side[3], jan) === null && sourozenec(jan.side[4], jan) === null);
  const seznam = { facts: ['× 1819 Lhota, Anna Malá', 'děti: Marie 1820, Jan 1822, Tomáš 1824'] };
  ma('fakt „děti“ doplní, kdo mezi příbuznými není, a nikoho nezdvojí', slova(detiPary({ otec: seznam, matka, linie: [jan] }, 'matka')) === 'Marie Nováková 1820, Jan Novák 1822, Tomáš 1824, Josef Novák 1826?', slova(detiPary({ otec: seznam, matka, linie: [jan] }, 'matka')));
  const dve = { facts: ['1. × 1819, Anna Malá', '2. × 1834, Eva Malá', 'děti: Marie 1820, Jan 1822, Tomáš 1836'] };
  ma('seznam ze dvou manželství se nepřipíše manželce', !slova(detiPary({ otec: dve, matka, linie: [jan] }, 'matka')).includes('Tomáš') && slova(detiPary({ otec: dve, matka, linie: [jan] }, 'otec')).includes('Tomáš'));
}

process.exit(chyby ? 1 : 0);
