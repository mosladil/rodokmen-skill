// Pomůcky pro statistiky: skloňování počtu a skupiny grafů, ze kterých žádná hodnota nevypadne.

/** Tvar podle počtu: sklon(2, 'dítě', 'děti', 'dětí') → „děti“. */
export const sklon = (n, jeden, dva, pet) => (n === 1 ? jeden : n >= 2 && n <= 4 ? dva : pet);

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
