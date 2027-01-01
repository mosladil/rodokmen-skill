// Statistiky z doložených údajů (site.json). Žijící osoby se nepočítají (living ze zivoty.js).
// Stránka Statistiky se vytvoří a nabídne v menu jen tehdy, když je dost údajů: maStatistiky.
import site from '../data/site.json';
import { people, families, byK } from './data.js';
import { living, parseFact, firstNames, showLiving } from './zivoty.js';
import { vzdalenost } from './cesta.js';
export { showLiving };
import { sestavSkupiny, trid, slovaPovolani } from './povolani.js';
import { zakladJmena } from './jmena.js';
import { presneRoky } from './roky-zivota.js';
import { vetve } from './strana.js';
import { vira } from './vira.js';
import { odSvatku, nahodou } from './svatky.js';
import { klic, vybery, vetevSedi, stoletiSedi } from './vyber-statistik.js';

const all = Object.values(people);
const ok = (p) => p && !living.has(p.slug);

/** Kolik zemřelých osob s doloženým rokem narození je nejméně potřeba, aby se stránka Statistiky vůbec zobrazila. */
export const MIN_OSOB = 15;
/** Kolik údajů musí mít jednotlivá část stránky (třeba věk při svatbě), aby se zobrazila. */
export const MIN_ROW = 5;

const lifeYears = (p) => presneRoky(p.years);

/** Počet zemřelých osob s doloženým rokem narození (základ prahu MIN_OSOB). */
export const nDolozeno = all.filter((p) => ok(p) && lifeYears(p).b !== null).length;
export const maStatistiky = nDolozeno >= MIN_OSOB;

/** Století z roku (1800 patří do 18.). */
export const stoleti = (y) => Math.floor((y - 1) / 100) + 1;

// ---------- výběr větve a století (vyber-statistik.js); bez něj se počítá celá rodina ----------
// předek, který je ve vývodu víckrát, patří do všech větví, kterými k němu cesta vede
const vetveOsob = new Map();
for (const [k, p] of Object.entries(byK)) if (p) vetveOsob.set(p.slug, new Set([...(vetveOsob.get(p.slug) ?? []), ...vetve(Number(k))]));
const veVetvi = (p, v) => vetevSedi(vetveOsob.get(p?.slug), v);
const vRoce = (y, v) => stoletiSedi(y == null ? null : stoleti(y), v);
/** Rok, podle kterého osoba patří do století: narození, i přibližné („asi 1687“), jinak úmrtí nebo kdy žila. */
const rokOsoby = (p) => lifeYears(p).b ?? (Number(String(p.years ?? '').match(/\d{4}/)?.[0]) || null);
/** Lidé výběru. */
const lideVyberu = new Map();   // stránek s výběrem jsou desítky a každá se ptá na počty všech ostatních
export const lide = (v) => {
  const k = klic(v);
  if (!lideVyberu.has(k)) lideVyberu.set(k, all.filter((p) => ok(p) && veVetvi(p, v) && vRoce(rokOsoby(p), v)));
  return lideVyberu.get(k);
};
export const pocetLidi = (v) => lide(v).length;
/** Kolik lidí musí mít výběr, aby měl vlastní stránku; pod tím by na ní zbyla jedna dvě části. */
export const MIN_VYBER = 10;
const vlastniStranka = new Map();
export const maVyber = (v) => {
  const k = klic(v);
  if (!vlastniStranka.has(k)) vlastniStranka.set(k, pocetLidi(v) >= MIN_VYBER && villages(v).length >= 2);
  return vlastniStranka.get(k);
};
/** Století, ve kterých je dost lidí, a výběry, které mají vlastní stránku. */
let stoletiCache;
export const stoletiVyberu = () => (stoletiCache ??= [...new Set(all.filter(ok).map(rokOsoby).filter((y) => y != null).map(stoleti))].sort((a, b) => a - b).filter((c) => maVyber({ c })));
export const vyberyStranek = () => vybery(stoletiVyberu()).filter((v) => !klic(v) || maVyber(v));

/** Úplné datum narození („* 3. 5. 1921 …“, ne křest) nebo úmrtí („† …“) z faktů, ne odhad. */
const fullDate = (p, t) => p.facts.map(parseFact).find((r) => r && r.t === t && r.exact && !r.krest) ?? null;
const fullBirth = (p) => fullDate(p, 'b');
// věk k datu; není-li známý den narození, počítáme jen z roků
const exactAge = (bd, y1, m1, d1) =>
  bd && bd.d && bd.m ? y1 - bd.y - ((m1 || 12) < bd.m || ((m1 || 12) === bd.m && (d1 || 31) < bd.d) ? 1 : 0) : null;

// ---------- povolání ----------
// Skupiny, klíčová slova (česky, německy, latinsky) a třídění jsou v povolani.js; projekt je smí doplnit v data/web.json
// (položka „povolani“, viz reference/web.md). Povolání, které žádná skupina nezná, dostane vlastní řádek.
const skupiny = sestavSkupiny(site.config?.povolani);
let povolaniVsech;   // roztřídit slova je zdaleka nejpomalejší, dělá se jednou pro všechny a výběr z toho jen vybere lidi
export function professions(v) {
  povolaniVsech ??= trid(lide(), skupiny);
  const vybrani = new Set(lide(v).map((p) => p.slug));
  const rows = povolaniVsech.rows.map((r) => ({ ...r, people: r.people.filter((s) => vybrani.has(s)) })).filter((r) => r.people.length);
  return { known: new Set(rows.flatMap((r) => r.people)).size, rows: rows.sort((a, b) => b.people.length - a.people.length) };
}

// ---------- sňatky ----------
/** Datum sňatku z řádků „× 20. 6. 1919 …“ rodiny: { y, m?, d? } – jen přesné roky (ne „asi“, „před“, „po“). */
function marriageDate(lines) {
  let best = null;
  for (const l of lines || []) {
    const r = parseFact(l);
    if (!r || r.t !== 'm' || r.approx || r.before) continue;
    if (r.exact) return r;
    best ??= r;
  }
  return best;
}
/** Svatba patří do větve, ve které je aspoň jeden z páru, a do století, kdy byla (bez data odhadem 27 let po narození ženicha). */
export function marriages(v) {
  const out = [];
  for (const f of Object.values(families)) {
    const fa = people[f.father], mo = people[f.mother];
    if (!fa || !mo || !ok(fa) || !ok(mo)) continue;
    const date = marriageDate(f.marriage), b = lifeYears(fa).b;
    if (!(veVetvi(fa, v) || veVetvi(mo, v)) || !vRoce(date?.y ?? (b === null ? null : b + 27), v)) continue;
    out.push({ fam: f, date, father: fa, mother: mo });
  }
  return out;
}
export function ageAtMarriage(v) {
  const rows = { M: [], F: [] };
  for (const m of marriages(v)) {
    if (!m.date) continue;
    for (const [p, sex] of [[m.father, 'M'], [m.mother, 'F']]) {
      if (!veVetvi(p, v)) continue;
      const ly = lifeYears(p);
      if (ly.b === null) continue;
      let age = m.date.y - ly.b;
      const ex = exactAge(fullBirth(p), m.date.y, m.date.m, m.date.d);
      if (ex !== null) age = ex;
      if (age >= 14 && age <= 80) rows[sex].push({ age, p });
    }
  }
  return rows;
}
export function weddingMonths(v) {
  const mon = Array(12).fill(0), wd = Array(7).fill(0), who = Array.from({ length: 12 }, () => []);
  const wdWho = Array.from({ length: 7 }, () => []);
  let n = 0;
  for (const m of marriages(v)) {
    if (!m.date || !m.date.m || !m.date.d) continue;
    mon[m.date.m - 1]++;
    who[m.date.m - 1].push(m.father.slug);
    const w = (new Date(m.date.y, m.date.m - 1, m.date.d).getDay() + 6) % 7;
    wd[w]++;
    wdWho[w].push(m.father.slug);
    n++;
  }
  return { n, mon, wd, who, wdWho };
}
export function spouseGap(v) {
  const gaps = [];
  for (const m of marriages(v)) {
    const a = lifeYears(m.father).b, b = lifeYears(m.mother).b;
    if (a !== null && b !== null) gaps.push({ gap: b - a, m });
  }
  return gaps;
}

// ---------- rodiče a děti ----------
export function parentAge(v) {
  const rows = { M: [], F: [] };
  for (const p of all) {
    if (!ok(p)) continue;
    const cb = lifeYears(p).b;
    if (cb === null || !vRoce(cb, v)) continue;
    for (const [par, sex] of [[people[p.father], 'M'], [people[p.mother], 'F']]) {
      if (!par || !veVetvi(par, v)) continue;
      const pb = lifeYears(par).b;
      if (pb === null) continue;
      const a = cb - pb;
      if (a >= 14 && a <= 70) rows[sex].push({ age: a, p: par, cb });
    }
  }
  return rows;
}
/** Počet dětí z faktu „děti: Jan 1820, Marie 1822“ (počítají se jména s rokem; od dvou dětí výš; rodina se počítá jednou,
 *  i když fakt mají oba manželé – tvar viz reference/data.md, větu navrhne tools/deti.py). */
export function childrenCounts(v) {
  const rows = [];
  const spocteno = new Set();
  for (const p of all) {
    if (!ok(p) || spocteno.has(p.slug) || !(veVetvi(p, v) || veVetvi(people[p.spouse], v))) continue;
    for (const f of p.facts) {
      const m = f.match(/děti[^:]*:\s*(.+)$/iu);
      if (!m) continue;
      // „Marina 1748 a Kateřina 1748“ jsou dvě děti; rok úmrtí („* 1816, † 1818“) další dítě není
      const n = m[1].replace(/†[^,;)]*/g, '').split(/,\s*|\s+a\s+/).filter((x) => /\d{4}/.test(x)).length;
      if (n >= 2 && !vRoce(Number(m[1].match(/\d{4}/)[0]), v)) { if (p.spouse) spocteno.add(p.spouse); break; }   // rodina patří do století prvního dítěte
      if (n >= 2) { rows.push({ n, p }); if (p.spouse) spocteno.add(p.spouse); break; }
    }
  }
  return rows;
}

// ---------- délka života ----------
export function lifespans(v) {
  const rows = { M: [], F: [] };
  for (const p of lide(v)) {
    const ly = lifeYears(p);
    if (ly.b === null || ly.d === null || ly.d < ly.b) continue;
    const um = fullDate(p, 'd');
    const age = (um && um.y === ly.d ? exactAge(fullBirth(p), um.y, um.m, um.d) : null) ?? ly.d - ly.b;
    rows[p.sex === 'F' ? 'F' : 'M'].push({ age, p });
  }
  return rows;
}

// ---------- vyznání ----------
/** Kdo nebyl jen katolík: evangelíci a zapsaní nekatolíci, církev československá, bez vyznání nebo vystoupili (vira.js). Jeden člověk může být ve více skupinách. */
export function faiths(v) {
  const znam = lide(v).map((p) => ({ p, kroky: vira(p.facts) })).filter((x) => x.kroky.length).sort((a, b) => (rokOsoby(a.p) ?? 0) - (rokOsoby(b.p) ?? 0));
  const s = (...co) => znam.filter((x) => x.kroky.some((k) => co.includes(k.co)));
  const jen = s('katolické').filter((x) => x.kroky.length === 1);
  return { n: znam.length, katolici: jen.length, jinak: znam.filter((x) => !jen.includes(x)),
    skupiny: [['Nekatolíci a evangelíci', s('nekatolické', 'evangelické')], ['Pravoslavní', s('pravoslavné')], ['Židé', s('židovské')], ['Církev československá', s('československé')], ['Bez vyznání nebo z církve vystoupili', s('bez vyznání', 'z církve')]].filter(([, a]) => a.length) };
}

// ---------- děti svobodných matek ----------
/** Předci, kteří se narodili svobodné matce (puvod-ditete.js), od nejstaršího: { p, rok, otec, poMatce }. */
export const detiSvobodnych = (v) => lide(v).filter((p) => p.puvod?.druh === 'svobodna').map((p) => ({ p, rok: rokOsoby(p), ...p.puvod })).sort((a, b) => (a.rok ?? 9999) - (b.rok ?? 9999));

// ---------- jména ----------
/** Kolikrát syn dostal jméno po otci a dcera po matce (první křestní jméno). */
/** Úmrtí podle měsíců: lidé, u kterých známe den. */
export function deathMonths(v) {
  const who = Array.from({ length: 12 }, () => []);
  for (const p of lide(v)) { const d = fullDate(p, 'd'); if (d?.m) who[d.m - 1].push(p.slug); }
  return { n: who.flat().length, who, mon: who.map((w) => w.length) };
}
/** Jak daleko od svátku svého svatého se kdo narodil, po týdnech: who[0] = do 7 dnů. nahodou = kolik by jich tak blízko bylo náhodou. */
export function namesBySaint(v) {
  const who = Array.from({ length: 8 }, () => []);
  let n = 0, ocekavano = 0;
  for (const p of lide(v)) {
    const jm = zakladJmena(firstNames(p)[0]), r = p.facts.map(parseFact).find((x) => x?.t === 'b' && x.exact && x.m && x.d);
    const dni = r && jm ? odSvatku(jm, r.m, r.d) : null;
    if (dni === null) continue;
    n++;
    ocekavano += nahodou(jm, 7);
    who[dni <= 7 ? 0 : Math.ceil(dni / 7) - 1]?.push(p.slug);
  }
  return { n, who, ocekavano };
}
export function nameAfterParent(v) {
  let sons = 0, same = 0, daus = 0, sameD = 0;
  const first = (p) => zakladJmena(firstNames(p)[0]);   // Lidmila a Ludmila je totéž jméno
  for (const p of lide(v)) {
    if (!first(p)) continue;
    const par = p.sex === 'F' ? people[p.mother] : people[p.father];
    if (!ok(par) || !first(par)) continue;
    if (p.sex === 'F') { daus++; if (first(par) === first(p)) sameD++; }
    else { sons++; if (first(par) === first(p)) same++; }
  }
  return { sons, same, daus, sameD };
}

// ---------- obce ----------
export function villages(v) {
  const rows = [], vybrani = new Set(lide(v).map((p) => p.slug));
  for (const pl of site.places) {
    if (pl.hypothesis) continue;
    const slugs = new Set(pl.lines.flatMap((l) => l.people).filter((s) => vybrani.has(s)));
    if (slugs.size) rows.push({ name: pl.name, n: slugs.size, years: pl.years, lines: pl.lines.length });
  }
  return rows.sort((a, b) => b.n - a.n);
}

// ---------- domy (jen pokud je v projektu stránka Domy – domy.json vyrábí tools/export_domy.py) ----------
const domyFile = import.meta.glob('../data/domy.json', { eager: true });
const domy = Object.values(domyFile)[0]?.default ?? [];
export const maDomy = domy.length > 0;
export function houses(v) {
  const vybrani = new Set(lide(v));
  return domy.map((h) => {
    const ppl = Object.keys(h.people).map((s) => people[s]).filter((p) => vybrani.has(p));
    const slugs = new Set(ppl.map((p) => p.slug));
    // dům zůstal v rodině: rodič i dítě s tímto číslem
    const inherited = ppl.filter((p) => slugs.has(p.father) || slugs.has(p.mother)).length;
    const ys = h.facts.filter((f) => slugs.has(f.person)).map((f) => f.year).filter(Boolean);
    return { h, n: ppl.length, inherited, from: Math.min(...ys), to: Math.max(...ys), span: ys.length ? Math.max(...ys) - Math.min(...ys) : 0 };
  });
}

// ---------- kolik předků známe ----------
export function knowledge(maxGen) {
  const rows = [];
  for (let g = 1; g <= maxGen; g++) {
    const row = { g, total: 2 ** g, doc: 0, prob: 0, fam: 0, mh: 0, unk: 0, twice: 0, missing: 0 };
    for (let k = 2 ** g; k < 2 ** (g + 1); k++) {
      const p = byK[k];
      if (!p) { row.missing++; continue; }
      if (p.k !== k) { row.twice++; continue; }
      row[['doc', 'prob', 'fam', 'mh'].includes(p.st) ? p.st : 'unk']++;
    }
    rows.push(row);
  }
  return rows;
}

// ---------- doplňky: století, povolání podle století, věkový rozdíl, vzdálenost sňatků ----------
export const median = (a) => { const b = [...a].sort((x, y) => x - y), n = b.length; return n ? (n % 2 ? b[(n - 1) / 2] : (b[n / 2 - 1] + b[n / 2]) / 2) : null; };


/** Povolání podle století (rokOsoby): { known, stol: [17, 18, …], rows: [{ name, people, vals }] }.
 *  `vals` jde po stoletích ze `stol`, poslední číslo jsou lidé, u kterých století neznáme. */
export function professionsByCentury(v) {
  const pr = professions(v);
  const cent = (slug) => { const y = rokOsoby(people[slug]); return y === null ? null : stoleti(y); };
  const stol = [...new Set(pr.rows.flatMap((r) => r.people.map(cent)))].filter((c) => c !== null).sort((a, b) => a - b);
  return { known: pr.known, stol, rows: pr.rows.map((r) => ({ ...r, vals: [...stol, null].map((c) => r.people.filter((s) => cent(s) === c).length) })) };
}

/** Největší rodiny: stejný počet jako v části Děti v rodině, seřazeno od nejpočetnějších; s druhým rodičem. */
export const biggestFamilies = (v) => childrenCounts(v).map((r) => ({ ...r, partner: people[r.p.spouse] })).sort((a, b) => b.n - a.n);

// ---------- vzdálenost rodných obcí ženicha a nevěsty ----------
const mista = Object.fromEntries(site.places.filter((pl) => !pl.hypothesis && pl.lat != null && pl.lon != null).map((pl) => [pl.slug, pl]));
/** Obec narození a úmrtí z událostí, které v textu našel export (place_events v export_web.py): { birth: { slug: místo }, death: … }. */
const obceUdalosti = { birth: {}, death: {} };
for (const e of site.events ?? []) if (!e.okoli && obceUdalosti[e.t] && mista[e.pl]) obceUdalosti[e.t][e.p] ??= mista[e.pl];
const birthPlace = (p) => obceUdalosti.birth[p.slug] ?? null;
/** Kdo zemřel v rodné obci a kdo jinde: { M: [{ p, km, doma, a, b }], F: […] }; jen u koho známe obě obce. */
export function kdoZustal(v) {
  const out = { M: [], F: [] };
  for (const p of lide(v)) {
    const a = birthPlace(p), b = a && obceUdalosti.death[p.slug];
    if (b) out[p.sex]?.push({ p, doma: a === b, km: a === b ? 0 : vzdalenost(a, b), a, b });
  }
  return out;
}
const FUNKCE = /rychtář|konšel|purkmistr|starost|radní|richter|judex|iudex|consul|schulthei|bürgermeister|gemeindevorsteher/iu;
/** Živnosti všech osob podle skupin; stejné pro každý výběr, proto jen jednou za sestavení. */
let zivnostiVsech;
function zivnosti() {
  if (zivnostiVsech) return zivnostiVsech;
  const sk = new Map(), stav = new Set(skupiny.filter((s) => s.stav).map((s) => s.name));   // měšťan nebo výměnkář je stav, ne živnost
  // rychtář nebo konšel byl obvykle hospodář zvolený do úřadu
  const jenFunkce = (r, s) => { const w = slovaPovolani(people[s].facts, skupiny).filter((x) => r.rx.test(x.slovo)); return w.length > 0 && w.every((x) => FUNKCE.test(x.slovo)); };
  for (const r of professions().rows) if (!stav.has(r.name)) for (const s of r.people) if (!jenFunkce(r, s)) sk.set(s, [...(sk.get(s) ?? []), r.name]);
  return (zivnostiVsech = sk);
}
/** Povolání syna a otce po skupinách: { n, stejne, skupiny: [{ name, synove, stejne }], zmeny: [{ z, na, who }] }; syn „po otci“ má s otcem aspoň jednu společnou skupinu. */
export function synPoOtci(v) {
  const sk = zivnosti();
  const podleOtce = new Map(), zmeny = new Map();
  let n = 0, stejne = 0;
  for (const p of lide(v)) {
    const syn = sk.get(p.slug), otec = sk.get(p.father);
    if (p.sex !== 'M' || !syn || !otec) continue;
    const spolecna = otec.find((x) => syn.includes(x)), z = spolecna ?? otec[0];
    const r = podleOtce.get(z) ?? { name: z, synove: [], stejne: 0 };
    n += 1; r.synove.push(p.slug); podleOtce.set(z, r);
    if (spolecna) { stejne += 1; r.stejne += 1; continue; }
    const k = `${z}|${syn[0]}`;
    zmeny.set(k, { z, na: syn[0], who: [...(zmeny.get(k)?.who ?? []), p.slug] });
  }
  return { n, stejne, skupiny: [...podleOtce.values()].sort((a, b) => b.synove.length - a.synove.length), zmeny: [...zmeny.values()].sort((a, b) => b.who.length - a.who.length) };
}
/** Páry, u nichž známe obec narození obou: { km, same, cent, father, mother, a, b }. */
export function marriageDistances(v) {
  const out = [];
  for (const m of marriages(v)) {
    const a = birthPlace(m.father), b = birthPlace(m.mother);
    if (!a || !b) continue;
    const y = m.date?.y ?? (lifeYears(m.father).b !== null ? lifeYears(m.father).b + 27 : null);
    out.push({ km: a === b ? 0 : vzdalenost(a, b), same: a === b, cent: y === null ? null : stoleti(y), father: m.father, mother: m.mother, a, b });
  }
  return out;
}
