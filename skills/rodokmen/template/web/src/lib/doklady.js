// Doklady k zajímavostem (data/zajimavosti_doklady.json): nadpis zajímavosti → výřezy zápisů, ze kterých text čerpá.
import fs from 'node:fs';
import path from 'node:path';
import { records } from './data.js';

const soubor = path.resolve(process.cwd(), '../data/zajimavosti_doklady.json');
const data = fs.existsSync(soubor) ? JSON.parse(fs.readFileSync(soubor, 'utf8')) : {};

/** Rozměry JPEG z hlavičky (SOF). */
function rozmery(file) {
  const b = fs.readFileSync(file);
  for (let i = 2; i < b.length;) {
    if (b[i] !== 0xff) { i++; continue; }
    const m = b[i + 1];
    if (m >= 0xc0 && m <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(m)) return [b.readUInt16BE(i + 7), b.readUInt16BE(i + 5)];
    i += 2 + b.readUInt16BE(i + 2);
  }
  throw new Error(`Neznámé rozměry: ${file}`);
}

/** Doklady zajímavosti podle nadpisu; null, když žádné nemá. */
export function doklady(nadpis) {
  const z = data[nadpis];
  if (!z) return null;
  const items = (z.doklady ?? []).map((d) => {
      if (d.odkaz) return { odkaz: d.odkaz, text: d.text };
      const r = records[d.zapis];
      if (!r) return null;   // neznámý zápis, nebo zápis žijícího člověka, který na webu není (hlásí export)
      const soubor = path.resolve(process.cwd(), 'public/img', `${d.zapis}.jpg`);
      if (!d.vyrez || !fs.existsSync(soubor)) return { odkaz: `/zdroj/${d.zapis}/`, text: d.text, title: r.title };
      const [W, H] = rozmery(soubor);
      const [x0, y0, x1, y1] = d.vyrez;
      const w = (x1 - x0) * W, h = (y1 - y0) * H;
      return { text: d.text, title: r.title, href: `/zdroj/${d.zapis}/`, img: `/img/${d.zapis}.jpg`,
        box: `aspect-ratio:${w.toFixed(1)}/${h.toFixed(1)};max-width:${Math.round(Math.min(w * 1.3, 1100))}px${w / h > 2.2 ? `;min-width:${Math.round(Math.min(w, 720))}px` : ''}`,
        pos: `width:${(100 / (x1 - x0)).toFixed(3)}%;transform:translate(${(-100 * x0).toFixed(3)}%,${(-100 * y0).toFixed(3)}%)` };
    }).filter(Boolean);
  return items.length || z.pozn ? { pozn: z.pozn ?? '', items } : null;
}

/** Zajímavosti, které čerpají z daného zápisu. */
export const zajimavostiZapisu = (key) => Object.entries(data)
  .map(([nadpis, z]) => ({ nadpis, texty: (z.doklady ?? []).filter((d) => d.zapis === key).map((d) => d.text) }))
  .filter((z) => z.texty.length);
