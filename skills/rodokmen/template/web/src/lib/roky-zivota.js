// Roky z pole „y“ osoby pro časovou osu, Proměnu rodu a Cestu časem. Bez dat webu, aby šlo zkoušet samostatně (tests/web).

/** Rok narození (b) a úmrtí (d) s přesností, nebo jen roky, kdy osoba prokazatelně žila (zil). */
export function rokyZivota(y) {
  // rok narození a úmrtí z pole `y` (opravdu jen první výskyt; pole bývá ošklivé: „* 1746* 24. 2. 1746“)
  const r = { b: null, bq: null, d: null, dq: null };
  y = (y || '').trim().replace(/^\*\s*(?=\?)/, '');   // „* ? – po 1718“ = narození neznámé
  const ys = y.match(/\d{4}/g);
  if (!ys) return r;
  // „? – po 1718“, „† po 1701“, „doložena 1651–1660“: jen víme, že tehdy žila
  if (/^(žil|dolož|zmi|uv[aá]d)/i.test(y) || /^[?†–]\D*\bpo\s*\d/.test(y)) { r.zil = ys.map(Number); return r; }
  const head = y.split('–');
  if (y.startsWith('†')) { r.d = +ys[0]; r.dq = /před/.test(y.split('†')[1] || '') ? 'before' : 'exact'; return r; }
  if (y.startsWith('*')) { r.b = +ys[0]; r.bq = /\*\s*(asi|≈)/.test(y.slice(0, 12)) ? 'approx' : 'exact'; return r; }
  if (y.startsWith('–') || y.startsWith('? ')) { r.d = +ys[ys.length - 1]; r.dq = /před/.test(y) ? 'before' : 'exact'; return r; }
  r.b = +ys[0]; r.bq = /^(asi|≈)/.test(y) ? 'approx' : 'exact';
  if (ys.length > 1 && head.length > 1) {
    r.d = +ys[ys.length - 1];
    r.dq = /před/.test(head[1]) ? 'before' : /(asi|≈|\?)/.test(head[1]) ? 'approx' : 'exact';
  }
  return r;
}
