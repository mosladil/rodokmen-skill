// Test slovníčku starých slov a cvičení (stránka /pismo/, přepisy zápisů). Vymyšlené zápisy.
// Z kořene repozitáře:  node tests/pismo/test_pismo.mjs
import { hesla, heslo, rozdel, zjednodus, cviceni } from '../../skills/rodokmen/template/web/src/lib/pismo.js';
let chyby = 0;
const ma = (nazev, ok, detail = '') => { if (!ok) chyby++; console.log((ok ? 'OK   ' : 'CHYBA ') + nazev + (ok ? '' : '\n    ' + JSON.stringify(detail))); };
const v = (s) => hesla[heslo(s)]?.v ?? null;
ma('starý pravopis se sjednotí', zjednodus('Richtarz') === 'richtar' && zjednodus('ejusdem') === 'eiusdem' && zjednodus('Dczerau') === 'dcerau');
for (const [s, cast] of [['dczerau', 'dcera'], ['Richtarz', 'rychtář'], ['podruha', 'podruh'], ['levans', 'kmotr'], ['Nebosstika', 'zemřelý'], ['Häusler', 'domkář'], ['mortuus', 'zemřelý'],
  ['viduus', 'vdovec'], ['9bris', 'listopad'], ['Swiedkowe', 'svědkové'], ['Cath', 'katol'], ['Catharina', 'Kateřina'], ['Wenceslaus', 'Václav'], ['provisus', 'zaopatřen'], ['Ausnehmer', 'výměnkář'], ['selka', 'selka'], ['casarii', 'domkář'], ['filij', 'syn'], ['obiit', 'zemřel'], ['Wenczl', 'Václav']])
  ma(`${s} → ${cast}`, v(s)?.includes(cast), v(s));
ma('Anny není rok, obyčejná slova zůstanou bez vysvětlení', heslo('Anny') < 0 && heslo('Novák') < 0 && heslo('okno') < 0);
ma('každé heslo má význam, jazyk a platný vzor', hesla.every((h) => h.s && h.v && ['la', 'de', 'cs', 'zk'].includes(h.j) && new RegExp(h.t)));
const zly = hesla.filter((h) => /[wyjA-Z]|cz|rz|(\p{L})\1/u.test(h.t.replace(/\\\w/g, '')));
ma('vzory jsou psané zjednodušeným pravopisem (jinak by nikdy neseděly)', zly.length === 0, zly.map((h) => [h.s, h.t]));
const t = 'Die 5. 9bris baptisatus est Joannes, filius Pauli.\nLevans: N. N.';
ma('rozdělení zachová text', rozdel(t).map((x) => x.text).join('') === t, rozdel(t));
ma('„die“ se vysvětlí v latině, ne v němčině', rozdel(t)[0].h >= 0 && rozdel('die Tochter des Bauers und der Maria').every((x) => x.text !== 'die'));
const r = (key, kind, date, x = {}) => ({ key, kind, date, img: true, cs: 'překlad', boxes: [[0, 0, 1, 1]], orig: 'Die 5. baptisatus est Joannes, filius legitimus Pauli Novák, rustici, et uxoris Annae. Levans Jacobus.', ...x });
const c = cviceni([r('a', 'Z', '1. 1. 1850'), r('b', 'Z', '1. 1. 1851'), r('c', 'N', '1. 1. 1852'), r('d', 'O', '1. 1. 1750'), r('e', 'N', '1. 1. 1650', { img: false }), r('f', 'J', '1. 1. 1950')]);
ma('cvičení: od nejmladších, v jednom století různé události, jen s výřezem', c.map((x) => x.stoleti).join() === '19,19,18' && new Set(c.slice(0, 2).map((x) => x.r.kind)).size === 2, c.map((x) => x.r.key));
ma('příliš úzký proužek se vynechá', cviceni([r('a', 'N', '1850')], { pomer: () => 12 }).length === 0);
if (chyby) process.exit(1);
