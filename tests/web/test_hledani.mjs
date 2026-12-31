// Hledání podle názvu a krátké příbuzenství. Spuštění: node tests/web/test_hledani.mjs
import assert from 'node:assert';
const L = new URL('../../skills/rodokmen/template/web/src/lib/', import.meta.url);
const { hledej } = await import(new URL('hledani.js', L)), { zkratVztah } = await import(new URL('vztah.js', L)), { menu, patri, druhStranky } = await import(new URL('menu.js', L));

const seznam = [
  { t: 'lide', n: 'Jan Vzorný', r: '1801–1870', k: 'kovář (1830)', g: 6 },
  { t: 'lide', n: 'Anna Vzorná', r: '1920–1990', k: '', g: 2 },
  { t: 'lide', n: 'Petr Vzorný', r: '* 1925', k: '', g: 2 },
  { t: 'mista', n: 'Vzorov', g: 0 },
  { t: 'pribehy', n: 'Kovář z Lhoty', k: 'o ohni' },
];
const jmena = (q) => hledej(seznam, q).map((x) => x.n);
assert.deepStrictEqual(jmena('vzorny'), ['Petr Vzorný', 'Jan Vzorný', 'Anna Vzorná'], 'bez diakritiky, přesná shoda a bližší generace napřed, pak ženská podoba');
assert.deepStrictEqual(jmena('jan vzo'), ['Jan Vzorný'], 'stačí začátky slov, sedět musí všechna');
assert.deepStrictEqual(jmena('vzorný 1801'), ['Jan Vzorný'], 'hledá se i podle roku');
assert.deepStrictEqual(jmena('kovar'), ['Kovář z Lhoty', 'Jan Vzorný'], 'název má přednost před povoláním');
assert.deepStrictEqual(jmena('192'), ['Anna Vzorná', 'Petr Vzorný']);
assert.deepStrictEqual(jmena('  '), []);

assert.deepStrictEqual(zkratVztah('předek v 9. generaci (praprapraprapraprapradědeček)'), { kratce: 'předek v 9. generaci', cele: 'praprapraprapraprapradědeček' });
assert.deepStrictEqual(zkratVztah('prapradědeček'), { kratce: 'prapradědeček', cele: '' });
assert.deepStrictEqual(zkratVztah(undefined), { kratce: '', cele: '' });

const nazvy = (ma) => menu(ma).flatMap((m) => m.odkazy ?? [m]).map((o) => o.url);
assert(!nazvy({}).some((u) => ['/pribehy/', '/kronika/', '/statistiky/', '/promena/'].includes(u)), 'co web nemá, není v menu');
const vse = nazvy({ pribehy: 1, kronika: 1, osa: 1, statistiky: 1, promena: 1, cesty: 1, novinky: 1 });
assert.strictEqual(new Set(vse).size, vse.length, 'žádná stránka není v menu dvakrát');
const strom = menu({}).flatMap((m) => m.odkazy ?? []).find((o) => o.url === '/strom/');
assert(patri(strom, '/vejir/') && !patri(strom, '/rody/'), 'vějíř patří pod Strom');
assert.strictEqual(druhStranky('/zdroj/x/'), 'zapisy'); assert.strictEqual(druhStranky('/denik/'), null);
assert(!nazvy({}).includes('/zadosti/') && nazvy({ zadosti: 1 }).includes('/zadosti/'), 'žádosti jsou přímo v menu, když nějaké jsou');
const { nahledVejire } = await import(new URL('vejir-nahled.js', L));
const nahled = nahledVejire('<svg viewBox="0 0 900 900"><defs><path id="p" d="M0,0 L9,9"/></defs><circle cx="100" cy="100" r="50" fill="#333"/><path d="M200.0,100.0 A9,9 0 0 1 100.0,300.0 Z" fill="red"/><text>Jméno</text><g class="fan-links"><a href="/osoba/x/"><title>Jméno</title><path d="M0,0 Z"/></a></g></svg>');
assert(nahled.includes('viewBox="30 30 190 290"') && nahled.includes('red') && nahled.includes('<text>Jméno') && !nahled.includes('href'), 'náhled vějíře: se jmény, oříznutý, bez odkazů');
const { nazevDvema } = await import(new URL('znak.js', L));
assert.deepStrictEqual(nazevDvema('Rodokmen Novákových a Vzorných'), ['Rodokmen', 'Novákových a\u00a0Vzorných']);
assert.deepStrictEqual(nazevDvema('Naše rodina'), ['', 'Naše rodina']);
const { platiNalez } = await import(new URL('hledani.js', L));
assert(platiNalez('Mlynáři mlýn', 'mlynář') && platiNalez('Lhotě', 'Lhota') && platiNalez('Jan', 'jan novák') && platiNalez('Evy', 'eva') && !platiNalez('tu', 'Turkyně'));
// z výsledku na místo výskytu: podle okolí, ne na první stejné slovo
const { kotvaNalezu, najdiNalez } = await import(new URL('nalez.js', L));
const { slova } = await import(new URL('hledani.js', L));
const stranka = slova('Eva z Lhoty. Kovář Petr měl dceru. Maminka Eva přišla na svět v zimě. U Evy v Lhotě.');
const kotva = kotvaNalezu([{ text: 'měl dceru. Maminka ' }, { text: 'Eva', nalez: true }, { text: ' přišla na svět' }], 'eva');
assert(kotva.startsWith('#najdi='));
const n = najdiNalez(kotva, stranka);
assert.deepStrictEqual([n.poradi, n.vse], [[8, 0], [0, 8]]);
assert.deepStrictEqual(najdiNalez(kotvaNalezu([{ text: 'Lhoty', nalez: true }], 'lhota'), stranka).vse, [2, 17], 'zvýrazní se i jiné pády');
assert.strictEqual(najdiNalez('#tema-2', stranka), null);
assert.strictEqual(kotvaNalezu([{ text: 'bez nálezu' }], 'x'), '');
console.log('hledání: vše prošlo');
