// Pořadí příběhů pro čtení po sobě a pro rozcestník. Bez dat webu, aby šlo zkoušet samostatně (tests/pribehy).
import { pocet } from './pocty.js';

/** Rok, kterým příběh začíná: první čtyřčíslí z „doba“ („1757–1795“, „asi 1649“), jinak null. */
export const rokPribehu = (doba) => Number(String(doba ?? '').match(/\d{4}/)?.[0]) || null;

/** Příběhy bez opakování; má-li aspoň jeden dobu, podle ní, a ty bez doby zůstanou v původním pořadí na konci. */
export function seradPribehy(pribehy) {
  const ruzne = [...new Map(pribehy.map((s) => [s.href, s])).values()].map((s) => ({ ...s, rok: rokPribehu(s.doba) }));
  const podleDoby = ruzne.some((s) => s.rok);
  return { podleDoby, poradi: podleDoby ? ruzne.sort((a, b) => (a.rok ?? Infinity) - (b.rok ?? Infinity) || 0) : ruzne };
}

/** Předchozí a další příběh a pořadí (od 1); null, když příběh v seznamu není. */
export function sousedi(poradi, href) {
  const i = poradi.findIndex((s) => s.href === href);
  return i < 0 ? null : { cislo: i + 1, celkem: poradi.length, pred: poradi[i - 1], dalsi: poradi[i + 1] };
}

/** Oddíly rozcestníku po stoletích: [['Do roku 1700', [...]], ['Od roku 1700', [...]], …], příběhy bez doby na konci.
 *  Století, které má míň než „nejmin“ příběhů, se spojí s dalším (poslední s předchozím), ať nezůstane skoro prázdný řádek. */
export function poStoletich(poradi, nejmin = 3) {
  const out = [];
  for (const s of poradi.filter((x) => x.rok)) {
    const od = Math.floor(s.rok / 100) * 100, posledni = out.at(-1);
    if (posledni && (od < posledni.do || posledni.p.length < nejmin)) { posledni.p.push(s); posledni.do = Math.max(posledni.do, od + 100); }
    else out.push({ od, do: od + 100, p: [s] });
  }
  if (out.length > 1 && out.at(-1).p.length < nejmin) { const x = out.pop(); out.at(-1).p.push(...x.p); }
  const bez = poradi.filter((x) => !x.rok);
  return [...out.map((x, i) => [i === 0 && out.length > 1 && x.do - x.od > 100 ? `Do roku ${out[1].od}` : `Od roku ${x.od}`, x.p]), ...(bez.length ? [['Další příběhy', bez]] : [])];
}

/** Rody čtyř prarodičů (předci 4–7, rody 8, 10, 12, 14), které mají v LINES popis: [{ q: prarodič, l: rod, s: příběh rodu, text }]. */
export const rodovePribehy = (lineByK, pribehRodu, texty = {}) => [4, 5, 6, 7].filter((q) => lineByK[2 * q]).map((q) => {
  const l = lineByK[2 * q], s = pribehRodu[l.k];
  return { q, l, s, text: texty[l.k] || s?.lead || l.desc };
});

/** Kotva karty na rozcestníku: /pribehy/zlaty-gryf/ → p-zlaty-gryf. */
export const kotvaPribehu = (href) => `p-${href.split('/').filter(Boolean).at(-1)}`;

/** 1 příběh, 3 příběhy, 21 příběhů */
export const pocetPribehu = (n) => pocet(n, 'příběh', 'příběhy', 'příběhů');
