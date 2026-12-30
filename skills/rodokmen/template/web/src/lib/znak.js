// Značka webu: malý vějíř předků (střed a dvě generace). V hlavičce a jako ikona karty prohlížeče (/znak.svg).
const BARVY = ['#8fb8e6', '#a3cf7e', '#efb45f', '#e58aa6'];
const oblouk = (r, od, po) => { const b = (u) => `${(16 + r * Math.sin(u)).toFixed(2)} ${(16 - r * Math.cos(u)).toFixed(2)}`; return `M${b(od)}A${r} ${r} 0 0 1 ${b(po)}`; };
const kruh = (r, dilu, sirka, mezera) => Array.from({ length: dilu }, (_, i) => { const d = (2 * Math.PI) / dilu, m = mezera / r;
  return `<path d="${oblouk(r, i * d + m, (i + 1) * d - m)}" stroke="${BARVY[Math.floor((i * 4) / dilu)]}" stroke-width="${sirka}"/>`; }).join('');
export const znak = (stred) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" aria-hidden="true"><circle cx="16" cy="16" r="4.2" fill="${stred}"/>${kruh(8.2, 4, 4.4, 0.6)}${kruh(13.4, 8, 4, 0.6)}</svg>`;
/** „Rodokmen Novákových“ → malé „Rodokmen“ a výrazné „Novákových“; jiný název zůstane celý. */
export const nazevDvema = (nazev) => { nazev = String(nazev).replace(/ ([aikosuvz]) /gi, ' $1\u00a0'); const m = nazev.match(/^(Rodokmen|Rodokmeny|Rod|Rodina)\s+(.+)$/); return m ? [m[1], m[2]] : ['', nazev]; };
