/** Závěrečné titulky na pergamenu. Volá se z <dil>/zaver.html. @param {{nazev:string, zdroje:string[], radky:string[]}} t */
function zaver(t) {
  const svg = document.getElementById('s');
  const O = osa(document.getElementById('titulek'));
  const { tl } = O;
  const sc = el('g', {}, svg);
  el('rect', { width: 1280, height: 720, fill: '#3a2a1a' }, sc);
  const p = el('g', {}, sc);
  el('path', { d: 'M150 40 Q640 20 1130 40 Q1150 360 1130 680 Q640 700 150 680 Q130 360 150 40Z', fill: '#f1dfb0', stroke: '#a07a3a', 'stroke-width': 4 }, p);
  for (const [cx, cy, r, o] of [[260, 130, 90, 0.18], [1010, 560, 120, 0.15], [700, 380, 160, 0.08]]) el('circle', { cx, cy, r, fill: '#c9a25a', opacity: o }, p);
  el('rect', { x: 120, y: 20, width: 1040, height: 34, rx: 17, fill: '#c9a676', stroke: '#8a6a3a', 'stroke-width': 3 }, p);
  el('rect', { x: 120, y: 666, width: 1040, height: 34, rx: 17, fill: '#c9a676', stroke: '#8a6a3a', 'stroke-width': 3 }, p);
  const txt = el('g', {}, p);
  const radek = (y, s, size, bold, color = '#4a2e14') => { const e = el('text', { x: 640, y, 'font-size': size, 'text-anchor': 'middle', fill: color, 'font-weight': bold ? 'bold' : 'normal' }, txt); e.textContent = s; return e; };
  let y = 120;
  radek(y, t.nazev, 40, true); y += 60;
  radek(y, 'Z čeho jsme vyprávěli', 28, true, '#7a4a1a'); y += 40;
  for (const z of t.zdroje) { radek(y, z, 21, false); y += 31; }
  y += 22;
  for (const r of t.radky) { radek(y, r, 22, false, '#6a4a2a'); y += 32; }
  gsap.set(p, { opacity: 0, scale: 0.96, transformOrigin: '50% 50%' });
  gsap.set(txt, { opacity: 0 });
  tl.to(p, { opacity: 1, scale: 1, duration: 1.2, ease: 'power2.out' }, 0);
  tl.to(txt, { opacity: 1, duration: 1 }, 0.9);
  const D = Math.max(8, 3 + t.zdroje.length * 0.9);
  tl.to(sc, { opacity: 0, duration: 0.8 }, D - 0.8);
  O.hotovo(D);
}
