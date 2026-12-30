// Test vztahů a stran rodiny (web/src/lib/strana.js). Z kořene repozitáře: node tests/strana/test_strana.mjs
import assert from 'node:assert';
import { readFileSync } from 'node:fs';
const kod = readFileSync(new URL('../../skills/rodokmen/template/web/src/lib/strana.js', import.meta.url), 'utf8')
  .replace(/^import .*data\.js';$/m, "const byK = { 1: { name: 'Eva Nová', slug: 'e' }, 4: { name: 'Jan Nový', slug: 'j' }, 17: { name: 'Marie Malá', slug: 'm' } };");
const s = await import('data:text/javascript,' + encodeURIComponent(kod));
assert.equal(s.vztah(2), 'otec'); assert.equal(s.vztah(5), 'babička'); assert.equal(s.vztah(17), 'praprababička');
assert.equal(s.vztah(34), 'dědeček pradědečka'); assert.equal(s.vztah(68), 'pradědeček pradědečka');
assert.equal(s.vztah(2 ** 8), 'předek pradědečka, o 5 generací starší');
assert.equal(s.strana(68).text, 'Tatínkova strana'); assert.equal(s.strana(68).kdo, 'dědeček Jan Nový'); assert.equal(s.strana(28).q, 7); assert.equal(s.strana(3), null);
assert.equal(s.most(68), 17); assert.equal(s.most(17), null); assert.equal(s.most(64), null);
assert.equal(s.cestaKNam(34).map((x) => x.text).join('>'), '?>praprababička Marie Malá>pradědeček>dědeček Jan>tatínek>Eva');
assert.equal(s.cestaKNam(68).find((x) => x.most).text, 'praprababička Marie Malá');
assert.equal(s.zkratCestu(s.cestaKNam(17 * 8)).map((x) => x.vynechano ?? x.text).join('>'), '?>2>praprababička Marie Malá>pradědeček>dědeček Jan>tatínek>Eva');
const f = (slug, sex, children) => ({ slug, sex, children });
assert.equal(s.druhLinie([f('a', 'M', ['b']), f('b', 'M', ['c']), f('c', 'M', [])]), 'Z otce na syna');
assert.equal(s.druhLinie([f('a', 'M', ['b']), f('b', 'F', ['c']), f('c', 'M', [])]), ''); assert.equal(s.druhLinie([f('a', 'M', []), f('b', 'M', []), f('c', 'M', [])]), '');
assert.equal(s.spolecny([68, 136, 34, 17]), 17); assert.equal(s.spolecny([16, 28]), 1); assert.equal(s.spolecny([1]), null);
console.log('Strana rodiny: OK');
