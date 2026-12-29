// Co se samo vybere na úvodní stránku. Spuštění: node tests/uvod/test_uvod.mjs
import assert from 'node:assert/strict';
import { vyber, rokNarozeni, nejstarsiPredci, oddily, kolemDomova } from '../../skills/rodokmen/template/web/src/lib/uvod.js';

const s = [...'abcdefghij'];
assert.equal(vyber(s, 4, 0).length, 4);
assert.deepEqual(vyber(s, 3, 0, ['j', 'b']), ['a', 'b', 'j']);          // pevné mají přednost, pořadí seznamu zůstává
assert.deepEqual(vyber(['a', 'b'], 4, 7), ['a', 'b']);
assert.deepEqual(vyber([], 4, 7), []);
const videno = new Set();
for (let d = 0; d < 6; d++) vyber(s, 4, d).forEach((x) => videno.add(x));
assert.equal(videno.size, 10);                                           // za pár dní se vystřídají všechny

assert.deepEqual(['~1590 – 1679', '* asi 1611', '1665', '≈1613–1685', '† 1668', '? – 1668', 'doložen 1651', undefined].map(rokNarozeni),
  [1590, 1611, 1665, 1613, null, null, null, null]);
const lide = [{ slug: 'x', st: 'doc', y: '1700' }, { slug: 'y', st: 'prob', y: 'asi 1650' }, { slug: 'z', st: 'doc', y: '† 1600' }];
assert.deepEqual([nejstarsiPredci(lide).znamy.slug, nejstarsiPredci(lide).dolozeny.slug], ['y', 'x']);
assert.deepEqual(nejstarsiPredci([]), { znamy: null, dolozeny: null });

const o = oddily('# Vše\n<!-- ## skryté -->\n## První\n![foto](/a.jpg)\n\nKovář [Jan](/osoba/jan/) **kul**.\n\nDruhý odstavec.\n## Druhá\nVíc v [příběhu](/pribehy/mlyn/).\n## Prázdná\n');
assert.deepEqual(o, [{ nadpis: 'První', text: 'Kovář Jan kul.', pribeh: false }, { nadpis: 'Druhá', text: 'Víc v příběhu.', pribeh: true }]);

const m = (name, lat, lon) => ({ name, lat, lon });
const r = kolemDomova([m('Holice', 50.07, 15.99), m('Luže', 49.89, 16.03), m('Plzeň', 49.75, 13.38), m('New York', 40.7, -74)]);
assert.deepEqual(r.daleko.map((p) => p.name), ['New York']);
assert.deepEqual(kolemDomova([]), { blizko: [], daleko: [] });
console.log('Úvodní stránka: OK');
