// Test panelu „Doba, ve které žil“ na stránce osoby: výběr doby, věk, kresba postavy, texty dob (vymyšlené osoby).
// Z kořene repozitáře:  node tests/osoba/test_doba.mjs
import fs from 'node:fs';
import { dobyZivota, vekText, udalostiZivota, nejhlubsiLinie } from '../../skills/rodokmen/template/web/src/lib/doba-osoby.js';
import { postava, krojRoku, nacini, KROJE } from '../../skills/rodokmen/template/web/src/lib/postava.js';

let chyby = 0;
const ma = (nazev, ok, detail = '') => { if (!ok) chyby++; console.log((ok ? 'OK   ' : 'CHYBA ') + nazev + (ok ? '' : '\n    ' + JSON.stringify(detail))); };
const doby = JSON.parse(fs.readFileSync(new URL('../../skills/rodokmen/template/web/src/lib/doby.json', import.meta.url), 'utf8'));
const eras = doby.epochy.map((e) => { const [a, b] = e.roky.split('–').map(Number); return { id: e.id, a, b }; });
const z = (b, d, bq = 'exact', dq = 'exact') => dobyZivota({ b, d, bq, dq }, eras);

// výběr doby
let x = z(1755, 1820);
ma('hlavní doba podle dospělých let, ne podle narození', x.hlavni.id === 'josefinsko', x);
ma('ostatní doby života', x.ostatni.map((o) => o.era.id).join() === 'tereziansko,predbrezen', x.ostatni);
ma('věk v hlavní a dřívější době', vekText(x.vek) === 'od 26 do 60 let' && vekText(x.ostatni[0].vek) === 'do 25 let', x);
ma('rok kresby leží v hlavní době', x.rok >= 1781 && x.rok <= 1815, x.rok);
x = z(1714, 1755, 'exact', 'po');
ma('„po 1755“: věk nemá konec, doložené doby zůstanou', x.hlavni.id === 'tereziansko' && vekText(x.vek) === 'od 28 let' && x.ostatni[0].era.id === 'baroko' && vekText(x.ostatni[0].vek) === 'do 27 let', x);
x = z(1720, 1775, 'exact', 'est');
ma('odhadnuté úmrtí: pozdější doby se netvrdí', x.hlavni.id === 'tereziansko' && x.ostatni.every((o) => o.era.a < 1742) && vekText(x.vek) === 'od 22 let', x);
x = z(1686, 1753, 'est');
ma('odhadnuté narození: bez věku a s poznámkou', x.odhad && x.vek === null && vekText(x.vek) === '', x);
ma('„asi“ u přibližného narození', vekText(z(1700, 1760, 'approx').vek).startsWith('asi '));
ma('dítě a chybějící roky nespadnou', z(1800, 1803)?.hlavni.id === 'josefinsko' && dobyZivota(null, eras) === null && z(1200, 1250) === null);

// události za života
const ud = JSON.parse(fs.readFileSync(new URL('../../skills/rodokmen/template/web/src/lib/udalosti.json', import.meta.url), 'utf8')).udalosti;
let u = udalostiZivota({ od: 1743, do: 1824, narozeni: { rok: 1743, asi: false } }, ud);
ma('události: nejvýš šest, chronologicky, s věkem', u.length === 6 && u.every((y, i) => !i || u[i - 1].rok <= y.rok) && u.find((y) => y.rok === 1771).vek === 28, u);
ma('události: jen do posledního doloženého roku a ne z prvních let života', udalostiZivota({ od: 1743, do: 1776, narozeni: { rok: 1743 } }, ud).every((y) => y.rok <= 1776) && udalostiZivota({ od: 1738, do: 1745, narozeni: { rok: 1738 } }, ud).length === 0);
ma('události: neznámé narození = bez věku', udalostiZivota({ od: 1770, do: 1775, narozeni: null }, ud).every((y) => y.vek === null));
const mist = [...ud, { rok: 1760, text: 'Vyhořela náves', obce: ['Lhota'] }];
ma('místní událost jen u lidí z obce', udalostiZivota({ od: 1740, do: 1790, narozeni: null, obce: ['Lhota'] }, mist).some((y) => y.mistni) && !udalostiZivota({ od: 1740, do: 1790, narozeni: null, obce: ['Ves'] }, mist).some((y) => y.mistni));
const lide = { a: { path: ['a'] }, b: { path: ['b', 'a'] }, c: { path: ['c', 'b', 'a'] }, d: { path: ['d', 'a'] } };
const nar = { a: 1980, b: 1950, c: 1920, d: 1900 };
ma('nejhlubší linie celku i přes daného předka', nejhlubsiLinie(lide, (s) => nar[s]).join() === 'd,a' && nejhlubsiLinie(lide, (s) => nar[s], 'b').join() === 'c,b,a');

ma('linie jen přes doložené články', nejhlubsiLinie(lide, (s) => nar[s], null, (s) => s !== 'd').join() === 'c,b,a');

// texty dob
ma('doby na sebe navazují a jdou po sobě', eras.every((e, i) => !i || (e.a >= eras[i - 1].b && e.a - eras[i - 1].b <= 1)), eras);
ma('každá doba má „jak se žilo“', doby.epochy.every((e) => Object.keys(e.jak_se_zilo ?? {}).length === 4 && Object.values(e.jak_se_zilo).every((t) => t.length > 30)));

// kresba
ma('kroj podle roku', krojRoku(1600) === 'k1' && krojRoku(1742) === 'k3' && krojRoku(1945) === 'k6' && krojRoku(2000) === 'k7');
ma('předmět jen podle doloženého povolání', nacini(['kovář']) === 'kladivo' && nacini(['mlynářka']) === 'pytel' && nacini(['selka']) === 'hrabe' && nacini([]) === null && nacini(['voják']) === null);
const svg = [];
for (const [od] of KROJE) for (const sex of ['M', 'F']) for (const pov of [[], ['sedlák'], ['kovář'], ['tesař'], ['šafář'], ['mlynář'], ['písař']]) svg.push(postava({ rok: od + 1, sex, seed: 'jan-novy', povolani: pov }));
ma('kresby jsou úplné SVG bez děr', svg.every((s) => s.startsWith('<svg') && s.endsWith('</svg>') && !/undefined|NaN/.test(s) && (s.match(/<g/g).length === s.match(/<\/g>/g).length)));
ma('muž a žena se liší, stejná osoba je vždy stejná', svg[0] !== svg[7] && postava({ rok: 1700, sex: 'M', seed: 'a' }) === postava({ rok: 1700, sex: 'M', seed: 'a' }));

console.log(chyby ? `\n${chyby} chyb` : '\nVše v pořádku');
process.exit(chyby ? 1 : 0);
