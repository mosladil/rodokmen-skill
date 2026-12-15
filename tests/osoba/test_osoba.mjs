// Test povolání a časové osy na stránce osoby a vějíře od osoby (vymyšlené osoby, žádná skutečná data).
// Z kořene repozitáře:  node tests/osoba/test_osoba.mjs
import { sestavOsu } from '../../skills/rodokmen/template/web/src/lib/osa.js';
import { datumZapisu, parseFact } from '../../skills/rodokmen/template/web/src/lib/fakta.js';
import { sestavSkupiny, slovaPovolani } from '../../skills/rodokmen/template/web/src/lib/povolani.js';
import { vejirOd } from '../../skills/rodokmen/template/web/src/lib/fan-od.js';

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
ma('dítě z faktu „děti“ je křest dítěte, cizí křest téhož roku ne', osa3.map((x) => x.stitek).join() === 'narození,křest dítěte,křest v příbuzenstvu', osa3);
ma('„* a křest“ je den narození, „* (křest)“ den křtu', parseFact('* a křest 16. 1. 1784 Lhota')?.krest === false && parseFact('* (křest) 2. 2. 1712 Lhota')?.krest === true);
const osa4 = sestavOsu({ name: 'Petr Malý', years: '', facts: ['† 1694 Lhota'] }, [{ key: 's', kind: 'O', date: '1682', title: 'Sňatek Tomáše Malého 1682 (otec Petr Malý)' }], {});
ma('svatba někoho jiného je označená i bez faktu o vlastní svatbě', osa4[0].stitek === 'svatba v příbuzenstvu', osa4);
ma('pořadí v roce: ISO i české datum', JSON.stringify([datumZapisu('1856-09-21'), datumZapisu('10. 11. 1913'), datumZapisu('1651')]) === '[{"y":1856,"m":9,"d":21},{"y":1913,"m":11,"d":10},{"y":1651}]');

// 3. vějíř od osoby: jen její předci
const lide = Object.fromEntries([1, 2, 3, 4, 5, 8, 9].map((k) => [k, { n: `Osoba ${k} <b>`, y: '1800–1860', st: 'doc', h: `/osoba/o${k}/`, t: 1 }]));
const svg = vejirOd(lide, 2, {});
ma('vějíř od osoby 2 má 5 lidí z její větve', (svg.match(/<a href/g) || []).length === 5 && !svg.includes('/osoba/o1/') && !svg.includes('/osoba/o3/'));
ma('vějíř: jména jsou ošetřená a bez NaN', !svg.includes('<b>') && !/NaN|undefined/.test(svg));

console.log(chyby ? `${chyby} chyb` : 'Všechno prošlo.');
process.exit(chyby ? 1 : 0);
