// Odkazy do externích map: node tests/web/test_externi_mapa.mjs
import assert from 'node:assert/strict';
import { externiMapy, externiMapyHtml } from '../../skills/rodokmen/template/web/src/lib/externi-mapa.js';

const [google, mapy, cesta] = externiMapy(50.0755381, 14.4378005).map(([, url]) => new URL(url));
assert.equal(google.searchParams.get('query'), '50.07554,14.43780');
assert.equal(mapy.searchParams.get('center'), '14.43780,50.07554');   // Mapy.com: délka první
assert.equal(cesta.searchParams.get('destination'), '50.07554,14.43780');
assert.ok([google, cesta].every((u) => u.searchParams.get('api') === '1'));
const html = externiMapyHtml('"><img>', 14);
assert.ok(!html.includes('<img'));
assert.equal((html.match(/rel="noopener noreferrer"/g) ?? []).length, 3);
console.log('OK');
