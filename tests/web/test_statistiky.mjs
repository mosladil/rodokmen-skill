// node tests/web/test_statistiky.mjs – nadpisy stránky Statistiky, které se skládají z dat
import assert from 'node:assert/strict';
import { kdySeBrali, kratce } from '../../skills/rodokmen/template/web/src/lib/pocty.js';
const m = (i, v = 5) => Array.from({ length: 12 }, (_, j) => (j === i ? v : 1));
assert.equal(kdySeBrali(m(10), [1, 9, 0, 0, 0, 0, 3]), 'Nejvíc svateb bylo v listopadu a v úterý');
assert.equal(kdySeBrali(m(1), [2, 2, 0, 0, 0, 0, 0]), 'Nejvíc svateb bylo v únoru');   // shoda dnů: den se nevybírá
assert.equal(kdySeBrali(Array(12).fill(1), Array(7).fill(1)), 'Kdy se brali');
assert.deepEqual(['Sedláci, rolníci, statkáři', 'Kováři a kovodělci', 'Doprava (formani)'].map(kratce), ['sedláci', 'kováři', 'doprava']);
console.log('Statistiky: OK');

// ikona tématu zajímavostí: podle prvního známého slova, neznámé téma má hvězdu
const { ikonaTematu, IKONY } = await import('../../skills/rodokmen/template/web/src/lib/ikony.js');
const temata = { 'Vzorce v rodině': 'generace', 'Osudy, které se opakovaly': 'opakovani', 'Láska a svatby': 'prsteny', 'Neštěstí a nemoci': 'blesk', 'Nemoci a války': 'lahvicka',
  'Domy a řemesla': 'dum', 'Jména': 'pero', 'Úřad, soud a víra': 'listina', 'Co prozradil písař': 'kniha', 'Neobvyklí lidé': 'clovek', 'Velké dějiny za humny': 'svet', 'Všelicos': 'hvezda' };
for (const [t, i] of Object.entries(temata)) { assert.equal(ikonaTematu(t), i, t); assert.ok(IKONY[i], i); }
console.log('Ikony témat: OK');
