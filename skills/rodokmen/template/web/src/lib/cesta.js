// Cesta časem (/cesta/<nejstarší předek větve>/): od výchozí osoby po jedné linii do minulosti. Čisté funkce bez dat webu,
// test: tests/web/test_cesta.mjs.
import { vety } from './odkazy-pribehu.js';

export const NEJMENE = 4;   // kratší linie (rodiče a prarodiče) stránku nemá

/** Konce větví (předci bez známých rodičů) a ke každému předkovi konec nejstarší větve, která přes něj vede.
 *  lide: { slug: { path, father, mother } }, path = od osoby k výchozí; rok(slug) → rok narození nebo null. */
export function najdiCesty(lide, rok) {
  const konce = Object.keys(lide).filter((s) => {
    const p = lide[s], c = (p.path ?? []).filter(Boolean);
    return c.length >= NEJMENE && !lide[p.father] && !lide[p.mother];
  });
  const pres = {};
  const lepsi = (a, b) => { const x = rok(a) ?? Infinity, y = rok(b) ?? Infinity; return x !== y ? x < y : lide[a].path.length > lide[b].path.length; };
  for (const k of konce) for (const s of lide[k].path) if (s && (!pres[s] || lepsi(k, pres[s]))) pres[s] = k;
  return { konce, pres };
}

/** „3 kroky“, „9 kroků“ (kratší cesta není). */
export const krokuText = (n) => `${n} ${n < 5 ? 'kroky' : 'kroků'}`;

/** „do roku 1836“, „asi do roku 1590“. */
export const doRoku = (rok) => (rok.startsWith('asi ') ? `asi do roku ${rok.slice(4)}` : `do roku ${rok}`);

/** Vzdušná vzdálenost v km. */
export function vzdalenost(a, b) {
  const r = Math.PI / 180, d = (x) => Math.sin((x * r) / 2) ** 2;
  return 12742 * Math.asin(Math.sqrt(d(b.lat - a.lat) + Math.cos(a.lat * r) * Math.cos(b.lat * r) * d(b.lon - a.lon)));
}

/** Zaokrouhleně ke čtení: 37 → „asi 40 km“, 6323 → „asi 6 300 km“; pod 25 km nic. */
export function kmText(km) {
  if (km < 25) return '';
  const k = km < 100 ? 10 : km < 1000 ? 50 : 100;
  return `asi ${String(Math.round(km / k) * k).replace(/(?=\d{3}$)(?<=\d)/, '\u00a0')} km`;
}

/** Začátek vyprávění: celé věty, aspoň jedna, dohromady do `nejvys` znaků. */
export function zacatek(text, nejvys = 280) {
  let out = '';
  for (const v of vety(String(text ?? '').split(/\n\s*\n/)[0].replace(/\s+/g, ' ').trim())) {
    const t = v.text.trim();
    if (out && out.length + t.length + 1 > nejvys) break;
    out += (out ? ' ' : '') + t;
  }
  return out;
}

/** Události země mezi dvěma narozeními, od nejnovější; důležité (vaha 2) mají přednost, nejvýš `nejvys`. */
export function mezitim(udalosti, od, konec, nejvys = 3) {
  if (od == null || konec == null) return [];
  return udalosti.filter((u) => !u.obce && u.rok >= od && u.rok < konec)
    .sort((a, b) => (b.vaha ?? 1) - (a.vaha ?? 1) || b.rok - a.rok).slice(0, nejvys).sort((a, b) => b.rok - a.rok);
}

/** Linie po otci (otec, jeho otec…) od nejstaršího po výchozí osobu včetně. */
export function poOtci(people, od) {
  const linie = [];
  for (let s = od; s && people[s] && !linie.includes(s); s = people[s].father) linie.unshift(s);
  return linie;
}
