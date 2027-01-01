// node tests/osoba/test_puvod.mjs – dítě svobodné matky a dítě narozené po smrti otce, vymyšlená data
import assert from 'node:assert/strict';
import { puvodDitete, puvodVeta } from '../../skills/rodokmen/template/web/src/lib/puvod-ditete.js';
const matka = { name: 'Anna Malá' }, otec = { name: 'Petr Veselý', facts: ['† 1. 3. 1820 Lhota'] };
const M = (facts, x = {}) => ({ name: 'Jan Malý', sex: 'M', facts, ...x }), stav = (p, o, m = matka) => puvodDitete(p, o, m)?.otec;
assert.deepEqual(puvodDitete(M(['* 1. 2. 1840 Lhota, nemanželský']), null, matka), { druh: 'svobodna', otec: 'neuveden', poMatce: true });
assert.equal(stav(M(['nemanželský syn Anny Malé']), otec), 'pozdeji');
assert.equal(stav(M(['* 1840 Lhota, jako nemanželský syn Anny Malé; otec se k němu přihlásil']), otec), 'prihlasil');
assert.equal(stav(M(['* 1840 Lhota', 'narozen před svatbou rodičů, legitimován 1845'], { name: 'Jan Veselý' }), otec), 'svatba');
assert.equal(stav(M([], { note: 'Nemanželský syn Anny Malé, otec v zápisech není.' })), 'neuveden');
assert.equal(stav(M([], { fatherUnknown: true })), 'neuveden');
assert.equal(puvodDitete(M(['* 1840', 'nemanželský'], { name: 'Jan Veselý' }), otec, matka).poMatce, false);
// vlastní dítě osoby, manželský původ v latině a cizí poznámka se nepočítají
for (const f of ['1862 se jí narodil nemanželský syn Karel', 'nemanželský syn Karel 1862', 'v zápisech psána „filia legitima“', 'kmotra nemanželského Karla'])
  assert.equal(puvodDitete({ name: 'Eva Malá', sex: 'F', facts: ['* 1840 Lhota', f] }, otec, matka), null, f);
assert.equal(puvodDitete(M(['* 1840'], { note: 'Jeho sestra měla dítě. Jiný Jan byl nemanželský syn Evy.' }), otec, matka), null);
// pohrobek podle slova i podle dat
assert.equal(puvodDitete(M(['* 5. 6. 1820 Lhota']), otec, matka).druh, 'pohrobek');
assert.equal(puvodDitete(M(['* 5. 6. 1821 Lhota']), otec, matka), null);
assert.equal(puvodDitete(M(['* 1820 Lhota, pohrobek']), null, matka).druh, 'pohrobek');
assert.equal(puvodVeta({ druh: 'svobodna', otec: 'prihlasil' }, 'F'), 'Narodila se před svatbou rodičů, otec se k ní přihlásil');
assert.equal(puvodVeta({ druh: 'pohrobek' }, 'M'), 'Narodil se po smrti otce');
assert.equal(puvodVeta({ druh: 'svobodna', otec: 'neuveden' }, 'M') + puvodVeta(null, 'M'), '');
console.log('Původ dítěte: OK');
