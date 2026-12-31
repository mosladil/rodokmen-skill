// Výběr na stránce Statistiky: větev rodiny (čísla prarodičů 4–7) a století. Každý výběr je samostatná předem spočítaná stránka.
export const STRANY = [[4, 5], [6, 7]];

/** { q: [4, 5] | null, c: 18 | null } → „vetev-4-5/18-stoleti“; bez výběru undefined (samotné /statistiky/). */
export const klic = ({ q, c } = {}) => [q && `vetev-${q.join('-')}`, c && `${c}-stoleti`].filter(Boolean).join('/') || undefined;
export const adresa = (v) => ['/statistiky/', klic(v)].filter(Boolean).join('') + (klic(v) ? '/' : '');

/** Všechny výběry: celá rodina, strany a prarodiče, každý celkem i po stoletích. */
export const vybery = (stoleti) => [null, ...STRANY, 4, 5, 6, 7].flatMap((q) => [null, ...stoleti].map((c) => ({ q: q && [q].flat(), c })));

/** Patří osoba (Set jejích větví) a rok do výběru? */
export const vetevSedi = (vetve, { q } = {}) => !q || q.some((x) => vetve?.has(x));
export const stoletiSedi = (s, { c } = {}) => !c || s === c;
