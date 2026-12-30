// Cesta časem: výběr větví, vzdálenost, začátek vyprávění. Vymyšlené údaje. Spuštění: node tests/web/test_cesta.mjs
import assert from 'node:assert/strict';
import { rokyZivota, presneRoky } from '../../skills/rodokmen/template/web/src/lib/roky-zivota.js';
import { doRoku, kmText, krokuText, mezitim, najdiCesty, poOtci, vzdalenost, zacatek } from '../../skills/rodokmen/template/web/src/lib/cesta.js';

const lide = {
  ja: { path: ['ja'], father: 'otec', mother: 'matka' }, otec: { path: ['otec', 'ja'], father: 'deda', mother: null }, matka: { path: ['matka', 'ja'] },
  deda: { path: ['deda', 'otec', 'ja'], father: 'pradeda', mother: 'prababa' },
  pradeda: { path: ['pradeda', 'deda', 'otec', 'ja'] }, prababa: { path: ['prababa', 'deda', 'otec', 'ja'], father: null, mother: 'praprababa' },
  praprababa: { path: ['praprababa', 'prababa', 'deda', 'otec', 'ja'] },
};
const roky = { pradeda: 1820, praprababa: 1790 };
const { konce, pres } = najdiCesty(lide, (s) => roky[s] ?? null);
assert.deepEqual(konce, ['pradeda', 'praprababa']);   // matka je konec, ale moc blízko
assert.equal(pres.deda, 'praprababa');
assert.equal(pres.pradeda, 'pradeda');
assert.equal(pres.matka, undefined);
assert.deepEqual(najdiCesty({ ja: lide.ja }, () => null), { konce: [], pres: {} });

assert.deepEqual(poOtci(lide, 'ja'), ['pradeda', 'deda', 'otec', 'ja']);
assert.deepEqual(poOtci({ a: { father: 'b' }, b: { father: 'a' } }, 'a'), ['b', 'a']);   // chyba v datech nezacyklí

const km = vzdalenost({ lat: 50.0755, lon: 14.4378 }, { lat: 49.1951, lon: 16.6068 });   // Praha–Brno
assert.ok(km > 180 && km < 190, km);
assert.deepEqual([kmText(12), kmText(37), kmText(185), kmText(6490)], ['', 'asi 40 km', 'asi 200 km', 'asi 6\u00a0500 km']);
assert.deepEqual([krokuText(3), krokuText(9)], ['3 kroky', '9 kroků']);
assert.deepEqual([doRoku('1836'), doRoku('asi 1590')], ['do roku 1836', 'asi do roku 1590']);
assert.equal(zacatek('Jan byl kovář v č. 5. Oženil se brzy.\n\nDruhý odstavec.', 40), 'Jan byl kovář v č. 5. Oženil se brzy.');
assert.equal(zacatek('Jan byl kovář v č. 5. Oženil se brzy.', 25), 'Jan byl kovář v č. 5.');
assert.equal(zacatek(''), '');
const u = [{ rok: 1800, text: 'a' }, { rok: 1810, vaha: 2, text: 'b' }, { rok: 1815, obce: ['X'], text: 'c' }, { rok: 1820, text: 'd' }, { rok: 1830, text: 'e' }];
assert.deepEqual(mezitim(u, 1800, 1830, 2).map((x) => x.rok), [1820, 1810]);
assert.deepEqual(mezitim(u, null, 1830), []);
const roz = (y) => { const r = rokyZivota(y); return [r.b, r.d, r.zil]; };
assert.deepEqual(['* ? – po 1718', '? – po 1701 (?)', '† po 1701', '? – před 1743', 'doložena 1651–1660', '≈1721–1787', '† 1668', '* 1836', ''].map(roz),
  [[null, null, [1718]], [null, null, [1701]], [null, null, [1701]], [null, 1743, undefined], [null, null, [1651, 1660]], [1721, 1787, undefined], [null, 1668, undefined], [1836, null, undefined], [null, null, undefined]]);
const pr = (y) => { const r = presneRoky(y); return [r.b, r.d]; };
assert.deepEqual(['1810–1870', '* 1826', '≈1700–1760', '1700–před 1743', '† 1668', 'žil 1724–1728', 'doložen 1724–1728', ''].map(pr),
  [[1810, 1870], [1826, null], [null, 1760], [1700, null], [null, 1668], [null, null], [null, null], [null, null]]);
console.log('Cesta časem: OK');
