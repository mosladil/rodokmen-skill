// Pořadí příběhů a přechod mezi nimi. Spuštění: node tests/pribehy/test_poradi.mjs
import assert from 'node:assert/strict';
import { rokPribehu, seradPribehy, sousedi, poStoletich, kotvaPribehu, pocetPribehu, rodovePribehy } from '../../skills/rodokmen/template/web/src/lib/poradi-pribehu.js';

assert.deepEqual([rokPribehu('1757–1795'), rokPribehu(1900), rokPribehu('asi 1649'), rokPribehu('dávno'), rokPribehu(undefined)], [1757, 1900, 1649, null, null]);

// karty rodů: jen prarodiče, kteří mají rod; text z nastavení, jinak perex příběhu, jinak popis rodu
const rody = { 8: { k: 8, desc: 'kováři' }, 9: { k: 9, desc: 'sedláci' }, 10: { k: 10, desc: 'rolníci' }, 14: { k: 14, desc: 'truhláři' } };
assert.deepEqual(rodovePribehy(rody, { 8: { lead: 'perex' }, 10: { lead: 'jiný' }, 9: {} }, { 10: 'věta' }).map((x) => [x.q, x.l.k, !!x.s, x.text]),
  [[4, 8, true, 'perex'], [5, 10, true, 'věta'], [7, 14, false, 'truhláři']]);
assert.deepEqual(rodovePribehy({}, {}), []);

const p = (slug, doba) => ({ href: `/pribehy/${slug}/`, title: slug, doba });
const jmena = (x) => x.poradi.map((s) => s.title).join(' ');

// bez doby zůstává pořadí z nastavení, opakovaný příběh je jednou
const bez = seradPribehy([p('b'), p('a'), p('b')]);
assert.equal(bez.podleDoby, false);
assert.equal(jmena(bez), 'b a');

// s dobou podle ní, stejný rok a příběhy bez doby drží pořadí
const s = seradPribehy([p('x'), p('novy', '1900–1908'), p('stary', 1649), p('stejny', '1649–1948'), p('y')]);
assert.equal(s.podleDoby, true);
assert.equal(jmena(s), 'stary stejny novy x y');
// století, které má jeden nebo dva příběhy, se spojí s dalším, poslední s předchozím; příběhy bez doby zvlášť
const oddily = (...pocty) => poStoletich(seradPribehy(pocty.flatMap(([rok, n]) => Array.from({ length: n }, (_, i) => p(`${rok}-${i}`, rok)))).poradi).map(([n, l]) => [n, l.length]);
assert.deepEqual(poStoletich(s.poradi).map(([n, l]) => [n, l.length]), [['Od roku 1600', 3], ['Další příběhy', 2]]);
assert.deepEqual(oddily([1500, 1], [1600, 14], [1700, 12], [1900, 3], [2000, 1]), [['Do roku 1700', 15], ['Od roku 1700', 12], ['Od roku 1900', 4]]);
assert.deepEqual(oddily([1500, 3], [1600, 1], [1700, 1], [1800, 5]), [['Od roku 1500', 3], ['Od roku 1600', 7]]);
assert.deepEqual(oddily([1700, 1]), [['Od roku 1700', 1]]);

// krajní příběhy mají jen jednoho souseda, neznámý žádného
assert.deepEqual([sousedi(s.poradi, '/pribehy/stary/')].map((n) => [n.cislo, n.celkem, n.pred, n.dalsi.title]), [[1, 5, undefined, 'stejny']]);
assert.equal(sousedi(s.poradi, '/pribehy/y/').dalsi, undefined);
assert.equal(sousedi(s.poradi, '/pribehy/neni/'), null);

assert.equal(kotvaPribehu('/pribehy/zlaty-gryf/'), 'p-zlaty-gryf');
assert.deepEqual([1, 3, 5, 21].map(pocetPribehu), ['1 příběh', '3 příběhy', '5 příběhů', '21 příběhů']);
console.log('Pořadí příběhů: OK');
