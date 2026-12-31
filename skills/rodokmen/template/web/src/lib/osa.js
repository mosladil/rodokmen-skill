// Časová osa života jedné osoby (stránka osoby). Bez dat webu, aby šla zkoušet samostatně (tests/osoba).
// Pravidla: věk jen u událostí osoby samé; události příbuzných jsou označené a bez věku; co se stalo před narozením nebo
// po smrti osoby, na osu nepatří (zápisy zůstávají dole v „Zápisy z matrik“).
import { parseFact, datumZapisu } from './fakta.js';

const DRUHY = { N: ['*', 'křest'], O: ['×', 'sňatek'], Z: ['†', 'úmrtí'], S: ['⌂', 'sčítání'] };
const JINE = ['•', 'jiný zápis'];
const DRUH_FAKTU = { b: 'N', m: 'O', d: 'Z' };
const PO_LIDECH = { N: 'křest', O: 'svatba', Z: 'úmrtí' };

const uplne = (x) => !!(x && x.y && x.m && x.d);
const den = (x) => Date.UTC(x.y, x.m - 1, x.d) / 864e5;
const klicData = (x) => x.y * 10000 + (x.m ?? 0) * 100 + (x.d ?? 0);
const fakta = (texty) => (texty || []).map((f) => ({ r: parseFact(f), f })).filter((e) => e.r)
  .map((e) => ({ ...e, text: e.f.replace(/^\d\.\s*(?=[×⚭])/, '').replace(/^[*†×⚭]\s*/, '') }));

/** Patří zápis k faktu? Úplná data: nejvýš 31 dní (křest po narození, pohřeb po smrti); jinak stejný rok a křestní jméno v názvu. */
function vzdalenost(zapis, e, jmeno) {
  const d = zapis.datum;
  if (e.r.approx || e.r.before) return null;
  // „† 1731, pohřben 5. 3. 1731“: u jmenovců zemřelých v témže roce (otec a dítě) rozhodne den pohřbu nebo křtu
  const obrad = !uplne(e.r) && e.f.match(/(?:pohřben|pokřtěn)\p{L}*\s+(\d{1,2})\.\s*(\d{1,2})\.\s*(\d{4})/iu);
  if (obrad && uplne(d) && d.d === +obrad[1] && d.m === +obrad[2] && d.y === +obrad[3]) return 0;
  if (uplne(d) && uplne(e.r)) { const n = Math.abs(den(d) - den(e.r)); return n <= 31 ? n : null; }
  const nazev = String(zapis.title || '').split('(')[0].toLocaleLowerCase('cs');
  return d.y === e.r.y && nazev.includes(jmeno.slice(0, 3).toLocaleLowerCase('cs')) ? 100 : null;
}
/** Nejbližší zápis daného druhu ke každému faktu osoby: Map(klíč zápisu → fakt). */
function zapisyOsoby(fakty, recs, jmeno) {
  const out = new Map();
  for (const e of fakty) {
    const kand = recs.filter((r) => r.kind === DRUH_FAKTU[e.r.t]).map((r) => [vzdalenost(r, e, jmeno), r]).filter((x) => x[0] !== null).sort((a, b) => a[0] - b[0]);
    if (kand.length) out.set(kand[0][1].key, e);
  }
  return out;
}

function vek(nar, ud) {
  if (!nar || nar.before) return null;
  const roku = ud.y - nar.y;
  if (!nar.approx && uplne(nar) && uplne(ud)) {
    const n = roku - (ud.m < nar.m || (ud.m === nar.m && ud.d < nar.d) ? 1 : 0);
    return n >= 0 ? { let: n, asi: !!nar.uncertain } : null;
  }
  return roku >= 0 ? { let: roku, asi: true } : null;
}

/**
 * p = osoba { name, years, facts }, recs = její zápisy { key, kind, date, title },
 * rodina = { deti: [osoby], partner: osoba | null, svatby: [řádky „× …“ rodiny] }.
 * Vrací řádky { rok, znak, stitek, text, zapis, datum, vek: { let, asi } | null, pribuzny }.
 */
export function sestavOsu(p, recs, { deti = [], partner = null, svatby = [] } = {}) {
  const jmeno = (o) => String(o.name || '').split(/\s+/)[0];
  const zapisy = recs.map((r) => ({ ...r, datum: datumZapisu(r.date) })).filter((r) => r.datum);
  const fakty = fakta(p.facts);
  const nar = fakty.find((e) => e.r.t === 'b')?.r ?? null;
  const smrtF = fakty.find((e) => e.r.t === 'd');
  const smrtRok = String(p.years || '').replace(/^žil.*/, '').match(/(?:†|–)\s*(\d{4})\s*$/);
  const smrt = smrtF ? (/^†\s*po\s/i.test(smrtF.f) ? null : smrtF.r) : smrtRok ? { y: +smrtRok[1] } : null;

  // svatba z řádku rodiny jen tehdy, když ji osoba sama ve faktech nemá (jinak by byla na ose dvakrát)
  const svatbyNavic = fakta(svatby).filter((e) => !fakty.some((x) => x.r.t === 'm' && x.r.y === e.r.y));
  const vlastni = zapisyOsoby([...fakty, ...svatbyNavic], zapisy, jmeno(p));
  const cizi = new Map();
  for (const [o, kdo] of [...deti.map((d) => [d, 'dítěte']), ...(partner ? [[partner, partner.sex === 'F' ? 'manželky' : 'manžela']] : [])]) {
    for (const k of zapisyOsoby(fakta(o.facts), zapisy, jmeno(o)).keys()) if (!cizi.has(k)) cizi.set(k, kdo);
  }
  // další děti (mimo přímou linii) podle faktu „děti: Jan 1820, Marie (* 1822)“: křest v tom roce s tím jménem v názvu
  const dalsiDeti = (p.facts || []).filter((f) => /^děti/iu.test(f)).flatMap((f) => f.replace(/^[^:]*:/, '').split(/,\s*|\s+a\s+/))
    .map((x) => ({ jmeno: x.trim().split(/[\s(]/)[0], y: +(x.match(/(?<!\d)\d{4}(?!\d)/)?.[0] ?? 0) })).filter((x) => x.jmeno.length >= 3 && x.y);
  for (const r of zapisy) {
    const nazev = String(r.title || '').split('(')[0].toLocaleLowerCase('cs');
    if (r.kind === 'N' && !vlastni.has(r.key) && !cizi.has(r.key) && dalsiDeti.some((x) => x.y === r.datum.y && nazev.includes(x.jmeno.slice(0, 3).toLocaleLowerCase('cs')))) cizi.set(r.key, 'dítěte');
  }
  const znam = new Set(fakty.map((e) => DRUH_FAKTU[e.r.t]));
  const mimoZivot = (d) => {
    if (nar && !nar.approx && !nar.before && d.y < nar.y) return true;
    if (!smrt) return false;
    return uplne(d) && uplne(smrt) ? den(d) > den(smrt) : d.y > smrt.y;
  };

  const rows = [];
  const pouzite = new Set();
  for (const r of zapisy) {
    const e = vlastni.get(r.key);
    const nazev = String(r.title || '').split('(')[0];
    // „Jan Novák kmotrem“ není jeho křest ani svatba, jen u nich stál
    const kmotr = !e && !cizi.has(r.key) && /(?<!\p{L})(?:kmot|svěd(?:e?k|č))/iu.test(nazev);
    const [znak, druh] = kmotr ? ['•', 'kmotr nebo svědek'] : DRUHY[r.kind] ?? JINE;
    if (e) pouzite.add(e.f);
    const moje = !!e || r.kind === 'S';
    if (!e && mimoZivot(r.datum)) continue;
    let stitek = druh;
    // bez faktu k porovnání rozhodne název: jmenuje-li někoho jiného, je to událost příbuzného; jinak se neví a zůstane jen druh
    const jineJmeno = /\s\p{Lu}/u.test(nazev) && !nazev.toLocaleLowerCase('cs').includes(jmeno(p).slice(0, 3).toLocaleLowerCase('cs'));
    const pribuzny = kmotr ? jineJmeno : !moje && r.kind in PO_LIDECH && (cizi.has(r.key) || znam.has(r.kind) || jineJmeno);
    if (pribuzny && !kmotr) stitek = cizi.has(r.key) ? `${PO_LIDECH[r.kind]} ${cizi.get(r.key)}` : `${PO_LIDECH[r.kind]} v příbuzenstvu`;
    const kdy = e && uplne(e.r) ? e.r : r.datum;
    rows.push({ klic: klicData(kdy), rok: kdy.y, znak, stitek, text: r.title, zapis: r.key, datum: uplne(r.datum) ? `${r.datum.d}. ${r.datum.m}. ${r.datum.y}` : r.date, pribuzny, vek: moje && r.kind !== 'N' ? vek(nar, kdy) : null });
  }
  for (const e of fakty) {
    if (pouzite.has(e.f)) continue;
    const [znak, druh] = DRUHY[DRUH_FAKTU[e.r.t]];
    rows.push({ klic: klicData(e.r), rok: e.r.y, znak, stitek: e.r.t === 'b' ? (e.r.krest ? 'křest' : 'narození') : druh, text: e.text, zapis: null, datum: null, pribuzny: false,
      vek: e.r.t === 'b' || e.r.before ? null : vek(nar, e.r) });
  }
  rows.sort((a, b) => a.klic - b.klic);
  return rows.length >= 2 ? rows : [];
}
