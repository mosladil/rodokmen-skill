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
  const zivot = y.match(/^(\*?)([^†]*\d{4}[^†]*)†(.*?(\d{4}).*)$/);   // „* 1710 † 1741“, „* asi 1633 – † 1716“
  if (zivot) {
    return { b: +ys[0], bq: /^\s*(asi|≈)/.test(zivot[2]) ? 'approx' : 'exact', d: +ys[ys.length - 1],
      dq: /před/.test(zivot[3]) ? 'before' : /(asi|≈|\?)|\d{4}\s*[–/-]\s*\d{4}/.test(zivot[3]) ? 'approx' : 'exact' };
  }
  const head = y.split('–');
  if (/^†.*\d{4}\s*[–/-]\s*\d{4}/.test(y)) { r.d = +ys[ys.length - 1]; r.dq = 'approx'; return r; }   // „† 1822–1824“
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

/** Přesný rok narození (b) a úmrtí (d) pro počítání: „* 1826“, „1810–1870“. Odhady (≈, ?, /, před, po) a roky, kdy osoba jen
 *  prokazatelně žila („žil 1718“, „doložen 1724–1728“), jsou null. */
export function presneRoky(y) {
  y = (y || '').trim();
  const num = (s) => {
    if (!s || /[≈?/]|před|po /.test(s)) return null;
    const m = s.match(/\b(\d{4})\b/);
    return m ? Number(m[1]) : null;
  };
  if (/^(žil|dolož|zmi|uv[aá]d)/i.test(y)) return { b: null, d: null };
  if (y.startsWith('†')) return { b: null, d: num(y) };
  const [b, d] = y.replace(/^\* /, '').split('–');
  return { b: num(b), d: num(d) };
}
