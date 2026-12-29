// Odkazy do externích map: node tests/web/test_externi_mapa.mjs
import assert from 'node:assert/strict';
import { externiMapy, externiMapyHtml, vyletPoStopach } from '../../skills/rodokmen/template/web/src/lib/externi-mapa.js';

const [google, mapy, cesta] = externiMapy(50.0755381, 14.4378005).map(([, url]) => new URL(url));
assert.equal(google.searchParams.get('query'), '50.07554,14.43780');
assert.equal(mapy.searchParams.get('center'), '14.43780,50.07554');   // Mapy.com: délka první
assert.equal(cesta.searchParams.get('destination'), '50.07554,14.43780');
assert.ok([google, cesta].every((u) => u.searchParams.get('api') === '1'));
const html = externiMapyHtml('"><img>', 14);
assert.ok(!html.includes('<img'));
assert.equal((html.match(/rel="noopener noreferrer"/g) ?? []).length, 3);

// výlet po stopách: pořadí podle života, každé místo jednou, daleká místa vynechaná
const M = { Holice: [50.066, 15.986], Hradec: [50.21, 15.83], Chlum: [50.3, 15.7], Ostretin: [50.05, 16.03], Boston: [42.36, -71.06], Brno: [49.2, 16.6] };
const pin = (t, name, text = '') => ({ t, name, lat: M[name][0], lon: M[name][1], text });
const jmena = (v) => v?.mista.map((m) => m.name);
const v = vyletPoStopach([pin('grave', 'Ostretin'), pin('death', 'Holice'), pin('home', 'Chlum', 'kovář v Chlumu (1870)'), pin('home', 'Hradec', '1860 učeň v Hradci'), pin('birth', 'Holice')]);
assert.deepEqual(jmena(v), ['Holice', 'Hradec', 'Chlum', 'Ostretin']);
const gm = new URL(v.odkazy[0][1]), mc = new URL(v.odkazy[1][1]);
assert.equal(gm.searchParams.get('origin'), '50.06600,15.98600');
assert.equal(gm.searchParams.get('waypoints'), '50.21000,15.83000|50.30000,15.70000');
assert.equal(gm.searchParams.get('destination'), '50.05000,16.03000');
assert.equal(mc.searchParams.get('start'), '15.98600,50.06600');
assert.equal(mc.searchParams.get('waypoints'), '15.83000,50.21000;15.70000,50.30000');
assert.deepEqual(v.odkazy.map(([p]) => p), ['Google Maps', 'Mapy.com autem', 'na kole']);
const zaOcean = vyletPoStopach([pin('birth', 'Boston'), pin('home', 'Holice', '1900 Holice'), pin('death', 'Hradec')]);
assert.deepEqual([jmena(zaOcean), zaOcean.vynechano.map((m) => m.name)], [['Holice', 'Hradec'], ['Boston']]);
assert.equal(vyletPoStopach([pin('birth', 'Holice'), pin('death', 'Boston')]), null);
assert.equal(vyletPoStopach([pin('birth', 'Holice'), pin('death', 'Holice')]), null);
assert.ok(vyletPoStopach([pin('birth', 'Holice'), pin('death', 'Ostretin')]).odkazy.some(([p]) => p === 'pěšky'));
assert.ok(!vyletPoStopach([pin('birth', 'Holice'), pin('death', 'Brno')]).odkazy.some(([p]) => p === 'na kole'));
console.log('OK');
