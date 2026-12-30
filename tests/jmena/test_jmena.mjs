// node tests/jmena/test_jmena.mjs – křestní jména, sjednocení podob, skupiny statistik
import assert from 'node:assert/strict';
import { krestniJmena as k, zakladJmena as z } from '../../skills/rodokmen/template/web/src/lib/jmena.js';
import { sklon, rozsah, ROZDILY } from '../../skills/rodokmen/template/web/src/lib/pocty.js';

const pripady = {
  'Jan Novák': ['Jan'], 'Jan Novák starší': ['Jan'], 'Jan Novák mladší': ['Jan'], 'Jan Novák nejstarší': ['Jan'], 'Jan Novák st.': ['Jan'], 'Jan Novák ml': ['Jan'],
  'Marie Anna Nováková': ['Marie', 'Anna'], 'Dorota': ['Dorota'], 'Eva Nováková (?)': ['Eva'], 'Jan Novák (Dvořák)': ['Jan'], 'Jan Novák starší (?)': ['Jan'],
  'Jan Novák zvaný Kovář': ['Jan'], 'Marie Anna Nováková zvaná Kovářka': ['Marie', 'Anna'], 'Jan Novák starší zvaný Kovář': ['Jan'], 'Marie Nováková roz. Malá': ['Marie'], 'Jan Novák jinak Kovář': ['Jan'], 'Zvan Novák': ['Zvan'],
  'N. Novák': [], 'NN Novák': [], 'N.': [], '? Novák': [], 'Markéta / Mariana': ['Markéta', 'Mariana'], 'otec neuveden': [], '': [], 'Ota Novák': ['Ota'],
  'Uršula von Lhota': ['Uršula'], 'Johann Georg Müller von Lhota': ['Johann', 'Georg'], 'Kateřina, vdova Nováková': ['Kateřina'], 'Kateřina, manželka Jana Nováka': ['Kateřina'],
  'Jan Novák, také Kovář': ['Jan'], 'Marie Nováková vdova Malá': ['Marie'], 'Jan Novák, jinak Kovář': ['Jan'], 'Jan Dejmal': ['Jan'], 'Anna Synková': ['Anna'], 'Anna Marie, žena Jana': ['Anna'],
  'Jan Novák z Lhoty': ['Jan'], 'Anna Nováková ze Lhoty u Hor': ['Anna'], 'Jan Zelený': ['Jan'], 'Anna Marie (rodné příjmení neznámé)': ['Anna', 'Marie'],
};
for (const [jmeno, ma] of Object.entries(pripady)) assert.deepEqual(k(jmeno), ma, jmeno);
assert.equal(z('Lidmila'), 'Ludmila'); assert.equal(z('Jiřík'), 'Jiří'); assert.equal(z('Johann'), 'Johann'); assert.equal(z('Mařena'), 'Mařena'); assert.equal(z(undefined), undefined);

assert.deepEqual([1, 2, 4, 5, 12].map((n) => sklon(n, 'dítě', 'děti', 'dětí')), ['dítě', 'děti', 'děti', 'dětí', 'dětí']);
assert.deepEqual(rozsah([16, 30], 15, 30, 5), [15, 20, 25, 30]);
assert.deepEqual(rozsah([14, 62], 15, 55, 5), [10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60]);
for (let g = -40; g <= 60; g++) assert.equal(ROZDILY.filter(([, od, po]) => g >= od && g <= po).length, 1, `rozdíl ${g}`);
console.log('ok');
