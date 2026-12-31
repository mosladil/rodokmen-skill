// Křestní jména a kdo je nosil (stránka Jména, odkaz ze stránky osoby). Dvojité jméno se počítá u obou, starší podoby pohromadě.
import { people } from './data.js';
import { firstNames, living } from './zivoty.js';
import { zakladJmena } from './jmena.js';

export const kotvaJmena = (jmeno, sex) => `jmeno-${jmeno.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase()}${sex === 'M' ? '' : '-z'}`;
const klic = (jmeno, sex) => `${sex === 'M' ? 'M' : 'F'}|${jmeno}`;
const pocty = new Map();
for (const p of Object.values(people)) if (!living.has(p.slug)) for (const n of new Set(firstNames(p).map(zakladJmena))) pocty.set(klic(n, p.sex), (pocty.get(klic(n, p.sex)) ?? 0) + 1);

/** Jména osoby, která nosil i někdo další: [{ jmeno, pocet, href }]; u žijících nic. */
export const jmenovci = (p) => (living.has(p.slug) ? [] : [...new Set(firstNames(p).map(zakladJmena))].map((jmeno) => ({ jmeno, pocet: pocty.get(klic(jmeno, p.sex)) ?? 0, href: `/jmena/#${kotvaJmena(jmeno, p.sex)}` })).filter((x) => x.pocet > 1));
