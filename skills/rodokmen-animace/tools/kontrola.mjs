// Použití: node kontrola.mjs <scena.html> [krok s] – projde celý díl a ohlásí věci mimo místo (cekam), texty mimo obraz, překryté nebo přes sebe
import { chromium } from 'playwright';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const [html, krok = '0.5'] = process.argv.slice(2);
const browser = await chromium.launch({ channel: 'chrome' });
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
let chyb = 0;
const hlas = s => { chyb++; console.log('CHYBA:', s); };
page.on('pageerror', e => hlas(e.message));
page.on('console', m => { if (m.type() === 'error') hlas(m.text()); });
await page.goto(pathToFileURL(resolve(html)).href);
await page.waitForFunction(() => window.DELKA > 0);

const mista = await page.evaluate(() => {
  const stred = k => { if (Array.isArray(k)) return k; const r = k.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; };
  const vidi = e => { let o = 1; for (let n = e; n && n.nodeType === 1; n = n.parentElement) o *= Number(getComputedStyle(n).opacity); return o; };
  return KONTROLY.map(k => {
    window.seekScena(k.t);
    if (k.nevidet) { const r = k.co.getBoundingClientRect(); return { t: k.t, popis: k.popis, nevidet: true, vidi: r.width > 2 && r.height > 2 && getComputedStyle(k.co).visibility !== 'hidden' ? vidi(k.co) : 0 }; }
    const a = stred(k.co), b = stred(k.kde);
    return { t: k.t, popis: k.popis, tol: k.tol, dal: Math.hypot(a[0] - b[0], a[1] - b[1]), vidi: vidi(k.co) };
  });
});
for (const m of mista) {
  if (m.nevidet) { if (m.vidi > 0.1) hlas(`${m.t.toFixed(1)} s: ${m.popis} – je vidět předčasně`); } else if (m.vidi < 0.5) hlas(`${m.t.toFixed(1)} s: ${m.popis} – není vidět`);
  else if (m.dal > m.tol) hlas(`${m.t.toFixed(1)} s: ${m.popis} – vedle o ${m.dal.toFixed(0)} px`);
}

const nalezy = await page.evaluate(krok => {
  const out = new Map();
  const pridej = (klic, t) => { const z = out.get(klic); if (z) { z[1] = t; z[2]++; } else out.set(klic, [t, t, 1]); };
  const texty = [...document.querySelectorAll('svg text')].filter(e => e.id !== 'titulek');
  const skryte = e => getComputedStyle(e).visibility === 'hidden';
  const pruhledne = e => { let o = 1; for (let n = e; n && n.nodeType === 1 && o > 0.6; n = n.parentElement) o *= Number(getComputedStyle(n).opacity); return o <= 0.6; };
  const roh = document.getElementById('rokVRohu');
  const postavy = [...document.querySelectorAll('.telo, .hlidej')];
  const prechod = t => (window.PRECHODY || []).some(([a, b]) => t >= a && t <= b + 0.05);
  for (let t = 0; t <= window.KONEC; t += krok) {
    if (prechod(t)) continue;
    window.seekScena(t);
    if (roh) {
      const r = roh.getBoundingClientRect();
      for (const p of postavy) {
        if (skryte(p) || pruhledne(p)) continue;
        const q = p.getBoundingClientRect();
        if (Math.min(q.right, r.right) - Math.max(q.x, r.x) > 12 && Math.min(q.bottom, r.bottom) - Math.max(q.y, r.y) > 12) pridej(`letopočet v rohu zakrývá postavu nebo věc (x ${Math.round(q.x + q.width / 2)})`, t);
      }
    }
    const videt = [];
    for (const e of texty) {
      if (!e.textContent.trim() || skryte(e) || pruhledne(e)) continue;
      const r = e.getBoundingClientRect();
      if (r.width < 4 || r.height < 4) continue;
      const body = [0.1, 0.5, 0.9].map(f => [r.x + r.width * f, r.y + r.height / 2]);
      const kryje = body.map(([x, y]) => document.elementsFromPoint(x, y).find(k => !pruhledne(k))).filter(Boolean);
      const jiny = kryje.filter(k => k !== e);
      const s = e.textContent.slice(0, 40);
      if (r.x < 0 || r.y < 0 || r.right > 1280 || r.bottom > 720) pridej(`text „${s}“ je mimo obraz`, t);
      if (jiny.length && !e.closest('[data-odkryva]')) pridej(`text „${s}“ něco zakrývá (${jiny[0].closest('[id]')?.id || jiny[0].tagName})`, t);
      const ram = e.parentNode.querySelector(':scope > rect');
      if (e.parentNode.dataset.ram && ram) { const q = ram.getBoundingClientRect(); if (r.x < q.x || r.right > q.right) pridej(`text „${s}“ přetéká z rámečku`, t); }
      if (jiny.length < kryje.length) videt.push([e, r, s]);
    }
    for (let i = 0; i < videt.length; i++) for (let j = i + 1; j < videt.length; j++) {
      const [, a, x] = videt[i], [, b, y] = videt[j];
      const w = Math.min(a.right, b.right) - Math.max(a.x, b.x), h = Math.min(a.bottom, b.bottom) - Math.max(a.y, b.y);
      if (w > 4 && h > Math.min(a.height, b.height) * 0.4) pridej(`texty „${x}“ a „${y}“ jsou přes sebe`, t);
    }
  }
  return [...out].map(([k, [a, b, n]]) => ({ k, a, b, n }));
}, Number(krok));
for (const n of nalezy) if (n.n > 1 || Number(krok) > 1) hlas(`${n.a.toFixed(1)}–${n.b.toFixed(1)} s: ${n.k}`);
console.log(`míst zkontrolováno: ${mista.length}, nálezů: ${chyb}`);
await browser.close();
process.exit(chyb ? 1 : 0);
