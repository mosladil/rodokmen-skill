// Společné kreslení pro animace rodu: postavy, krávy, chalupa, cedulky. Vše SVG, počátek postavy = mezi chodidly.
const NS = 'http://www.w3.org/2000/svg';
const OBRYS = '#333';
const PLET = '#f2c9a0';

function el(tag, at = {}, rodic) {
  const e = document.createElementNS(NS, tag);
  for (const k in at) e.setAttribute(k, at[k]);
  if (rodic) rodic.appendChild(e);
  return e;
}

function skupina(rodic, id, x = 0, y = 0, s = 1) {
  const g = el('g', id ? { id } : {}, rodic);
  gsap.set(g, { x, y, scale: s, transformOrigin: '0 0' });
  return g;
}

/** Postava 18. století. o: kabat, vesta, kosile, kalhoty, puncochy, boty, vlasy, knir, vousy, klobouk ('hlava'|'ruka'|false), hul, paruka, bryle, shrbeny, saty, koruna */
function postava(rodic, id, x, y, o = {}, s = 1) {
  const g = skupina(rodic, id, x, y, s);
  const telo = el('g', { class: 'telo' }, g);
  const sk = o.shrbeny ? 8 : 0;
  if (o.saty) {
    el('path', { d: 'M-70 0 L-30 -150 L30 -150 L70 0Z', fill: o.saty, stroke: OBRYS, 'stroke-width': 3 }, telo);
    el('path', { d: 'M-30 -150 L-24 -110 L24 -110 L30 -150Z', fill: '#fff', opacity: 0.5 }, telo);
  } else {
    for (const lx of [-18, 4]) {
      el('rect', { x: lx, y: -14, width: 14, height: 14, rx: 3, fill: o.boty || '#2b2b2b' }, telo);
      el('rect', { x: lx, y: -40, width: 14, height: 28, fill: o.puncochy || '#eee', stroke: OBRYS, 'stroke-width': 2 }, telo);
      el('rect', { x: lx - 1, y: -64, width: 16, height: 26, rx: 4, fill: o.kalhoty || '#4a3a2a', stroke: OBRYS, 'stroke-width': 2 }, telo);
    }
    el('path', { d: 'M-30 -62 L-24 -150 L24 -150 L30 -62Z', fill: o.kosile || '#e9dfc6', stroke: OBRYS, 'stroke-width': 3 }, telo);
    if (o.vesta) el('path', { d: 'M-18 -70 L-16 -146 L16 -146 L18 -70Z', fill: o.vesta, stroke: OBRYS, 'stroke-width': 2 }, telo);
    if (o.vesta) for (let i = 0; i < 4; i++) el('circle', { cx: 0, cy: -132 + i * 17, r: 2.5, fill: '#d9c27a' }, telo);
    if (o.kabat) {
      el('path', { d: 'M-34 -40 L-26 -150 L-12 -150 L-14 -40Z', fill: o.kabat, stroke: OBRYS, 'stroke-width': 3 }, telo);
      el('path', { d: 'M34 -40 L26 -150 L12 -150 L14 -40Z', fill: o.kabat, stroke: OBRYS, 'stroke-width': 3 }, telo);
    }
    if (o.nakrcnik) el('path', { d: 'M-8 -150 L0 -132 L8 -150Z', fill: '#fff', stroke: OBRYS, 'stroke-width': 1.5 }, telo);
  }
  const rukav = o.kabat || o.saty || o.kosile || '#e9dfc6';
  const rukaZ = el('g', { class: 'rukaZ' }, telo);
  el('rect', { x: -32, y: -148, width: 12, height: 62, rx: 6, fill: rukav, stroke: OBRYS, 'stroke-width': 3 }, rukaZ);
  el('circle', { cx: -26, cy: -84, r: 8, fill: PLET }, rukaZ);
  const ruka = el('g', { class: 'ruka' }, telo);
  el('rect', { x: 20, y: -148, width: 12, height: 62, rx: 6, fill: rukav, stroke: OBRYS, 'stroke-width': 3 }, ruka);
  el('circle', { cx: 26, cy: -84, r: 8, fill: PLET }, ruka);
  const vRuce = el('g', { class: 'vruce', transform: 'translate(26,-84)' }, ruka);
  if (o.hul) {
    const h = el('g', { class: 'hul' }, rukaZ);
    el('line', { x1: -26, y1: -90, x2: -34, y2: 0, stroke: '#7a5a33', 'stroke-width': 6, 'stroke-linecap': 'round' }, h);
  }
  const hlava = el('g', { class: 'hlava', transform: `translate(${sk},${sk})` }, telo);
  if (o.paruka) { for (const cx of [-30, 30]) el('circle', { cx, cy: -172, r: 14, fill: o.paruka, stroke: OBRYS, 'stroke-width': 2 }, hlava); }
  if (o.vlasy) el('path', { d: 'M-34 -168 Q-36 -218 0 -216 Q36 -218 34 -168 L28 -188 L-28 -188Z', fill: o.vlasy }, hlava);
  el('circle', { cx: 0, cy: -180, r: 32, fill: PLET, stroke: OBRYS, 'stroke-width': 3 }, hlava);
  if (o.paruka) el('path', { d: 'M-32 -186 Q-30 -216 0 -214 Q30 -216 32 -186 Q16 -200 0 -199 Q-16 -200 -32 -186Z', fill: o.paruka, stroke: OBRYS, 'stroke-width': 2 }, hlava);
  if (o.vlasy && !o.klobouk) el('path', { d: 'M-30 -190 Q0 -222 30 -190 Q10 -202 -30 -190Z', fill: o.vlasy }, hlava);
  const oci = el('g', { class: 'oci' }, hlava);
  el('circle', { cx: -11, cy: -186, r: 4, fill: '#222' }, oci);
  el('circle', { cx: 11, cy: -186, r: 4, fill: '#222' }, oci);
  if (o.bryle) for (const cx of [-11, 11]) el('circle', { cx, cy: -186, r: 9, fill: 'none', stroke: '#222', 'stroke-width': 2 }, hlava);
  el('path', { d: o.nos === 'spicaty' ? 'M0 -184 L14 -172 L0 -170Z' : 'M0 -182 Q5 -175 0 -172', fill: o.nos === 'spicaty' ? PLET : 'none', stroke: '#222', 'stroke-width': 2 }, hlava);
  el('path', { d: 'M-10 -164 Q0 -157 10 -164', fill: 'none', stroke: '#222', 'stroke-width': 3, class: 'pusa' }, hlava);
  if (o.knir) el('path', { d: 'M-16 -168 Q-8 -174 0 -169 Q8 -174 16 -168 Q8 -162 0 -166 Q-8 -162 -16 -168Z', fill: o.knir }, hlava);
  if (o.vousy) el('path', { d: 'M-28 -178 Q-30 -135 0 -132 Q30 -135 28 -178 Q14 -158 0 -160 Q-14 -158 -28 -178Z', fill: o.vousy }, hlava);
  const kl = o.kloboukBarva || '#2b2b2b';
  const klobouk = el('g', { class: 'klobouk' }, o.klobouk === 'ruka' ? vRuce : hlava);
  if (o.klobouk === 'ruka') klobouk.setAttribute('transform', 'translate(-10,30) scale(0.7) translate(0,200)');
  if (o.klobouk) el('path', { d: 'M-44 -204 L44 -204 L30 -214 L24 -236 L-24 -236 L-30 -214Z', fill: kl, stroke: OBRYS, 'stroke-width': 3 }, klobouk);
  if (o.koruna) el('path', { d: 'M-26 -206 L-26 -236 L-13 -222 L0 -242 L13 -222 L26 -236 L26 -206Z', fill: '#f2c230', stroke: '#9a7410', 'stroke-width': 3 }, hlava);
  return g;
}

/** Kráva; smer 1 = hlavou doprava, -1 = doleva. */
function krava(rodic, id, x, y, s = 1, smer = 1) {
  const g = skupina(rodic, id, x, y, s);
  const t = el('g', { class: 'krava', transform: `scale(${smer},1)` }, g);
  const nohy = el('g', { class: 'nohy' }, t);
  for (const lx of [-45, -25, 25, 45]) el('rect', { x: lx - 5, y: -30, width: 10, height: 32, fill: '#fff', stroke: OBRYS, 'stroke-width': 3 }, nohy);
  el('ellipse', { cx: 0, cy: -50, rx: 65, ry: 35, fill: '#fff', stroke: OBRYS, 'stroke-width': 3 }, t);
  el('ellipse', { cx: -20, cy: -58, rx: 16, ry: 11, fill: '#7a4a2a' }, t);
  el('ellipse', { cx: 22, cy: -42, rx: 12, ry: 9, fill: '#7a4a2a' }, t);
  el('path', { d: 'M-62 -55 Q-85 -40 -78 -15', fill: 'none', stroke: OBRYS, 'stroke-width': 3 }, t);
  const h = el('g', { class: 'hlava' }, t);
  el('ellipse', { cx: 72, cy: -70, rx: 24, ry: 20, fill: '#fff', stroke: OBRYS, 'stroke-width': 3 }, h);
  el('ellipse', { cx: 88, cy: -62, rx: 12, ry: 9, fill: '#f4b6c2', stroke: OBRYS, 'stroke-width': 2 }, h);
  el('circle', { cx: 70, cy: -76, r: 7, fill: '#fff', stroke: OBRYS, 'stroke-width': 1.5 }, h);
  el('circle', { cx: 72, cy: -76, r: 3.5, fill: '#222', class: 'zornice' }, h);
  el('rect', { x: 62, y: -84, width: 16, height: 0, fill: '#fff', stroke: OBRYS, 'stroke-width': 1.5, class: 'vicko' }, h);
  el('path', { d: 'M58 -86 L52 -100 M84 -86 L90 -100', stroke: '#a58a5a', 'stroke-width': 5, 'stroke-linecap': 'round' }, h);
  return g;
}

function chalupa(rodic, id, x, y, s = 1) {
  const g = skupina(rodic, id, x, y, s);
  el('rect', { x: -110, y: -120, width: 220, height: 120, fill: '#b88a55', stroke: '#6b4520', 'stroke-width': 4 }, g);
  for (let i = 1; i < 6; i++) el('line', { x1: -110, y1: -120 + i * 20, x2: 110, y2: -120 + i * 20, stroke: '#8a6235', 'stroke-width': 2 }, g);
  el('path', { d: 'M-140 -112 L0 -220 L140 -112Z', fill: '#d9b45a', stroke: '#8a6a25', 'stroke-width': 4 }, g);
  for (let i = -6; i <= 6; i++) el('line', { x1: i * 20, y1: -114, x2: i * 4, y2: -205, stroke: '#b8923a', 'stroke-width': 2 }, g);
  el('rect', { x: -95, y: -92, width: 44, height: 40, fill: '#bfe3f2', stroke: '#5a3a1b', 'stroke-width': 3 }, g);
  el('line', { x1: -73, y1: -92, x2: -73, y2: -52, stroke: '#5a3a1b', 'stroke-width': 2 }, g);
  el('rect', { x: -10, y: -80, width: 52, height: 80, fill: '#3a2614' }, g);
  const dvere = el('rect', { x: -10, y: -80, width: 52, height: 80, fill: '#6b4423', stroke: '#3a2614', 'stroke-width': 3, class: 'dvere' }, g);
  el('rect', { x: -30, y: 0, width: 90, height: 8, fill: '#8a6a4a' }, g);
  void dvere;
  return g;
}

function plot(rodic, x, y, n = 6) {
  const g = skupina(rodic, null, x, y);
  el('line', { x1: -6, y1: -30, x2: n * 24, y2: -30, stroke: '#8a6a4a', 'stroke-width': 5 }, g);
  for (let i = 0; i <= n; i++) el('path', { d: `M${i * 24 - 5} 0 V-46 L${i * 24} -54 L${i * 24 + 5} -46 V0Z`, fill: '#c9a676', stroke: '#6b4520', 'stroke-width': 2 }, g);
  return g;
}

function strom(rodic, x, y, s = 1, zima = false) {
  const g = skupina(rodic, null, x, y, s);
  el('rect', { x: -10, y: -90, width: 20, height: 90, fill: '#7a5230' }, g);
  if (!zima) for (const [cx, cy, r] of [[0, -140, 55], [-35, -110, 40], [35, -110, 40]]) el('circle', { cx, cy, r, fill: '#5f9a3a', stroke: '#3f6a22', 'stroke-width': 3 }, g);
  else el('path', { d: 'M0 -90 L-30 -150 M0 -110 L28 -160 M0 -130 L-6 -175', stroke: '#7a5230', 'stroke-width': 7, 'stroke-linecap': 'round' }, g);
  return g;
}

/** Cedulka na kůlu. */
function cedule(rodic, id, x, y, text) {
  const g = skupina(rodic, id, x, y);
  const w = text.length * 15 + 40;
  el('rect', { x: -4, y: -120, width: 8, height: 120, fill: '#7a5a33' }, g);
  el('rect', { x: -w / 2, y: -150, width: w, height: 44, rx: 4, fill: '#f3e4c4', stroke: '#6b4520', 'stroke-width': 3 }, g);
  const t = el('text', { x: 0, y: -120, 'font-size': 26, 'text-anchor': 'middle', fill: '#333', 'font-weight': 'bold' }, g);
  t.textContent = text;
  return g;
}

/** Bublina s textem; vlastní střed v (x, y). */
function bublina(rodic, id, x, y, text, velikost = 44, barva = '#fff7d6', italic = false) {
  const g = skupina(rodic, id, x, y);
  const radky = text.split('\n');
  const w = Math.max(...radky.map(r => r.length)) * velikost * 0.55 + 50;
  const h = radky.length * velikost * 1.25 + velikost * 0.5;
  g.dataset.ram = 1;
  const ram = el('rect', { x: -w / 2, y: -h / 2, width: w, height: h, rx: 18, fill: barva, stroke: OBRYS, 'stroke-width': 4 }, g);
  radky.forEach((r, i) => {
    const t = el('text', { x: 0, y: -h / 2 + velikost * 0.25 + (i + 1) * velikost * 1.2 - velikost * 0.2, 'font-size': velikost, 'text-anchor': 'middle', fill: '#333', 'font-weight': 'bold', 'font-style': italic ? 'italic' : 'normal' }, g);
    t.textContent = r;
    const sirka = t.getComputedTextLength() + velikost;
    if (sirka > Number(ram.getAttribute('width'))) { ram.setAttribute('width', sirka); ram.setAttribute('x', -sirka / 2); }
  });
  gsap.set(g, { opacity: 0 });
  return g;
}

const KONTROLY = [];
/** Pro kontrola.mjs: v čase scény t má být střed prvku co nejdál tol px od středu kde (prvek nebo [x, y]). */
function cekam(t, co, kde, popis, tol = 25) { KONTROLY.push({ t, co, kde, popis, tol }); }
/** Pro kontrola.mjs: v čase scény t ještě (nebo už) nesmí být prvek vidět. */
function nevidet(t, co, popis) { if (t > 0) KONTROLY.push({ t, co, popis, nevidet: true }); }

/** Vloží do časové mapy [[čas v nahrávce, čas ve scéně]] pauzy [[čas v původní nahrávce, délka, sekundy scény]]: obraz stojí, nebo za pauzu přehraje dané sekundy scény. */
function sPauzami(casy, pauzy) {
  const scena = x => { for (let i = 1; i < casy.length; i++) if (x <= casy[i][0]) { const [a0, b0] = casy[i - 1], [a1, b1] = casy[i]; return b0 + (x - a0) * (b1 - b0) / (a1 - a0); } return casy[casy.length - 1][1]; };
  const posun = x => pauzy.filter(([p]) => p < x).reduce((s, [, d]) => s + d, 0);
  const out = casy.map(([a, b]) => [a + posun(a), b]);
  for (const [p, d, sc = 0] of pauzy) { const z = p + posun(p); out.push([z, scena(p)], [z + d, scena(p) + sc]); }
  return out.sort((x, y) => x[0] - y[0] || x[1] - y[1]);
}

const SIRKA_TITULKU = 1220;
/** Zalomí titulek do nejvýš dvou řádků a zmenší písmo, aby se vešel do pruhu dole; hlásí, co se nevejde. */
function zalom(el0, txt) {
  const zkus = el('text', { 'font-size': 28, x: -9999, y: -9999 }, el0.parentNode);
  const sirka = (s, v) => { zkus.setAttribute('font-size', v); zkus.textContent = s; return zkus.getComputedTextLength(); };
  let vysledek = null;
  for (const v of [28, 26, 24, 22, 20]) {
    if (sirka(txt, v) <= SIRKA_TITULKU) { vysledek = [[txt], v]; break; }
    const slova = txt.split(' ');
    let nej = null;
    for (let i = 1; i < slova.length; i++) {
      const r = [slova.slice(0, i).join(' '), slova.slice(i).join(' ')];
      const m = Math.max(sirka(r[0], v), sirka(r[1], v));
      if (m <= SIRKA_TITULKU && (!nej || m < nej[0])) nej = [m, r];
    }
    if (nej) { vysledek = [nej[1], v]; break; }
  }
  zkus.remove();
  if (!vysledek) { console.error('TITULEK SE NEVEJDE: ' + txt); vysledek = [[txt], 20]; }
  if (/(jedenáct|dvanáct|třináct|čtrnáct|patnáct|šestnáct|sedmnáct|osmnáct|devatenáct)\s+set\b|dva tisíce/i.test(txt)) console.error('TITULEK MÁ ROK SLOVY (psát číslicemi): ' + txt);
  return vysledek;
}
function vypis(el0, radky, vel) {
  while (el0.firstChild) el0.removeChild(el0.firstChild);
  el0.setAttribute('font-size', vel);
  radky.forEach((r, i) => { const s = document.createElementNS(NS, 'tspan'); s.setAttribute('x', 640); s.setAttribute('y', radky.length === 1 ? 690 : 672 + i * (vel + 4)); s.textContent = r; el0.appendChild(s); });
}

/** Letopočet vlevo dole na pergamenu, pořád na očích (jen díly z historie). Vrací { g, rok(t, text), pocitej(t, od, kam, d) }. */
function rokVRohu(svg, text) {
  const g = el('g', { id: 'rokVRohu' }, svg);
  gsap.set(g, { x: 24, y: 640 });
  el('path', { d: 'M8 0 Q0 0 0 10 V46 Q0 56 8 56 H140 Q148 56 148 46 V10 Q148 0 140 0Z', fill: '#f3e4bf', stroke: '#8a6a3a', 'stroke-width': 3 }, g);
  for (const x of [6, 142]) el('ellipse', { cx: x, cy: 28, rx: 7, ry: 30, fill: '#e2cc98', stroke: '#8a6a3a', 'stroke-width': 3 }, g);
  const t = el('text', { x: 74, y: 40, 'font-size': 32, 'text-anchor': 'middle', fill: '#5a3a1b', 'font-weight': 'bold' }, g);
  t.textContent = text;
  return {
    g,
    rok: (tl, cas, txt) => tl.set(t, { textContent: txt, attr: { 'font-size': txt.length > 8 ? 20 : 32 } }, cas),
    pocitej: (tl, cas, od, kam, d) => { const o = { v: od }; tl.to(o, { v: kam, duration: d, ease: 'none', onUpdate: () => { t.textContent = String(Math.round(o.v)); } }, cas); },
  };
}

/** Časová osa s pomocníky: rekni (titulek, jen s { titulky: true }), pop (objevení), pryc, chuze, mrk. */
function osa(titulekEl, { titulky = false } = {}) {
  const tl = gsap.timeline({ paused: true, defaults: { ease: 'power2.out' } });
  const prechody = [];
  return {
    tl,
    rekni: (t, txt) => {
      if (!titulky) return;
      const [radky, vel] = zalom(titulekEl, txt);
      tl.call(() => vypis(titulekEl, radky, vel), null, t);
    },
    pop: (t, co, d = 0.4) => tl.fromTo(co, { scale: 0, opacity: 1, transformOrigin: '50% 50%' }, { scale: 1, duration: d, ease: 'back.out(2)' }, t),
    ukaz: (t, co, d = 0.4) => { prechody.push([t, t + d]); return tl.to(co, { opacity: 1, duration: d }, t); },
    pryc: (t, co, d = 0.3) => { prechody.push([t, t + d]); return tl.to(co, { opacity: 0, duration: d }, t); },
    chuze: (t, co, x, d) => {
      tl.to(co, { x, duration: d, ease: 'power1.inOut' }, t);
      tl.to(co.querySelector('.telo, .krava'), { y: -8, duration: 0.15, repeat: Math.max(1, Math.round(d / 0.15) - 1), yoyo: true, ease: 'sine.inOut' }, t);
    },
    mrk: (t, krava) => tl.to(krava.querySelector('.vicko'), { attr: { height: 16 }, duration: 0.12, yoyo: true, repeat: 1 }, t),
    hotovo: (konec, casy) => {
      tl.set({}, {}, konec);
      const c = casy || [[0, 0], [konec, konec]];
      for (let i = 1; i < c.length; i++) {
        const b = c[i][1];
        if (c[i][0] > c[i - 1][0] && b === c[i - 1][1] && prechody.some(([z, k]) => z < b && b < k)) console.error(`PAUZA UPROSTŘED PŘECHODU: obraz stojí ve scéně v ${b.toFixed(2)} s, přechod dej až za pauzu`);
      }
      const mapa = x => { for (let i = 1; i < c.length; i++) if (x <= c[i][0]) { const [a0, b0] = c[i - 1], [a1, b1] = c[i]; return b0 + (x - a0) * (b1 - b0) / (a1 - a0); } return c[c.length - 1][1]; };
      window.DELKA = c[c.length - 1][0]; window.seek = x => { tl.seek(mapa(x), false); }; window.seekScena = x => { tl.seek(x, false); }; window.KONEC = konec; window.PRECHODY = prechody; tl.seek(0);
    },
  };
}
