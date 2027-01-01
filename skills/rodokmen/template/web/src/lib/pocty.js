// Pomůcky pro statistiky: skloňování počtu a skupiny grafů, ze kterých žádná hodnota nevypadne.

/** Tvar podle počtu: sklon(2, 'dítě', 'děti', 'dětí') → „děti“. */
export const sklon = (n, jeden, dva, pet) => (n === 1 ? jeden : n >= 2 && n <= 4 ? dva : pet);

/** Počet i s tvarem: pocet(2, 'dítě', 'děti', 'dětí') → „2 děti“. */
export const pocet = (n, ...tvary) => `${n} ${sklon(n, ...tvary)}`;

/** Hranice sloupců po `step`, rozšířené tak, aby se do nich vešly všechny hodnoty. */
export function rozsah(hodnoty, from, to, step) {
  const lo = Math.min(from, ...hodnoty.map((v) => Math.floor(v / step) * step));
  const hi = Math.max(to, ...hodnoty.map((v) => (Math.floor(v / step) + 1) * step));
  return Array.from({ length: Math.round((hi - lo) / step) }, (_, i) => lo + i * step);
}

/** Skupiny věkového rozdílu manželů (kladný = muž starší): [popisek, od, do] včetně krajů. */
export const ROZDILY = [
  ['žena starší o 11 a víc let', -Infinity, -11], ['žena starší o 6–10 let', -10, -6], ['žena starší o 1–5 let', -5, -1], ['narozeni ve stejném roce', 0, 0],
  ['muž starší o 1–5 let', 1, 5], ['muž starší o 6–10 let', 6, 10], ['muž starší o 11–15 let', 11, 15], ['muž starší o 16 a víc let', 16, Infinity],
];

const MESICE_V = ['v lednu', 'v únoru', 'v březnu', 'v dubnu', 'v květnu', 'v červnu', 'v červenci', 'v srpnu', 'v září', 'v říjnu', 'v listopadu', 'v prosinci'];
const DNY_V = ['v pondělí', 'v úterý', 've středu', 've čtvrtek', 'v pátek', 'v sobotu', 'v neděli'];
const nej = (a) => a.map((v, i) => i).filter((i) => a[i] === Math.max(...a));

/** Nadpis o svatbách: „Nejvíc svateb bylo v listopadu a v úterý“. Při shodě víc dnů nebo měsíců se nic nevybírá. */
export function kdySeBrali(mesice, dny) {
  const m = nej(mesice), d = nej(dny);
  const co = [m.length === 1 && MESICE_V[m[0]], d.length === 1 && DNY_V[d[0]]].filter(Boolean);
  return co.length ? `Nejvíc svateb bylo ${co.join(' a ')}` : 'Kdy se brali';
}

/** Nadpis o úmrtích: porovná leden až duben s červnem až zářím, tedy čtyři měsíce proti čtyřem. */
export function kdyUmirali(mesice) {
  const s = (a, b) => mesice.slice(a, b).reduce((x, y) => x + y, 0), zima = s(0, 4), leto = s(5, 9), vic = Math.max(zima, leto), min = Math.min(zima, leto);
  return { zima, leto, nadpis: vic < min * 1.25 ? 'Umíralo se po celý rok podobně' : zima > leto ? 'Nejvíc se umíralo od ledna do dubna' : 'Nejvíc se umíralo od června do září' };
}

/** První slovo názvu skupiny do věty: „Sedláci, rolníci, statkáři“ → „sedláci“. */
export const kratce = (nazev) => nazev.split(/,|\(| a /)[0].trim().toLowerCase();

/** Nadpis o povoláních; sběrná skupina „Ostatní …“ do něj nepatří a stejně početné skupiny nemají pořadí. */
export function nadpisPovolani(rows) {
  const [a, b] = rows.filter((r) => !/^ostatní/i.test(r.name));
  if (!a) return 'Čím se živili';
  return `Nejčastěji to byli ${kratce(a.name)}${b ? `${b.people.length === a.people.length ? ' a' : ', pak'} ${kratce(b.name)}` : ''}`;
}

/** Nejčastější změny povolání: aspoň dvakrát, nejvýš `nejvic` řádků; stejně časté se ukážou všechny, nebo žádná. */
export function nejcastejsiZmeny(zmeny, nejvic = 4) {
  const r = zmeny.filter((x) => x.who.length > 1);
  return r.length > nejvic ? r.filter((x) => x.who.length > r[nejvic].who.length) : r;
}

/** Podíl slovy pro nadpis: 0.7 → „7 z 10“. */
export const zDeseti = (cast, celek) => `${Math.round((cast / celek) * 10)} z 10`;

/** Nadpis o tom, kdo zemřel v rodné obci; rozdíl pod deset procentních bodů se nevydává za rozdíl. */
export function nadpisZustal(m, z) {
  return Math.abs(m - z) < 0.1 ? 'Kdo zůstal v rodné obci' : m > z ? 'V rodné obci zůstávali spíš muži' : 'V rodné obci zůstávaly spíš ženy';
}

/** Barva století, na celém webu stejná: starší světlejší. Barvy dob (Kronika, Časová osa, Cesta časem) jsou něco jiného. */
const STOLETI = { 16: '#dfc9a4', 17: '#c9a878', 18: '#a87a45', 19: '#7d5024', 20: '#4a2c10', 21: '#24140a' };
export const barvaStoleti = (c) => STOLETI[Math.min(21, Math.max(16, c))];
