// Kreslená postava v oblečení doby (SVG) pro stránku osoby bez fotografie. Vždy stejná pro stejnou osobu.
// Je to obecná ilustrace podle roku, pohlaví a řemesla, NE podoba člověka – stránka to pod obrázkem píše.
// Kroje jsou zjednodušené běžné oblečení venkova a malých měst v českých zemích, ne kroj určitého kraje.

export const KROJE = [   // od roku → klíč oblečení
  [0, 'k1'], [1650, 'k2'], [1742, 'k3'], [1816, 'k4'], [1866, 'k5'], [1919, 'k6'], [1946, 'k7'],
];
export const krojRoku = (rok) => KROJE.filter(([od]) => rok >= od).at(-1)[1];

/** Co drží v ruce: jen podle doloženého povolání (slova z povolani.js), jinak nic. */
const NACINI = [
  ['kladivo', /kovář|kovárn|zámečn|podkov/], ['pytel', /mlyn|pekař/], ['sekera', /tesař|truhlář|kolář|sekern|bednář|dřevorub/],
  ['hul', /šafář|ovčák|pastýř|slouh|pastev|pasák/], ['kniha', /učitel|písař|kantor|kostelník|kněz|farář|rychtář|úředn/],
  ['hrabe', /sedl|selk|rolní|podruh|domk|chalup|zahradn|hospodář|láník|gruntov|kmeť|nádeník|čeled|pachol|děvečk/],
];
export function nacini(povolani) {
  for (const t of povolani) for (const [k, rx] of NACINI) if (rx.test(String(t).toLowerCase())) return k;
  return null;
}

const hash = (s) => { let h = 2166136261; for (const c of String(s)) h = Math.imul(h ^ c.codePointAt(0), 16777619); return h >>> 0; };
const VLASY = ['#4a3426', '#6b4a2f', '#33261e', '#8a6a44', '#5a3d2a'];
const PLET = ['#ecc7a4', '#e6bd98', '#f0cfae'];
const BARVY = {   // hlavní oděv, vesta nebo živůtek, sukně nebo kalhoty, šátek
  k1: [['#7a6248', '#8a7455', '#5f4d3b', '#efe7d8'], ['#6d6a58', '#7f7a62', '#54503f', '#f1eadc'], ['#7d5a48', '#946f58', '#5a4a3e', '#ece4d4']],
  k2: [['#6b5a44', '#8d4a3a', '#54483a', '#efe7d8'], ['#5d6152', '#7c6a3f', '#4d4a40', '#f1eadc'], ['#73503d', '#4f6270', '#574a3c', '#ece4d4']],
  k3: [['#3f5168', '#9c3f35', '#c9b187', '#f6f1e6'], ['#5b4636', '#3e6a52', '#bfa67c', '#f6f1e6'], ['#4a5a45', '#b0752f', '#c4ad86', '#f6f1e6']],
  k4: [['#34435c', '#a23c33', '#3f3a36', '#b03a34'], ['#4b3a30', '#2f6350', '#4a4237', '#c25a3a'], ['#3b4b40', '#7a4a6b', '#3d3b3a', '#9f3b45']],
  k5: [['#3a3734', '#5d5348', '#403c39', '#6d3b36'], ['#444a52', '#5b5f63', '#3a3f46', '#4a5a72'], ['#4a3d33', '#6a5845', '#453b33', '#7a5a3c']],
  k6: [['#5a5f66', '#6d7278', '#4a4f56', '#7c4a4a'], ['#6a5a48', '#7d6c58', '#574a3c', '#4d6b6a'], ['#4d5748', '#66705f', '#454d42', '#8a6a3a']],
  k7: [['#4f6a86', '#7f95aa', '#4b4f57', '#b5533c'], ['#7a5a48', '#a08a70', '#54504a', '#3f7d72'], ['#5d6b4c', '#8b9670', '#4a4d49', '#8a4f74']],
};
const C = '#3a2d22';   // obrys
const p = (d, f, x = '') => `<path d="${d}" fill="${f}" ${x}/>`;
const knofliky = (x, y0, y1, n, f = '#d9c48c') => Array.from({ length: n }, (_, i) => `<circle cx="${x}" cy="${y0 + ((y1 - y0) * i) / (n - 1)}" r="1.9" fill="${f}" stroke="none"/>`).join('');

function hlava(plet, vlasy, muz, kroj) {
  const dlouhe = muz && (kroj === 'k2' || kroj === 'k3');
  const zadni = dlouhe ? p('M81 52 Q78 84 84 88 L116 88 Q122 84 119 52 Z', vlasy)
    : !muz && (kroj === 'k6' || kroj === 'k7') ? p('M79 50 Q74 74 84 79 L116 79 Q126 74 121 50 Q118 30 100 30 Q82 30 79 50 Z', vlasy) : '';
  const vousy = muz && kroj === 'k1' ? p('M86 60 Q88 82 100 83 Q112 82 114 60 Q107 68 100 66 Q93 68 86 60 Z', vlasy)
    : muz && (kroj === 'k5' || kroj === 'k4') ? p('M90 66 Q95 61 100 64 Q105 61 110 66 Q104 69 100 67 Q96 69 90 66 Z', vlasy, 'stroke-width=".8"') : '';
  return `${zadni}${p('M93 70 L93 90 Q100 96 107 90 L107 70 Z', plet)}
    <ellipse cx="100" cy="54" rx="16.5" ry="20" fill="${plet}"/>
    ${muz && kroj !== 'k1' || !muz ? p('M83.5 52 Q84 34 100 34 Q116 34 116.5 52 Q112 42 100 42 Q88 42 83.5 52 Z', vlasy, 'stroke="none"') : ''}
    <g fill="${C}" stroke="none"><circle cx="93.5" cy="55" r="1.5"/><circle cx="106.5" cy="55" r="1.5"/></g>
    <g fill="none" stroke-width="1.1"><path d="M90 50.500 Q93 49 96 50.500 M104 50.500 Q107 49 110 50.500 M100 56 L98.500 61 L101 61"/>${muz && kroj === 'k1' ? '' : '<path d="M96 67.500 Q100 69.500 104 67.500" stroke="#a5574a"/>'}</g>${vousy}`;
}

const klobouk = {
  k1: (b) => p('M62 40 Q100 52 138 40 Q136 34 118 33 Q116 12 100 12 Q84 12 82 33 Q64 34 62 40 Z', b) + p('M82 33 Q100 39 118 33 L117.500 28 Q100 33 82.500 28 Z', '#2f261f'),
  k2: (b) => p('M60 38 Q100 52 140 38 Q134 32 117 33 Q115 17 100 17 Q85 17 83 33 Q66 32 60 38 Z', b),
  k3: (b) => p('M64 30 Q82 44 100 42 Q118 44 136 30 Q130 24 120 27 Q112 14 100 18 Q88 14 80 27 Q70 24 64 30 Z', b) + '<path d="M64 30 Q82 38 100 28 Q118 38 136 30" fill="none" stroke="#cdb37a" stroke-width="1.6"/>',
  k4: (b) => p('M70 38 Q100 47 130 38 Q128 34 117 34 L114 10 Q100 6 86 10 L83 34 Q72 34 70 38 Z', b) + p('M83 34 Q100 40 117 34 L116.300 28 Q100 33 83.700 28 Z', '#8a3b32'),
  k5: (b) => p('M74 38 Q100 46 126 38 Q124 34 116 34 Q116 18 104 19 Q100 22 96 19 Q84 18 84 34 Q76 34 74 38 Z', b) + p('M84 34 Q100 39 116 34 L115.800 30 Q100 34 84.200 30 Z', '#211c18'),
  k6: (b) => p('M80 40 Q78 24 100 23 Q124 23 121 39 Q100 34 80 40 Z', b) + p('M79 40 Q100 33 122 39 Q123 43 116 43 Q100 38 86 43 Q78 44 79 40 Z', b),
  k7: () => '',
};

function muz(k, b, plet) {
  const [kabat, vesta, kalhoty, satek] = b;
  const pun = '#efe9dc', bota = '#33271f';
  const ruce = (r, konec = 186) => p(`M72 96 Q58 104 55 140 L53 ${konec} L66 ${konec} L70 142 L78 118 Z`, r) + p(`M128 96 Q142 104 145 140 L147 ${konec} L134 ${konec} L130 142 L122 118 Z`, r)
    + `<ellipse cx="59.500" cy="${konec + 7}" rx="6.500" ry="8.500" fill="${plet}"/><ellipse cx="140.500" cy="${konec + 7}" rx="6.500" ry="8.500" fill="${plet}"/>`;
  const bohaK = (barva, sirka = 0) => p(`M76 170 L${72 - sirka} 246 Q84 252 95 246 L99 186 L101 186 L105 246 Q116 252 ${128 + sirka} 246 L124 170 Z`, barva);
  const puncochy = p('M77 246 L79 322 L93 322 L94 246 Z', pun) + p('M106 246 L107 322 L121 322 L123 246 Z', pun);
  const strevice = (prezka) => p('M78 318 Q68 334 66 338 L94 338 L94 318 Z', bota) + p('M122 318 Q132 334 134 338 L106 338 L106 318 Z', bota)
    + (prezka ? '<g fill="#cdb37a" stroke="none"><rect x="78" y="324" width="8" height="5" rx="1"/><rect x="114" y="324" width="8" height="5" rx="1"/></g>' : '');
  const holinky = p('M75 238 L77 322 Q68 332 67 338 L95 338 L96 238 Z', bota) + p('M125 238 L123 322 Q132 332 133 338 L105 338 L104 238 Z', bota);
  const dlouhe = p('M76 170 L74 328 L95 328 L99 192 L101 192 L105 328 L126 328 L124 170 Z', kalhoty) + p('M74 326 Q66 334 65 338 L95 338 L95 326 Z', bota) + p('M126 326 Q134 334 135 338 L105 338 L105 326 Z', bota);
  const kosile = p('M76 92 L74 178 L126 178 L124 92 Q100 82 76 92 Z', pun);
  if (k === 'k1') return puncochy + strevice(false) + bohaK(kalhoty, 5) + ruce(kabat)
    + p('M74 94 Q100 84 126 94 L128 150 L136 190 Q100 200 64 190 L72 150 Z', kabat) + p('M71 148 L129 148 L130 157 L70 157 Z', '#40322a') + knofliky(100, 104, 142, 5)
    + p('M84 88 Q100 96 116 88 L122 102 L103 104 L100 98 L97 104 L78 102 Z', satek);
  if (k === 'k2') return puncochy + strevice(true) + bohaK(kalhoty, 3) + kosile + p('M80 98 L78 196 L122 196 L120 98 Z', vesta) + knofliky(100, 106, 188, 8)
    + ruce(kabat) + p('M72 94 L90 88 L88 150 L80 236 Q66 238 56 230 L70 150 Z', kabat) + p('M128 94 L110 88 L112 150 L120 236 Q134 238 144 230 L130 150 Z', kabat)
    + p('M50 172 L68 172 L68 186 L50 186 Z', kabat) + p('M132 172 L150 172 L150 186 L132 186 Z', kabat) + p('M92 86 L108 86 L106 108 L100 112 L94 108 Z', satek);
  if (k === 'k3') return puncochy + strevice(true) + bohaK(kalhoty) + kosile + p('M80 96 L79 182 L100 188 L121 182 L120 96 Z', vesta) + knofliky(94, 106, 178, 8) + knofliky(106, 106, 178, 8)
    + ruce(kabat) + p('M72 94 L88 87 L82 150 L70 238 Q60 238 54 230 L70 150 Z', kabat) + p('M128 94 L112 87 L118 150 L130 238 Q140 238 146 230 L130 150 Z', kabat)
    + p('M90 86 Q100 92 110 86 L112 94 Q100 102 88 94 Z', '#2f2a28');
  if (k === 'k4') return bohaK(kalhoty) + holinky + kosile + p('M80 96 L79 168 L121 168 L120 96 Z', vesta) + knofliky(95, 108, 162, 6) + knofliky(105, 108, 162, 6)
    + ruce(kabat) + p('M72 94 L88 87 L86 130 L80 184 L68 180 L71 140 Z', kabat) + p('M128 94 L112 87 L114 130 L120 184 L132 180 L129 140 Z', kabat)
    + p('M88 86 Q100 93 112 86 L113 95 L103 99 L108 112 L100 108 L92 112 L97 99 L87 95 Z', satek);
  if (k === 'k5') return dlouhe + kosile + p('M82 98 L80 170 L120 170 L118 98 L100 122 Z', vesta) + knofliky(100, 128, 164, 5, '#b9a67c')
    + '<path d="M100 146 Q110 156 118 146" fill="none" stroke="#cdb37a" stroke-width="1.500"/>'
    + ruce(kabat) + p('M72 94 L90 87 L92 126 L82 206 L66 202 L71 140 Z', kabat) + p('M128 94 L110 87 L108 126 L118 206 L134 202 L129 140 Z', kabat) + p('M93 90 L107 90 L103 98 L97 98 Z', satek);
  if (k === 'k6') return dlouhe + kosile + p('M97 98 L103 98 L105 138 L100 146 L95 138 Z', satek) + ruce(kabat)
    + p('M72 94 L90 87 L99 142 L99 204 Q80 208 67 202 L71 140 Z', kabat) + p('M128 94 L110 87 L101 142 L101 204 Q120 208 133 202 L129 140 Z', kabat)
    + p('M90 87 L78 104 L86 112 L98 140 Z', vesta) + p('M110 87 L122 104 L114 112 L102 140 Z', vesta) + knofliky(103, 152, 172, 2, '#2f2a26') + p('M91 87 L100 98 L109 87 L111 93 L100 104 L89 93 Z', '#f4efe4');
  return dlouhe + ruce(kabat) + p('M72 94 Q100 84 128 94 L130 140 L130 186 Q100 192 70 186 L70 140 Z', kabat)   // k7: košile a kšandové kalhoty
    + p('M80 132 L120 132 L124 190 L76 190 Z', kalhoty) + p('M80 132 L78 92 L85 90 L88 132 Z', kalhoty) + p('M120 132 L122 92 L115 90 L112 132 Z', kalhoty)
    + p('M90 144 L110 144 L109 160 L91 160 Z', kalhoty) + p('M88 87 L100 100 L112 87 L118 95 L104 108 L100 102 L96 108 L82 95 Z', vesta);
}

function zena(k, b, plet) {
  const [kabat, zivutek, , satek] = b;
  const pun = '#f3ede1', bota = '#33271f', zastera = k === 'k5' ? '#cfc7ba' : k === 'k4' ? '#e6dcc6' : '#ebe3d3';
  const strevice = p('M84 322 Q74 334 73 338 L97 338 L97 322 Z', bota) + p('M116 322 Q126 334 127 338 L103 338 L103 322 Z', bota);
  const nohy = (od) => p(`M85 ${od} L86 326 L96 326 L97 ${od} Z`, pun) + p(`M103 ${od} L104 326 L114 326 L115 ${od} Z`, pun);
  const rukav = (r, konec = 184, siroky = 0) => p(`M75 96 Q${60 - siroky} 104 ${57 - siroky} 140 L55 ${konec} L67 ${konec} L${71 + siroky / 2} 142 L80 118 Z`, r)
    + p(`M125 96 Q${140 + siroky} 104 ${143 + siroky} 140 L145 ${konec} L133 ${konec} L${129 - siroky / 2} 142 L120 118 Z`, r);
  const dlane = (y) => `<ellipse cx="60.500" cy="${y}" rx="6" ry="8" fill="${plet}"/><ellipse cx="139.500" cy="${y}" rx="6" ry="8" fill="${plet}"/>`;
  const sukne = (barva, dole, sirka) => p(`M80 152 Q${70 - sirka / 3} 190 ${66 - sirka} ${dole} Q100 ${dole + 10} ${134 + sirka} ${dole} Q${130 + sirka / 3} 190 120 152 Z`, barva);
  const zast = (dole, sirka = 0) => p(`M85 153 Q${80 - sirka / 2} 200 ${78 - sirka} ${dole} Q100 ${dole + 7} ${122 + sirka} ${dole} Q${120 + sirka / 2} 200 115 153 Z`, zastera) + p('M80 149 L120 149 L120 156 L80 156 Z', zastera);
  const trup = (barva) => p('M77 94 Q100 86 123 94 L120 128 L121 154 L79 154 L80 128 Z', barva);
  if (k === 'k1') return strevice + sukne(kabat, 322, 12) + zast(304, 2) + rukav(pun, 178, 5) + dlane(185) + trup(zivutek) + '<path d="M95 104 L105 112 M105 104 L95 112 M95 116 L105 124 M105 116 L95 124 M95 128 L105 136 M105 128 L95 136" fill="none" stroke="#efe7d8" stroke-width="1.400"/>' + p('M84 90 Q100 104 116 90 L112 88 Q100 94 88 88 Z', pun);
  if (k === 'k2') return strevice + sukne(zivutek, 316, 14) + zast(298, 4) + rukav(kabat) + dlane(191) + p('M77 94 Q100 86 123 94 L120 130 L132 172 Q100 182 68 172 L80 130 Z', kabat) + knofliky(100, 106, 160, 6) + p('M80 92 Q100 82 120 92 L104 122 L100 114 L96 122 Z', satek);
  if (k === 'k3') return nohy(296) + strevice + sukne(kabat, 302, 18) + zast(290, 8) + rukav(pun, 150, 9) + p('M56 150 L68 150 L66 184 L57 184 Z', plet) + p('M144 150 L132 150 L134 184 L143 184 Z', plet) + dlane(190)
    + trup(zivutek) + '<path d="M94 122 L106 129 M106 122 L94 129 M94 133 L106 140 M106 133 L94 140" fill="none" stroke="#f6f1e6" stroke-width="1.400"/>' + p('M76 96 Q88 86 93 88 L100 96 L107 88 Q112 86 124 96 L106 124 L100 118 L94 124 Z', satek);
  if (k === 'k4') return nohy(290) + strevice + sukne(kabat, 298, 22) + zast(286, 10) + '<path d="M72 280 Q100 288 128 280" fill="none" stroke="#a23c33" stroke-width="2" stroke-dasharray="3 3"/>' + rukav(pun, 172, 7) + dlane(180) + trup(zivutek)
    + p('M74 96 Q88 85 94 88 L100 100 L106 88 Q112 85 126 96 L116 120 L104 146 L96 146 L84 120 Z', satek) + '<path d="M80 100 L98 142 M120 100 L102 142" fill="none" stroke="#f1dcae" stroke-width="1.300" stroke-dasharray="2 3"/>';
  if (k === 'k5') return strevice + sukne(kabat, 324, 10) + zast(306, 0) + rukav(zivutek) + dlane(191) + trup(zivutek) + knofliky(100, 102, 146, 6, '#d8ccb4') + p('M91 86 L109 86 L110 93 L90 93 Z', '#e9e1d2');
  if (k === 'k6') return nohy(262) + strevice + p('M78 94 Q100 87 122 94 L121 150 L128 268 Q100 275 72 268 L79 150 Z', satek) + rukav(satek, 172) + dlane(180) + p('M78 164 L122 164 L122.500 171 L77.500 171 Z', C) + p('M88 88 L100 112 L112 88 L118 94 L102 124 L98 124 L82 94 Z', '#f0e8da') + '<path d="M90 176 L86 268 M110 176 L114 268" fill="none" stroke-width=".8"/>';
  return nohy(250) + strevice + sukne(satek, 256, 22) + '<path d="M88 160 L74 258 M100 160 L100 262 M112 160 L126 258" fill="none" stroke-width=".8"/>' + rukav(kabat, 176) + dlane(184)
    + trup(satek) + p('M75 95 L90 88 L92 154 L78 158 Z', kabat) + p('M125 95 L110 88 L108 154 L122 158 Z', kabat) + p('M80 151 L120 151 L120 157 L80 157 Z', C);
}

function pokryvkaZeny(k, b, vlasy) {
  const s = b[3];
  if (k === 'k1') return p('M80 58 Q74 24 100 26 Q126 24 120 58 Q128 82 124 98 L114 92 Q118 60 112 44 Q100 38 88 44 Q82 60 86 92 L76 98 Q72 82 80 58 Z', s);
  if (k === 'k2') return p('M81 60 Q74 27 100 27 Q126 27 119 60 L114 72 Q117 48 108 43 Q100 40 92 43 Q83 48 86 72 Z', s) + p('M88 74 Q100 84 112 74 L116 82 Q100 94 84 82 Z', s);
  if (k === 'k3') return p('M82 56 Q70 26 100 24 Q130 26 118 56 Q116 42 100 40 Q84 42 82 56 Z', s) + '<path d="M82 56 Q84 42 100 40 Q116 42 118 56" fill="none" stroke="#cdb37a" stroke-width="2.200" stroke-dasharray="2 2"/>' + p('M116 54 Q126 66 122 80 L117 78 Q120 66 114 58 Z', '#a23c33');
  if (k === 'k4' || k === 'k5') return p('M81 60 Q73 26 100 26 Q127 26 119 60 Q118 70 112 77 L108 74 Q117 56 109 44 Q100 40 91 44 Q83 56 92 74 L88 77 Q82 70 81 60 Z', s) + p('M90 75 Q100 83 110 75 L112 82 L104 84 L110 98 L100 88 L90 98 L96 84 L88 82 Z', s);
  return p('M82 54 Q78 30 100 29 Q122 30 118 54 Q114 40 104 40 Q92 46 82 54 Z', vlasy);
}

function vRuce(co, zenska) {
  const drevo = '#a07a4c', kov = '#8d9297';
  const x = 145;
  if (co === 'hrabe' && zenska) return p('M126 188 Q146 168 166 188', 'none', 'stroke="#8a6238" stroke-width="3"') + p('M122 188 L170 188 L163 216 Q146 222 129 216 Z', '#b98d55') + '<path d="M126 198 L166 198 M128 208 L164 208" fill="none" stroke="#8a6238" stroke-width="1.200"/>' + p('M130 188 Q138 178 146 186 Q154 178 162 188 Z', '#7c9a52');
  if (co === 'hrabe') return `<path d="M${x} 70 L${x} 338" stroke="${C}" stroke-width="5.500"/><path d="M${x} 70 L${x} 337" stroke="${drevo}" stroke-width="3.500"/>` + p(`M${x - 22} 62 L${x + 22} 62 L${x + 22} 69 L${x - 22} 69 Z`, drevo) + `<path d="M${[-19, -11, -3, 5, 13, 20].map((d) => `${x + d} 62 L${x + d} 51`).join(' M')}" stroke="${C}" stroke-width="2.400"/>`;
  if (co === 'hul') return `<path d="M${x} 338 L${x} 98 Q${x} 80 ${x + 12} 82 Q${x + 20} 86 ${x + 14} 96" fill="none" stroke="${C}" stroke-width="6"/><path d="M${x} 337 L${x} 98 Q${x} 80 ${x + 12} 82 Q${x + 20} 86 ${x + 14} 96" fill="none" stroke="${drevo}" stroke-width="3.800"/>`;
  if (co === 'kladivo') return p(`M${x - 5} 186 L${x - 1} 186 L${x + 4} 246 L${x - 1} 247 Z`, drevo) + p(`M${x - 12} 244 L${x + 16} 241 L${x + 17} 256 L${x - 11} 259 Z`, kov);
  if (co === 'sekera') return p(`M${x - 5} 186 L${x - 1} 186 L${x + 5} 256 L${x} 257 Z`, drevo) + p(`M${x + 2} 240 L${x + 24} 234 Q${x + 28} 248 ${x + 25} 262 L${x + 4} 254 Z`, kov);
  if (co === 'pytel') return p(`M${x - 6} 286 Q${x + 6} 278 ${x + 22} 286 Q${x + 36} 312 ${x + 28} 338 L${x - 12} 338 Q${x - 18} 312 ${x - 6} 286 Z`, '#ded0b2') + p(`M${x - 6} 286 L${x - 10} 274 Q${x + 8} 280 ${x + 26} 274 L${x + 22} 286 Q${x + 6} 292 ${x - 6} 286 Z`, '#ded0b2');
  if (co === 'kniha') return p(`M${x - 14} 184 L${x + 12} 180 L${x + 15} 212 L${x - 11} 216 Z`, '#7a3d30') + `<path d="M${x - 9} 188 L${x - 6} 211" stroke="#cdb37a" stroke-width="1.600"/>`;
  return '';
}

/** SVG postavy: { rok, sex: 'M'|'F', seed: slug, povolani: ['sedlák', …] }. */
export function postava({ rok, sex, seed = '', povolani = [] }) {
  const k = krojRoku(rok), h = hash(seed), m = sex === 'M';
  const b = BARVY[k][h % BARVY[k].length], vlasy = VLASY[(h >>> 4) % VLASY.length], plet = PLET[(h >>> 8) % PLET.length];
  const co = nacini(povolani);
  const kl = ['#3d3028', '#4a3b2d', '#2f2b29'][(h >>> 12) % 3];
  return `<svg class="postava" viewBox="38 0 140 348" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false"><ellipse cx="104" cy="339" rx="58" ry="6" fill="#000" opacity=".1"/>`
    + `<g stroke="${C}" stroke-width="1.300" stroke-linejoin="round" stroke-linecap="round">`
    + (m ? muz(k, b, plet) : zena(k, b, plet)) + hlava(plet, vlasy, m, k) + (m ? klobouk[k](kl) : pokryvkaZeny(k, b, vlasy)) + (co ? vRuce(co, !m) + (co === 'hrabe' && !m ? '' : `<ellipse cx="${m ? 142 : 141}" cy="${m ? 193 : 189}" rx="6" ry="7" fill="${plet}"/>`) : '') + '</g></svg>';
}
