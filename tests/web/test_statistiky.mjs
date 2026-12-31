// node tests/web/test_statistiky.mjs – nadpisy stránky Statistiky, které se skládají z dat
import assert from 'node:assert/strict';
import { kdySeBrali, kratce, nadpisPovolani } from '../../skills/rodokmen/template/web/src/lib/pocty.js';
const m = (i, v = 5) => Array.from({ length: 12 }, (_, j) => (j === i ? v : 1));
assert.equal(kdySeBrali(m(10), [1, 9, 0, 0, 0, 0, 3]), 'Nejvíc svateb bylo v listopadu a v úterý');
assert.equal(kdySeBrali(m(1), [2, 2, 0, 0, 0, 0, 0]), 'Nejvíc svateb bylo v únoru');   // shoda dnů: den se nevybírá
assert.equal(kdySeBrali(Array(12).fill(1), Array(7).fill(1)), 'Kdy se brali');
assert.deepEqual(['Sedláci, rolníci, statkáři', 'Kováři a kovodělci', 'Doprava (formani)'].map(kratce), ['sedláci', 'kováři', 'doprava']);
const r = (name, n) => ({ name, people: Array(n) });
assert.equal(nadpisPovolani([r('Ostatní řemesla', 5), r('Mlynáři', 3), r('Kováři a kovodělci', 3)]), 'Nejčastěji to byli mlynáři a kováři');
assert.equal(nadpisPovolani([r('Mlynáři', 4), r('Ševci', 3)]), 'Nejčastěji to byli mlynáři, pak ševci');
// výběr větve a století
const { klic, adresa, vybery, vetevSedi, stoletiSedi } = await import('../../skills/rodokmen/template/web/src/lib/vyber-statistik.js');
assert.equal(adresa({ q: null, c: null }), '/statistiky/'); assert.equal(adresa({ q: [4, 5], c: 18 }), '/statistiky/vetev-4-5/18-stoleti/'); assert.equal(klic({ c: 19 }), '19-stoleti');
assert.equal(new Set(vybery([18, 19]).map(klic)).size, 21);
assert(vetevSedi(new Set([4, 7]), { q: [6, 7] }) && !vetevSedi(new Set([4]), { q: [5] }) && vetevSedi(undefined, {}) && stoletiSedi(18, { c: 18 }) && !stoletiSedi(null, { c: 18 }));
const { souvislost } = await import('../../skills/rodokmen/template/web/src/lib/souvislosti.js');
assert(souvislost('kdy', 20).includes('občanskou') && souvislost('kdy', 18) === '' && souvislost('kdy', null) === '');
// úmrtí podle měsíců a jména podle svatých
const { kdyUmirali } = await import('../../skills/rodokmen/template/web/src/lib/pocty.js');
assert.deepEqual(kdyUmirali([5, 5, 5, 5, 9, 1, 1, 1, 1, 0, 0, 0]), { zima: 20, leto: 4, nadpis: 'Nejvíc se umíralo od ledna do dubna' });
assert.equal(kdyUmirali(Array(12).fill(3)).nadpis, 'Umíralo se po celý rok podobně');
const { odSvatku, nahodou } = await import('../../skills/rodokmen/template/web/src/lib/svatky.js');
assert.deepEqual([odSvatku('Martin', 11, 11), odSvatku('Kašpar', 12, 31), odSvatku('Jan', 7, 1), odSvatku('Marie', 8, 15)], [0, 6, 7, null]);
assert.equal(nahodou('Martin', 7), 15 / 365); assert.equal(nahodou('Jan', 7), 45 / 365);
console.log('Statistiky: OK');

// ikona tématu zajímavostí: podle prvního známého slova, neznámé téma má hvězdu
const { ikonaTematu, IKONY } = await import('../../skills/rodokmen/template/web/src/lib/ikony.js');
const temata = { 'Vzorce v rodině': 'generace', 'Osudy, které se opakovaly': 'opakovani', 'Láska a svatby': 'prsteny', 'Neštěstí a nemoci': 'blesk', 'Nemoci a války': 'lahvicka',
  'Domy a řemesla': 'dum', 'Jména': 'pero', 'Úřad, soud a víra': 'listina', 'Co prozradil písař': 'kniha', 'Neobvyklí lidé': 'clovek', 'Velké dějiny za humny': 'svet', 'Všelicos': 'hvezda' };
for (const [t, i] of Object.entries(temata)) { assert.equal(ikonaTematu(t), i, t); assert.ok(IKONY[i], i); }
console.log('Ikony témat: OK');

// statistiky ↔ zajímavosti: témata se párují podle ikony, prázdná (ve vybrané větvi) se nenabízejí
const { temataCasti, castTematu } = await import('../../skills/rodokmen/template/web/src/lib/souvisi.js');
const zaj = [{ tema: 'Láska a svatby', polozky: [1] }, { tema: 'Jména', polozky: [2] }, { tema: 'Všelicos', polozky: [3] }];
assert.deepEqual(temataCasti('svatby', zaj), [{ tema: 'Láska a svatby', href: '/zajimavosti/#tema-0' }]);
assert.deepEqual(temataCasti('jmena', zaj, (z) => z === 1), []);
assert.deepEqual([castTematu('Jména'), castTematu('Všelicos')], [{ cast: 'zivoty', kotva: 'jmena' }, null]);
console.log('Souvislosti: OK');
