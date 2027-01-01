// Společné úpravy textu (lib/texty.js) a odkazy v textech (lib/md.js). Spuštění: node tests/web/test_texty.mjs
import assert from 'node:assert/strict';
const lib = new URL('../../skills/rodokmen/template/web/src/lib/', import.meta.url);
const { velke, esc, bezpecnaAdresa } = await import(new URL('texty.js', lib));
const { mdHtml } = await import(new URL('md.js', lib));
const { pocet } = await import(new URL('pocty.js', lib));
const { vzdalenost } = await import(new URL('cesta.js', lib));

assert.deepEqual(['čeledín', 'řezník a Syn', ''].map(velke), ['Čeledín', 'Řezník a Syn', '']);
assert.equal(esc('<a href="x">O\'Hara & syn</a>'), '&#60;a href=&#34;x&#34;&#62;O&#39;Hara &#38; syn&#60;/a&#62;');
assert.equal(esc(null), '');
assert.deepEqual([1, 3, 5].map((n) => pocet(n, 'rod', 'rody', 'rodů')), ['1 rod', '3 rody', '5 rodů']);
assert.equal(Math.round(vzdalenost({ lat: 50, lon: 15 }, { lat: 51, lon: 15 })), 111);

for (const u of ['https://example.org/a?b=1', 'http://example.org', 'mailto:a@example.org', '/osoba/jan/', '#zdroje', '/']) assert(bezpecnaAdresa(u), u);
for (const u of ['javascript:alert(1)', 'JavaScript:alert(1)', 'data:text/html,x', '//example.org', '/\\example.org']) assert(!bezpecnaAdresa(u), u);
assert.equal(mdHtml('Viz [zápis](/zdroj/a/) a **tučně**.'), '<p>Viz <a href="/zdroj/a/">zápis</a> a <strong>tučně</strong>.</p>');
assert.equal(mdHtml('[web](https://example.org/?a=1&b=2)'), '<p><a href="https://example.org/?a=1&amp;b=2">web</a></p>');
assert.equal(mdHtml('[x](javascript:alert`1`)'), '<p>x</p>', 'z nebezpečného odkazu zůstane jen text');
assert(!mdHtml('[x](/a"onmouseover="b)').includes('"onmouseover="'), 'uvozovka nesmí ukončit atribut');
console.log('Texty a odkazy: OK');
