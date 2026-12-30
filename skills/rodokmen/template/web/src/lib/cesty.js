// Data pro Cestu časem: kroky jednotlivých předků (počítají se jednou pro všechny stránky). Pravidla jsou v cesta.js.
import site from '../data/site.json';
import obecne from './udalosti.json';
import { people, lines, byK, root } from './data.js';
import { living, timelineRows } from './zivoty.js';
import { nejstarsi as nejhlubsi } from './promena.js';
import { najdiCesty, NEJMENE, poOtci } from './cesta.js';

const zivoty = Object.fromEntries(timelineRows().map((r) => [r.s, r]));
export const rokNarozeni = (slug) => zivoty[slug]?.b ?? null;
/** „1836“, „asi 1590“ (i odhad podle rodiny); bez roku prázdné. */
export const rokText = (slug) => { const z = zivoty[slug]; return z?.b == null ? '' : z.bq === 'exact' ? String(z.b) : `asi ${z.b}`; };

export const { konce, pres } = najdiCesty(people, rokNarozeni);
export const maCesty = konce.length > 0;
/** Linie od výchozí osoby k nejstaršímu předkovi větve. */
export const linie = (konec) => [...people[konec].path].filter(Boolean).reverse();
/** Odkaz na cestu, která přes předka vede, rovnou na jeho krok; pro blízké příbuzné a bez cesty ''. */
export const odkazCesty = (slug) => (pres[slug] && people[slug].gen >= NEJMENE - 2 ? `/cesta/${pres[slug]}/#${slug}` : '');

const nejstarsi = [...konce].sort((a, b) => (rokNarozeni(a) ?? 9999) - (rokNarozeni(b) ?? 9999));
/** Rozcestník: za každý hlavní rod jeho nejhlubší cesta, od nejstarší: [{ line, konec }]. */
export const rozcestnik = Object.values(lines).map((line) => ({ line, konec: pres[byK[line.k]?.slug] })).filter((x) => x.konec)
  .sort((a, b) => nejstarsi.indexOf(a.konec) - nejstarsi.indexOf(b.konec));
export const nejdal = nejstarsi[0] ?? null;

/** Jména na úvodu: linie po otci bez žijících; dokud je krátká, linie k nejstaršímu předkovi. { slugs, konec } nebo null. */
const otcovska = poOtci(people, root.slug).filter((s) => s !== root.slug && !living.has(s));
export const naUvod = [otcovska, nejhlubsi.filter((s) => s !== root.slug)].filter((l) => l.length >= 3 && pres[l[0]])
  .map((slugs) => ({ slugs, konec: pres[slugs[0]] }))[0] ?? null;

const mista = Object.fromEntries(site.places.map((m) => [m.slug, m]));
const kde = {};   // obec narození, jinak první doložená
for (const e of site.events ?? []) if (mista[e.pl] && !mista[e.pl].hypothesis && (!kde[e.p] || (e.t === 'birth' && kde[e.p].t !== 'birth'))) kde[e.p] = { t: e.t, m: mista[e.pl] };
export const obec = (slug) => (living.has(slug) ? null : kde[slug]?.m ?? null);
export const udalosti = obecne.udalosti;
export { living, root };
