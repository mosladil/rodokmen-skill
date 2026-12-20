// Pomocníci dílu: scény s prolínáním, objevování věcí a předávání z ruky do ruky. Co má někde skončit nebo být napřed skryté, se samo zapíše pro kontrola.mjs.
const $ = id => document.getElementById(id);
const O = osa($('titulek'));
const { tl } = O;
const svgEl = $('s');
const ROK = rokVRohu(svgEl, '');

let predchozi = null;
/** Nová scéna od času t; kreslí se přes předchozí, ta pak zmizí. */
const scena = (t, rok) => {
  const g = el('g', { id: 'sc' + String(t).replace('.', '_') }, null);
  svgEl.insertBefore(g, ROK.g);
  if (predchozi) { gsap.set(g, { opacity: 0 }); O.ukaz(t, g, 0.35); tl.set(predchozi, { visibility: 'hidden' }, t + 0.36); }
  predchozi = g;
  if (rok) ROK.rok(tl, t + 0.15, rok);
  return g;
};
const objev = (t, co, s = 1, d = 0.4) => { nevidet(t - 0.2, co, 'věc, která má teprve naskočit'); return tl.fromTo(co, { scale: 0, opacity: 1, transformOrigin: '50% 50%' }, { scale: s, duration: d, ease: 'back.out(1.8)' }, t); };
const zmiz = (t, co, d = 0.3) => tl.to(co, { opacity: 0, duration: d }, t);
const ukaz = (t, co, d = 0.3) => { for (const c of [co].flat()) nevidet(t - 0.05, c, 'věc, která se má teprve ukázat'); return tl.to(co, { opacity: 1, duration: d }, t); };
const skryj = (...c) => gsap.set(c, { opacity: 0 });
const napis = (g, x, y, txt, v = 30, barva = '#333', dal = {}) => { const t = el('text', { x, y, 'font-size': v, 'text-anchor': 'middle', fill: barva, 'font-weight': 'bold', ...dal }, g); t.textContent = txt; return t; };
const stitek = (g, x, y, txt, v = 28, barva = '#fff7d6') => {
  const c = skupina(g, null, x, y); c.dataset.ram = 1;
  const r = el('rect', { y: -v * 0.8, height: v * 1.6, rx: 10, fill: barva, stroke: OBRYS, 'stroke-width': 3 }, c);
  const w = napis(c, 0, v * 0.35, txt, v).getComputedTextLength() + v; r.setAttribute('width', w); r.setAttribute('x', -w / 2); return c;
};
/** Postava, která zná polohu svých rukou: ruka(strana, úhel) = střed dlaně v obraze. */
const clovek = (g, x, y, o, s = 1) => {
  const p = { el: postava(g, null, x, y, o, s), x, y, s };
  p.dlan = strana => p.el.querySelector(strana > 0 ? '.ruka > circle' : '.rukaZ > circle');
  p.ruka = (strana, uhel) => { const a = uhel * Math.PI / 180; return [p.x + p.s * (strana * 26 - 64 * Math.sin(a)), p.y + p.s * (-148 + 64 * Math.cos(a))]; };
  return p;
};
const zved = (t, p, strana, uhel, d = 0.35) => tl.to(p.el.querySelector(strana > 0 ? '.ruka' : '.rukaZ'), { rotation: uhel, svgOrigin: `${strana * 26} -148`, duration: d }, t);
const jdi = (t, p, x, d) => { O.chuze(t, p.el, x, d); p.x = x; };
const kyvni = (t, p, uhel = 10, n = 1) => tl.to(p.el.querySelector('.hlava'), { rotation: uhel, svgOrigin: '0 -150', duration: 0.18, yoyo: true, repeat: 2 * n - 1 }, t);
const UHEL = 65;
/** Předání: věc se objeví v dlani A, přejde do dlaně B a tam zůstane. Obojí hlídá kontrola.mjs. */
const predej = (t, vec, A, B, popis, d = 0.8) => {
  const sm = B.x > A.x ? 1 : -1;
  const a = A.ruka(sm, -sm * UHEL), b = B.ruka(-sm, sm * UHEL);
  skryj(vec); gsap.set(vec, { x: a[0], y: a[1] });
  zved(t, A, sm, -sm * UHEL); zved(t + 0.2, B, -sm, sm * UHEL);
  ukaz(t + 0.2, vec, 0.15);
  tl.to(vec, { x: b[0], y: b[1], duration: d, ease: 'power1.inOut' }, t + 0.5);
  zved(t + 0.6 + d, A, sm, 0);
  cekam(t + 0.45, vec, A.dlan(sm), popis + ': na začátku v ruce dávajícího', 40);
  cekam(t + 0.6 + d, vec, B.dlan(-sm), popis + ': na konci v ruce příjemce', 40);
  return t + 0.5 + d;
};
const pecet = (g, x, y, r = 34) => { const p = skupina(g, null, x, y); el('path', { d: Array.from({ length: 24 }, (_, i) => { const a = i * Math.PI / 12, q = r * (i % 2 ? 0.92 : 1.06); return `${i ? 'L' : 'M'}${(q * Math.cos(a)).toFixed(1)} ${(q * Math.sin(a)).toFixed(1)}`; }).join(' ') + 'Z', fill: '#c0392b', stroke: '#7a1e14', 'stroke-width': 4 }, p); el('circle', { cx: 0, cy: 0, r: r * 0.65, fill: 'none', stroke: '#e0705f', 'stroke-width': 3 }, p); return p; };
/** Pečeť dosedne na místo (x, y). */
const dosedni = (t, p, x, y) => { skryj(p); tl.fromTo(p, { y: y - 170, scale: 1.5, opacity: 1 }, { y, scale: 1, duration: 0.28, ease: 'power3.in', immediateRender: false }, t); nevidet(t - 0.2, p, 'pečeť'); cekam(t + 0.3, p, [x, y], 'pečeť dosedla na místo', 12); };
