// Pořadí příběhů pro čtení po sobě a pro rozcestník. Bez dat webu, aby šlo zkoušet samostatně (tests/pribehy).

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

/** Oddíly rozcestníku po stoletích: [['Od roku 1600', [...]], …], příběhy bez doby na konci. */
export function poStoletich(poradi) {
  const out = new Map();
  for (const s of poradi) {
    const nazev = s.rok ? `Od roku ${Math.floor(s.rok / 100) * 100}` : 'Další příběhy';
    out.set(nazev, [...(out.get(nazev) ?? []), s]);
  }
  return [...out];
}

/** Kotva karty na rozcestníku: /pribehy/zlaty-gryf/ → p-zlaty-gryf. */
export const kotvaPribehu = (href) => `p-${href.split('/').filter(Boolean).at(-1)}`;

/** 1 příběh, 3 příběhy, 21 příběhů */
export const pocetPribehu = (n) => `${n} ${n === 1 ? 'příběh' : n > 1 && n < 5 ? 'příběhy' : 'příběhů'}`;
