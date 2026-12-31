// Veřejný život z faktů (lib/verejny.js), vymyšlená data. Spuštění: node tests/osoba/test_verejny.mjs
import assert from 'node:assert';
const { verejnyZivot: v } = await import('../../skills/rodokmen/template/web/src/lib/verejny.js');
assert.deepEqual(v(['povolání: rychtář v Dolní Lhotě (1761–1762, 1771)']), ['Rychtář v Dolní Lhotě (1761–1762, 1771)']);
assert.deepEqual(v(['jako rychtář mezi roky 1811 a 1829', '1815 rychtář']), ['Rychtář (1811–1829)']);
assert.deepEqual(v(['rychtář (1701, 1705, 1711, 1719)']), ['Rychtář (mezi 1701 a 1719)']);
assert.deepEqual(v(['rychtář a chalupník ve Lhotě čp. 3 (1786), pak výměnkář (1804)']), ['Rychtář ve Lhotě (1786)']);
assert.deepEqual(v(['1652 nejspíš rychtář ve Lhotě']), ['Nejspíš rychtář ve Lhotě (1652)']);
assert.deepEqual(v(['povolání: rychtář ve Lhotě (zápis 1696)'], 'M', '† 1695'), ['Rychtář ve Lhotě'], 'zápis po smrti');
assert.deepEqual(v(['svědci Jan Nový, rychtář, a Petr Malý', 'kmotr rychtář Jan Nový', '1722 křest: na rukou ho držel rychtář Jan Nový', '× 1720 Lhota, Eva, dcera; svědek rychtář']), [], 'cizí úřad');
assert.deepEqual(v(['rychtář ve Lhotě'], 'F'), []);
assert.deepEqual(v(['veřejný život: starosta Lhoty (1924); člen agrární strany (1922–1938)', 'starosta (1924)']), ['Starosta Lhoty (1924)', 'Člen agrární strany (1922–1938)']);
console.log('Veřejný život: OK');
