/** Úvodní „živá pohlednice“ české vesnice. Vyžaduje kresba.js a gsap; volá se z <dil>/uvod.html. @param {{rod:string, dil:string}} t */
function uvod(t) {
  const svg = document.getElementById('s');
  const O = osa(document.getElementById('titulek'));
  const { tl, pop, pryc } = O;
  const D = 7;
  const kyv = (co, vlastnosti, doba, od = 0, pocet) => tl.to(co, { ...vlastnosti, duration: doba, yoyo: true, repeat: pocet ?? Math.floor((D - od) / doba) - 1, ease: 'sine.inOut' }, od);
  const sc = el('g', {}, svg);
  el('rect', { width: 1280, height: 720, fill: '#f3e6c4' }, sc);
  const obr = el('g', {}, sc);
  el('rect', { x: 40, y: 40, width: 1200, height: 640, rx: 18, fill: '#bfe0ef' }, obr);
  el('path', { d: 'M40 380 Q 240 320 470 365 T 900 345 T 1240 355 V680 H40Z', fill: '#a9d07a' }, obr);

  const mraky = el('g', { fill: '#fff' }, obr);
  el('ellipse', { cx: 230, cy: 110, rx: 66, ry: 24 }, mraky); el('ellipse', { cx: 276, cy: 98, rx: 44, ry: 26 }, mraky);
  el('ellipse', { cx: 1110, cy: 250, rx: 56, ry: 20 }, mraky);
  const ptaci = el('g', { fill: 'none', stroke: '#333', 'stroke-width': 3 }, obr);
  for (const [x, y] of [[120, 250], [155, 268], [190, 245]]) el('path', { d: `M${x - 12} ${y} q6 -8 12 0 q6 -8 12 0` }, ptaci);

  // kostel se zvonem a kněz s křížkem
  const kostel = skupina(obr, 'kostel', 980, 390, 0.75);
  el('rect', { x: -80, y: -110, width: 150, height: 110, fill: '#f2ede0', stroke: '#7a6a55', 'stroke-width': 3 }, kostel);
  el('path', { d: 'M-95 -105 L-5 -165 L85 -105Z', fill: '#b5533a', stroke: '#6b2e1e', 'stroke-width': 3 }, kostel);
  el('rect', { x: 70, y: -240, width: 64, height: 240, fill: '#f2ede0', stroke: '#7a6a55', 'stroke-width': 3 }, kostel);
  el('path', { d: 'M62 -238 L102 -330 L142 -238Z', fill: '#5a7a6a', stroke: '#2f4a3a', 'stroke-width': 3 }, kostel);
  el('path', { d: 'M102 -330 V-362 M90 -350 H114', stroke: '#c9a23a', 'stroke-width': 4 }, kostel);
  el('rect', { x: 84, y: -212, width: 36, height: 48, rx: 18, fill: '#4a3a2a' }, kostel);
  const zvon = skupina(kostel, 'zvon', 102, -206, 1);
  el('path', { d: 'M-12 30 Q-12 6 0 4 Q12 6 12 30Z', fill: '#d9a93a', stroke: '#8a6a1a', 'stroke-width': 2 }, zvon);
  el('rect', { x: -6, y: 0, width: 12, height: 5, fill: '#8a6a1a' }, zvon);
  el('rect', { x: -24, y: -60, width: 28, height: 60, rx: 14, fill: '#6b4423' }, kostel);
  const bim = bublina(obr, 'bim', 1150, 170, 'bim bam!', 24, '#fffbe8');
  const knez = postava(obr, 'knez', 905, 395, { saty: '#222', vlasy: '#888', nakrcnik: true }, 0.38);
  const kriz = el('path', { d: 'M0 -20 V20 M-12 -6 H12', stroke: '#c9a23a', 'stroke-width': 5, 'stroke-linecap': 'round' }, knez.querySelector('.vruce'));
  void kriz;

  // žebřiňák se senem na cestě za vsí
  el('path', { d: 'M40 345 Q 400 320 760 340', stroke: '#d9c49a', 'stroke-width': 10, fill: 'none' }, obr);
  const vuz = skupina(obr, 'vuz', 280, 342, 0.32);
  el('path', { d: 'M-80 -30 H80 L70 -10 H-70Z', fill: '#a07a4a', stroke: '#5a3a1b', 'stroke-width': 3 }, vuz);
  el('path', { d: 'M-75 -30 Q-80 -110 0 -115 Q80 -110 75 -30Z', fill: '#e2c26a', stroke: '#a8862e', 'stroke-width': 3 }, vuz);
  for (const kx of [-50, 50]) { el('circle', { cx: kx, cy: -6, r: 16, fill: 'none', stroke: '#5a3a1b', 'stroke-width': 4 }, vuz); }
  const tahoun = krava(obr, null, 345, 346, 0.24, 1);
  // zadní řada chalup
  chalupa(obr, null, 190, 430, 0.5);
  chalupa(obr, null, 470, 420, 0.48);
  chalupa(obr, null, 720, 430, 0.5);
  el('path', { d: 'M40 450 Q 300 420 640 450 T 1240 440 V680 H40Z', fill: '#8bbf5c' }, obr);
  // potok s kachnami a nosič vody
  el('path', { d: 'M40 478 Q 200 465 360 480 T 640 482 L640 500 Q 480 495 360 500 T 40 498Z', fill: '#7cc0e0', stroke: '#4f90b0', 'stroke-width': 2 }, obr);
  const kachny = [];
  for (const x of [420, 470, 520]) { const k = skupina(obr, null, x, 490, 0.45); el('ellipse', { cx: 0, cy: -10, rx: 20, ry: 11, fill: '#f4f4f0', stroke: '#555', 'stroke-width': 2 }, k); el('circle', { cx: 16, cy: -22, r: 8, fill: '#3a7a4a', stroke: '#555', 'stroke-width': 2 }, k); el('path', { d: 'M23 -22 l9 3 l-9 3Z', fill: '#f2a020' }, k); kachny.push(k); }
  const nosic = postava(obr, 'nosic', 600, 520, { kosile: '#e9dfc6', kalhoty: '#5a4a3a', vlasy: '#3a2614', klobouk: 'hlava' }, 0.32);
  const dzber = el('path', { d: 'M-16 0 H16 L12 30 H-12Z', fill: '#a07a4a', stroke: '#5a3a1b', 'stroke-width': 3 }, nosic.querySelector('.vruce'));
  void dzber;
  // přední chalupy a zahrada
  chalupa(obr, null, 280, 560, 0.75);
  const hrnec = skupina(obr, 'hrnec', 395, 515, 1);
  el('path', { d: 'M-14 0 Q-18 -26 0 -28 Q18 -26 14 0Z', fill: '#b5533a', stroke: '#6b2e1e', 'stroke-width': 2 }, hrnec);
  plot(obr, 380, 560, 5);
  const strepy = el('g', { fill: '#b5533a', stroke: '#6b2e1e', 'stroke-width': 1.5 }, obr);
  for (const [x, r] of [[-12, -30], [0, 10], [12, 40]]) el('path', { d: `M${395 + x} 512 l8 -6 l6 10Z`, transform: `rotate(${r} ${395 + x} 512)` }, strepy);
  gsap.set(strepy, { opacity: 0 });
  chalupa(obr, null, 860, 570, 0.72);
  const okno = skupina(obr, 'kocka', 804, 520, 1);
  el('ellipse', { cx: 0, cy: 0, rx: 14, ry: 9, fill: '#555' }, okno); el('circle', { cx: 12, cy: -7, r: 7, fill: '#555' }, okno);
  el('path', { d: 'M8 -12 l2 -7 l4 5 M14 -12 l3 -6 l3 6', fill: '#555', stroke: '#555', 'stroke-width': 2 }, okno);
  const klobasa = el('path', { d: 'M18 -4 q10 -6 20 0', stroke: '#a0442a', 'stroke-width': 6, 'stroke-linecap': 'round', fill: 'none' }, okno);
  gsap.set(klobasa, { opacity: 0 });
  const zahon = skupina(obr, 'zahon', 1100, 650, 1);
  el('rect', { x: -95, y: -40, width: 190, height: 42, rx: 6, fill: '#7a5230' }, zahon);
  for (let i = -3; i <= 3; i++) el('path', { d: `M${i * 26} -30 l-6 -14 M${i * 26} -30 l6 -14`, stroke: '#4f8a2a', 'stroke-width': 4 }, zahon);
  const seno = skupina(obr, 'seno', 1170, 470, 0.7);
  el('path', { d: 'M-70 0 Q-70 -120 0 -130 Q70 -120 70 0Z', fill: '#e2c26a', stroke: '#a8862e', 'stroke-width': 3 }, seno);
  const str = strom(obr, 115, 560, 0.85);

  // prase v záhonu
  const prase = skupina(obr, 'prase', 1080, 640, 0.55);
  el('ellipse', { cx: 0, cy: -40, rx: 55, ry: 34, fill: '#f2a7b5', stroke: '#8a4a5a', 'stroke-width': 3 }, prase);
  for (const lx of [-30, 20]) el('rect', { x: lx, y: -14, width: 12, height: 16, fill: '#f2a7b5', stroke: '#8a4a5a', 'stroke-width': 2 }, prase);
  el('ellipse', { cx: -60, cy: -42, rx: 10, ry: 12, fill: '#e98fa2', stroke: '#8a4a5a', 'stroke-width': 2 }, prase);
  for (const ny of [-46, -38]) el('circle', { cx: -62, cy: ny, r: 2, fill: '#8a4a5a' }, prase);
  el('path', { d: 'M-34 -70 l-6 -16 l16 8Z', fill: '#e98fa2', stroke: '#8a4a5a', 'stroke-width': 2 }, prase);
  el('circle', { cx: -40, cy: -52, r: 3, fill: '#222' }, prase);
  el('path', { d: 'M54 -46 q14 -6 8 6 q-6 8 6 4', fill: 'none', stroke: '#8a4a5a', 'stroke-width': 3 }, prase);

  // krávy
  const k1 = krava(obr, 'uk1', 600, 600, 0.55, 1);
  // sedlák s rýčem
  const sedlak = postava(obr, 'sedlak', 160, 660, { kosile: '#e9dfc6', vesta: '#7a3a2a', kalhoty: '#3a3a3a', puncochy: '#eee', vlasy: '#6b4a2b', klobouk: 'hlava' }, 0.5);
  const ryc = el('g', {}, obr);
  el('line', { x1: 0, y1: 0, x2: 0, y2: 45, stroke: '#7a5230', 'stroke-width': 5 }, ryc);
  el('path', { d: 'M-9 45 H9 L6 62 H-6Z', fill: '#888', stroke: '#444', 'stroke-width': 2 }, ryc);
  gsap.set(ryc, { x: 174, y: 615, rotation: 15, transformOrigin: '50% 0%' });
  // děti s míčem
  const dite1 = postava(obr, 'dite1', 470, 665, { kosile: '#f0d060', kalhoty: '#4a6a9a', vlasy: '#c98a3a' }, 0.33);
  const dite2 = postava(obr, 'dite2', 560, 668, { saty: '#7aa0d0', vlasy: '#5a3a1b' }, 0.33);
  const mic = el('circle', { cx: 0, cy: 0, r: 9, fill: '#d04a3a', stroke: '#7a2a1a', 'stroke-width': 2 }, obr);
  gsap.set(mic, { x: 490, y: 600 });
  // kluci honí kachnu
  const kachna = skupina(obr, 'kachna', 700, 668, 0.7);
  el('ellipse', { cx: 0, cy: -16, rx: 22, ry: 14, fill: '#fff', stroke: '#555', 'stroke-width': 2 }, kachna);
  el('circle', { cx: 18, cy: -30, r: 9, fill: '#fff', stroke: '#555', 'stroke-width': 2 }, kachna);
  el('path', { d: 'M26 -30 l10 3 l-10 3Z', fill: '#f2a020' }, kachna);
  const kluk1 = postava(obr, 'kluk1', 640, 672, { kosile: '#d07a4a', kalhoty: '#3a3a3a', vlasy: '#3a2614' }, 0.32);
  const kluk2 = postava(obr, 'kluk2', 600, 674, { kosile: '#6a9a5a', kalhoty: '#3a3a3a', vlasy: '#e0c070' }, 0.3);

  const koza = skupina(obr, 'koza', 1000, 575, 0.5);
  el('ellipse', { cx: 0, cy: -40, rx: 42, ry: 22, fill: '#e8e2d4', stroke: '#555', 'stroke-width': 3 }, koza);
  for (const lx of [-30, -16, 18, 30]) el('rect', { x: lx - 3, y: -22, width: 7, height: 24, fill: '#e8e2d4', stroke: '#555', 'stroke-width': 2 }, koza);
  const kozHl = skupina(koza, null, -44, -58, 1);
  el('ellipse', { cx: 0, cy: 0, rx: 13, ry: 16, fill: '#e8e2d4', stroke: '#555', 'stroke-width': 3 }, kozHl);
  el('path', { d: 'M-4 -14 q-8 -14 -2 -20 M4 -14 q8 -14 2 -20', fill: 'none', stroke: '#8a7a5a', 'stroke-width': 3 }, kozHl);
  el('path', { d: 'M-4 14 l4 12 l4 -12', fill: '#e8e2d4', stroke: '#555', 'stroke-width': 2 }, kozHl);
  el('circle', { cx: -5, cy: -2, r: 2.5, fill: '#222' }, kozHl);
  const dojicka = postava(obr, 'dojicka', 1050, 590, { saty: '#5f8a9a', vlasy: '#6b4a2b' }, 0.32);
  el('path', { d: 'M1036 590 h28 l-4 -14 h-20Z', fill: '#a07a4a' }, obr);
  const babka1 = postava(obr, 'babka1', 700, 548, { saty: '#6a5a7a', vlasy: '#ccc' }, 0.33);
  const babka2 = postava(obr, 'babka2', 745, 548, { saty: '#7a6a4a', vlasy: '#ddd' }, 0.33);
  for (const [b, dx] of [[babka1, -60], [babka2, 60]]) el('path', { d: `M${dx > 0 ? 20 : -50} -150 h30 l-4 70 h-22Z`, fill: '#c9a676', stroke: '#6b4520', 'stroke-width': 3 }, b.querySelector('.telo'));
  const kec = bublina(obr, 'kec', 722, 470, '…a ta naše…', 16, '#fffbe8');
  const kluk = postava(obr, 'kluk_strom', 115, 470, { kosile: '#d0a040', kalhoty: '#4a4a4a', vlasy: '#3a2614' }, 0.3);
  const korunaStromu = el('g', {}, obr);
  for (const [cx, cy, r] of [[0, -140, 55], [-35, -110, 40], [35, -110, 40]]) el('circle', { cx: 115 + cx * 0.85, cy: 560 + cy * 0.85, r: r * 0.85, fill: '#5f9a3a', stroke: '#3f6a22', 'stroke-width': 3 }, korunaStromu);
  gsap.set(kluk, { y: 520 });
  const cap = skupina(obr, 'cap', 1260, 250, 0.6);
  el('ellipse', { cx: 0, cy: 0, rx: 34, ry: 10, fill: '#fff', stroke: '#555', 'stroke-width': 2 }, cap);
  el('path', { d: 'M-34 0 l-26 4 l26 2Z', fill: '#e8553a' }, cap);
  const kridla = el('path', { d: 'M-10 0 Q10 -40 40 -30 Q20 -10 10 0Z', fill: '#fff', stroke: '#222', 'stroke-width': 2 }, cap);
  el('rect', { x: 40, y: 40, width: 1200, height: 640, rx: 18, fill: 'none', stroke: '#8a6a3a', 'stroke-width': 10 }, sc);
  const pruh = el('g', {}, sc);
  el('rect', { x: 330, y: 70, width: 620, height: 140, rx: 14, fill: '#fff7e0', stroke: '#8a6a3a', 'stroke-width': 5 }, pruh);
  const r1 = el('text', { x: 640, y: 128, 'font-size': 44, 'text-anchor': 'middle', fill: '#5a3a1b', 'font-weight': 'bold' }, pruh); r1.textContent = t.rod;
  const r2 = el('text', { x: 640, y: 180, 'font-size': 32, 'text-anchor': 'middle', fill: '#5a3a1b' }, pruh); r2.textContent = t.dil;
  gsap.set(pruh, { opacity: 0 });

  tl.to(mraky, { x: 60, duration: D, ease: 'none' }, 0);
  tl.to(ptaci, { x: 300, y: -40, duration: D, ease: 'none' }, 0);
  kyv(str, { rotation: 2.5, transformOrigin: '50% 100%' }, 0.9);
  kyv(seno, { skewX: 3, transformOrigin: '50% 100%' }, 1.1);
  kyv(zvon, { rotation: 25, transformOrigin: '50% 0%' }, 0.45);
  pop(0.6, bim, 0.3); pryc(3.2, bim); pop(4.4, bim, 0.3);
  tl.to(knez.querySelector('.ruka'), { rotation: -110, svgOrigin: '26 -148', duration: 0.4, yoyo: true, repeat: 13, ease: 'sine.inOut' }, 0.2);
  kyv(k1.querySelector('.hlava'), { y: 4 }, 0.25);
  kyv(ryc, { rotation: -25, y: 622 }, 0.6);
  kyv(sedlak.querySelector('.telo'), { rotation: 6, transformOrigin: '50% 100%' }, 0.6);
  kyv(prase, { rotation: 3, transformOrigin: '50% 100%' }, 0.8);
  kyv(dite1, { y: 645 }, 0.35, 0, 7);
  kyv(dite2, { y: 648 }, 0.35, 0.35, 7);
  tl.to(mic, { x: 545, y: 590, duration: 0.7, ease: 'sine.inOut', yoyo: true, repeat: 3 }, 0);
  tl.to(mic, { x: 395, y: 500, duration: 0.6, ease: 'power1.out' }, 2.8);
  tl.to(hrnec, { opacity: 0, duration: 0.05 }, 3.4);
  tl.set(strepy, { opacity: 1 }, 3.4);
  tl.to(strepy.children, { y: 45, x: i => (i - 1) * 18, rotation: i => (i - 1) * 90, duration: 0.5, ease: 'bounce.out' }, 3.4);
  tl.to(mic, { x: 420, y: 650, duration: 0.6, ease: 'bounce.out' }, 3.4);
  tl.to([dite1, dite2], { x: '-=60', duration: 0.5, ease: 'power2.in' }, 3.7);
  tl.to(kachna, { x: 980, duration: D, ease: 'none' }, 0);
  kyv(kachna, { y: 660 }, 0.18);
  tl.to(kluk1, { x: 900, duration: D, ease: 'none' }, 0);
  tl.to(kluk2, { x: 860, duration: D, ease: 'none' }, 0);
  kyv([kluk1.querySelector('.telo'), kluk2.querySelector('.telo')], { y: -10 }, 0.2);
  tl.set(klobasa, { opacity: 1 }, 4.2);
  tl.to(okno, { x: 700, y: 585, duration: 1.4, ease: 'power1.in' }, 4.6);
  tl.to(vuz, { x: 600, duration: D, ease: 'none' }, 0);
  tl.to(tahoun, { x: 665, duration: D, ease: 'none' }, 0);
  kachny.forEach((k, i) => { tl.to(k, { x: `+=${60 - i * 20}`, duration: D, ease: 'none' }, 0); kyv(k, { y: 486 }, 0.5, i * 0.2); });
  tl.to(nosic, { x: 680, duration: D, ease: 'none' }, 0);
  kyv(nosic.querySelector('.telo'), { y: -6 }, 0.25);
  kyv(kozHl, { rotation: 10 }, 0.4);
  kyv(dojicka.querySelector('.ruka'), { rotation: 25, svgOrigin: '26 -148' }, 0.2);
  kyv(dojicka.querySelector('.rukaZ'), { rotation: -25, svgOrigin: '-26 -148' }, 0.2, 0.2);
  kyv(babka1.querySelector('.hlava'), { rotation: 8, transformOrigin: '50% 100%' }, 0.3);
  kyv(babka2.querySelector('.hlava'), { rotation: -8, transformOrigin: '50% 100%' }, 0.4, 0.15);
  pop(1.6, kec, 0.3); pryc(3.6, kec); pop(4.8, kec, 0.3);
  tl.to(kluk, { y: 438, duration: 0.4 }, 0.8); tl.to(kluk, { y: 520, duration: 0.4 }, 1.8);
  tl.to(kluk, { y: 430, duration: 0.4 }, 3.4); tl.to(kluk, { y: 520, duration: 0.4 }, 4.3);
  tl.to(kluk, { y: 425, duration: 0.4 }, 5.4);
  tl.to(cap, { x: -120, y: 210, duration: D, ease: 'none' }, 0);
  kyv(kridla, { scaleY: -1, transformOrigin: '50% 100%' }, 0.3);
  pop(1.2, pruh, 0.5);
  tl.to(sc, { opacity: 0, duration: 0.6 }, D - 0.6);
  O.hotovo(D);
}
