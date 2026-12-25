// Proměna rodu: linie předků od nejstaršího po dnešek, pro stránku /promena/ a pás na úvodu (components/Postavy.astro).
import { people, lines, byK } from './data.js';
import { living, timelineRows } from './zivoty.js';
import { nejhlubsiLinie } from './doba-osoby.js';

const zivoty = Object.fromEntries(timelineRows().map((r) => [r.s, r]));
const rok = (slug) => zivoty[slug]?.b ?? null;
const linie = (pres, jisty) => nejhlubsiLinie(people, rok, pres, jisty).filter((s) => !living.has(s));

/** Linie k nejstaršímu doloženému předkovi (všechny články z matrik nebo od rodiny); dokud je krátká, k nejstaršímu známému. */
const dolozena = linie(null, (s) => ['doc', 'fam'].includes(people[s]?.st));
export const jeDolozena = dolozena.length >= 3;
export const nejstarsi = jeDolozena ? dolozena : linie(null);
/** Za každý hlavní rod jeho nejhlubší linie: [{ line, slugs }], jen kde jsou aspoň tři lidé. */
export const rody = Object.values(lines).sort((a, b) => a.k - b.k)
  .map((line) => ({ line, slugs: byK[line.k] ? linie(byK[line.k].slug) : [] })).filter((x) => x.slugs.length >= 3);
export const maPromenu = nejstarsi.length >= 3;
