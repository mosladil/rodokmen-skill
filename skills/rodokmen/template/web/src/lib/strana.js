// Jak předek souvisí s výchozí osobou, slovy, kterým rozumí i ten, kdo zná jen dvě tři generace: strana (jeden ze čtyř prarodičů),
// vztah k někomu blízkému a „most“, tedy kdo rod s cizím příjmením do rodiny přinesl. Vše z čísla předka k (otec 2k, matka 2k + 1).
// Jména jsou jen v prvním pádě, skloňují se jen slova pro příbuzné.
import { byK } from './data.js';

export const gen = (k) => 31 - Math.clz32(k);
const pra = (n) => 'pra'.repeat(Math.max(0, n));
/** Příbuzný o n generací starší: „otec“, „babička“, „pradědeček“. */
export const pribuzny = (n, k) => (n === 1 ? (k % 2 ? 'matka' : 'otec') : pra(n - 2) + (k % 2 ? 'babička' : 'dědeček'));
const pribuzneho = (n, k) => pra(n - 2) + (k % 2 ? 'babičky' : 'dědečka');

/** „praprababička“, dál „pradědeček pradědečka“, u nejvzdálenějších „předek pradědečka, o 6 generací starší“. */
export function vztah(k) {
  const g = gen(k);
  if (g === 0) return '';
  if (g <= 4) return pribuzny(g, k);
  const d = g - 3, blizky = pribuzneho(3, k >> d);
  return d <= 4 ? `${pribuzny(d, k)} ${blizky}` : `${k % 2 ? 'předkyně' : 'předek'} ${blizky}, o ${d} generací starší`;
}

/** Strana rodiny: { q: 4–7, text, kdo: prarodič, dal: praprarodič, přes kterého se jde dál }; u rodičů a výchozí osoby null. */
export function strana(k) {
  if (!k || gen(k) < 2) return null;
  const q = k >> (gen(k) - 2), r = gen(k) > 3 ? k >> (gen(k) - 3) : 0;
  const osoba = (n, x) => [pribuzny(n, x), byK[x]?.name].filter(Boolean).join(' ');
  return { q, text: q < 6 ? 'Tatínkova strana' : 'Maminčina strana', kdo: osoba(2, q), dal: r ? osoba(3, r) : '' };
}

/** Čísla prarodičů (4 až 7), přes které k předkovi vede cesta: jeden, u rodičů dva, u výchozí osoby všichni. */
export const vetve = (k) => (!k ? [] : gen(k) >= 2 ? [k >> (gen(k) - 2)] : k === 1 ? [4, 5, 6, 7] : [2 * k, 2 * k + 1]);

/** Větve zajímavosti: všech lidí v řadě, bez řady osoby, o které je. */
export const vetveZajimavosti = (z) => [...new Set((z.rada.length ? z.rada.map((r) => r.p) : [z.owner]).flatMap((p) => vetve(p?.k)))].sort();

/** Předkyně, se kterou se cizí rod přidal k naší rodině (číslo), nebo null, když je příjmení známé nebo jde o ni samu. */
export function most(k) {
  let b = k;
  while (gen(b) > 3 && b % 2 === 0) b >>= 1;
  return b !== k && gen(b) > 3 ? b : null;
}

/** Cesta od předka k výchozí osobě: [{ slug, text, most: přivdala se s ní cizí rodina }]. */
export function cestaKNam(k) {
  const out = [], m = most(k);
  for (let x = k; x >= 1; x >>= 1) {
    const g = gen(x), p = byK[x], krestni = p?.name.split(' ')[0] ?? '';
    out.push({ slug: p?.slug, blizky: g <= 3, most: x === m, text: x === m && g === 4 && p ? `${pribuzny(g, x)} ${p.name}` : g > 3 && p && p.name === byK[x >> 1]?.name && p.years ? `${p.name} (${p.years})` : g === 0 ? krestni : g === 1 ? (x % 2 ? 'maminka' : 'tatínek') : g <= 3 ? `${pribuzny(g, x)} ${krestni}`.trim() : p?.name ?? '?' });
  }
  return out;
}

/** Na kartu stačí předek sám, předkyně, se kterou se rod přidal, a blízcí; delší mezera je { vynechano: počet }. */
export function zkratCestu(kroky) {
  const out = [];
  kroky.forEach((x, i) => {
    if (i === 0 || x.most || x.blizky) out.push(x);
    else if (out.at(-1).vynechano) out.at(-1).vynechano += 1;
    else out.push({ vynechano: 1, puvodni: x });
  });
  return out.map((x) => (x.vynechano === 1 ? x.puvodni : x));   // jeden mezikrok se vynechávat nevyplatí
}

/** „Z otce na syna“ / „Z matky na dceru“, když jdou lidé (od nejstaršího) po sobě jen přes muže nebo jen přes ženy; jinak ''. */
export function druhLinie(lide) {
  if (lide.length < 3 || lide.some((p, i) => i && !(lide[i - 1].children || []).includes(p.slug))) return '';
  return lide.every((p) => p.sex === 'M') ? 'Z otce na syna' : lide.every((p) => p.sex === 'F') ? 'Z matky na dceru' : '';
}

/** Kam patří příběh nebo jiný text podle lidí, o kterých je: nejbližší předek, přes kterého vedou aspoň čtyři pětiny z nich.
 *  Vrací číslo předka; 1 až 3 = týká se víc stran rodiny. Bez vzdálenějších předků null. */
export function spolecny(ks) {
  const x = [...new Set(ks)].filter((k) => k && gen(k) >= 2);
  if (!x.length) return null;
  const pod = (n) => x.filter((k) => gen(k) >= gen(n) && k >> (gen(k) - gen(n)) === n).length;
  for (let n = 1; ;) {
    const dal = [2 * n, 2 * n + 1].find((m) => pod(m) >= 0.8 * x.length);
    if (!dal) return n;
    n = dal;
  }
}
