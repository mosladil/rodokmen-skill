// Rozbor faktů osoby (* narození, † úmrtí, × sňatek) a dat zápisů. Bez dat webu, aby šel zkoušet samostatně (tests/osoba).

/** Rozbor jednoho faktu: { t: 'b'|'d'|'m', y, m?, d?, exact, uncertain, krest, approx, before } nebo null. */
export function parseFact(f) {
  let s = f.trim();
  const lead = s.match(/^(\d)\.\s*(?=[×⚭])/);        // „1. × 7. 5. 1793 …“
  if (lead) s = s.slice(lead[0].length);
  const sym = s[0];
  if (!'*†×⚭'.includes(sym)) return null;
  const t = sym === '*' ? 'b' : sym === '†' ? 'd' : 'm';
  let rest = s.slice(1).trim();
  let krest = false;
  const pre = rest.match(/^(?:\((?:pokřtěna?|křest)\)|a křest)\s*/);   // „* a křest 16. 1. 1784“ = narozen i pokřtěn týž den
  if (pre) { krest = pre[0][0] === '('; rest = rest.slice(pre[0].length); }
  rest = rest.replace(/^\(\d\.\)\s*/, '').replace(/^\(\?\)\s*/, '');
  const mod = rest.match(/^(před|po|asi|snad|kolem|≈)\s*/i);
  if (mod) rest = rest.slice(mod[0].length);
  const dm = rest.match(/^(?:(\d{1,2})\.\s*(\d{1,2})\.\s*)?(\d{4})\b(?!\s*\/)/);
  if (!dm) return null;
  const after = rest.slice(dm[0].length);
  const r = { t, y: +dm[3], exact: false, uncertain: false, krest, approx: false, before: false };
  const w = mod ? mod[1].toLowerCase() : '';
  r.approx = w === 'asi' || w === '≈' || w === 'kolem';
  r.before = w === 'před' || w === 'po';
  if (w === 'snad') r.uncertain = true;
  if (dm[1]) {
    const d = +dm[1], m = +dm[2];
    if (d >= 1 && d <= 31 && m >= 1 && m <= 12) { r.d = d; r.m = m; r.exact = !mod || w === 'snad'; }
  }
  const head = after.slice(0, 70);
  if (/\(\?\)|pravděpodobn|nejist|\bsnad\b/i.test(head)) r.uncertain = true;
  if (t === 'b') {
    const kr = after.match(/\(křest([^)]*)\)/);
    if (kr && !/\d/.test(kr[1])) r.krest = true;          // datum je datum křtu; „(křest 5. 3. Těnovice)“ znamená, že datum je narození
  }
  return r;
}

/** Datum zápisu („1856-09-21“, „10. 11. 1913“, „1651“) → { y, m?, d? } nebo null. */
export function datumZapisu(t) {
  const s = String(t ?? '').replace(/(\d\.)\s*\(\?\)/g, '$1');   // „26. (?) 11. 1782“
  const iso = s.match(/(?<!\d)(\d{4})-(\d{1,2})(?:-(\d{1,2}))?(?!\d)/);
  if (iso && +iso[2] >= 1 && +iso[2] <= 12) return { y: +iso[1], m: +iso[2], ...(iso[3] ? { d: +iso[3] } : {}) };
  const cz = s.match(/(\d{1,2})\.\s*(\d{1,2})\.\s*(\d{4})/);
  if (cz) return { y: +cz[3], m: +cz[2], d: +cz[1] };
  const y = s.match(/\d{4}/);
  return y ? { y: +y[0] } : null;
}
