// node tests/web/test_vety.mjs – začátek poznámky po celých větách a nadpisy Statistik (vymyšlené texty)
import assert from 'node:assert/strict';
import { zacatek } from '../../skills/rodokmen/template/web/src/lib/vety.js';
import { nadpisZustal, zDeseti, nejcastejsiZmeny } from '../../skills/rodokmen/template/web/src/lib/pocty.js';
assert.equal(zacatek('Matka podle křtu Jana 1739. Jméno chybí.', 30), 'Matka podle křtu Jana 1739.');
assert.equal(zacatek('Svatba 3. 5. 1740 v čp. 12 u P. Nováka je nejistá. Další věta.', 20), 'Svatba 3. 5. 1740 v čp. 12 u P. Nováka je nejistá.');
assert.equal(zacatek('První. Druhá věta. Třetí věta je delší.', 20), 'První. Druhá věta.');
assert.equal(zacatek('Krátká.', 20) + zacatek(undefined) + zacatek(''), 'Krátká.');
assert.deepEqual([nadpisZustal(.64, .43), nadpisZustal(.5, .55), nadpisZustal(.3, .5)], ['V rodné obci zůstávali spíš muži', 'Kdo zůstal v rodné obci', 'V rodné obci zůstávaly spíš ženy']);
assert.equal(zDeseti(83, 118), '7 z 10');
const zm = (...n) => n.map((x) => ({ who: Array(x).fill('a') }));
assert.deepEqual([[3, 2, 1], [5, 2, 2, 2, 2], [2, 2, 2, 2, 2], [4, 3, 2, 2]].map((n) => nejcastejsiZmeny(zm(...n)).length), [2, 1, 0, 4]);
console.log('Věty: OK');
