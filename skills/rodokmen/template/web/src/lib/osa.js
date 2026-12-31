// Časová osa života jedné osoby (stránka osoby). Bez dat webu, aby šla zkoušet samostatně (tests/osoba).
// Pravidla: věk jen u událostí osoby samé; události příbuzných jsou označené a bez věku; co se stalo před narozením nebo
// po smrti osoby, na osu nepatří (zápisy zůstávají dole v „Zápisy z matrik“). Narození dětí, rozvod, ovdovění a práce patří
// k životu osoby, i když u nich není zápis; známe-li zápis, je na témže řádku.
import { parseFact, datumZapisu } from './fakta.js';
import { udalostiZFaktu } from './zivot.js';
import { kmen, rokNarozeni } from './sourozenci.js';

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

const JMENA_M = new Set(['ota', 'jura', 'honza', 'jirka', 'saša', 'nikola', 'jiljí']);
const JMENA_Z = new Set(['dagmar', 'ester', 'ingrid', 'miriam', 'karin', 'rút', 'judith', 'elisabeth', 'nikol']);
/** Je dítě syn? Z údaje, příjmení nebo křestního jména. */
function jeSyn(d) {
  if (d.sex) return d.sex === 'M';
  const k = String(d.jmeno).toLocaleLowerCase('cs').split(/[\s,(]/)[0];
  if (JMENA_M.has(k)) return true;
  return JMENA_Z.has(k) || /[aeě]$/u.test(k) ? false : d.muz ?? true;
}
/** Úmrtí člověka: z faktu, jinak rok z let života; { y, m?, d?, approx } nebo null. */
function umrti(o) {
  const f = fakta(o?.facts).find((e) => e.r.t === 'd');
  if (f) return f.r.before ? null : f.r;
  const m = String(o?.years || '').replace(/^\s*žil.*/, '').match(/(?:†|–)\s*(asi|≈|~)?\s*(\d{4})\s*\??\s*$/);
  return m ? { y: +m[2], approx: !!m[1] } : null;
}

/** Narození člověka: z faktu, jinak rok z let života; nebo null. */
function narozeni(o) {
  const f = fakta(o?.facts).find((e) => e.r.t === 'b');
  if (f) return f.r.before ? null : f.r;
  const x = rokNarozeni(o?.years);
  return x.rok ? { y: x.rok, approx: x.asi } : null;
}
/** U úmrtí blízkého se píše věk zemřelého, ne předka, o kterém je stránka; u miminek nic. */
const vekZemreleho = (nar, kdy) => { const v = vek(nar, kdy); return v?.let ? v : null; };

/** „před 1850“ je dřív než v roce 1850, „před 1. 12. 1850“ mohlo být i v něm. */
const predCim = (kdy) => (kdy.m ? 'do' : 'před');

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
 * rodina = { deti: [osoby], partner: osoba | null, svatby: [řádky „× …“ rodiny], vsechnyDeti: [detiPary()], rodice: [osoby] }.
 * Vrací řádky { rok, znak, stitek, text, zapis, datum, vek: { let, asi } | null, vekZemreleho? (u úmrtí dítěte, partnera a rodiče), pribuzny, hlavicka?, pred? }; pred = „před“ (před tím rokem) nebo „do“ (nejpozději v něm).
 */
export function sestavOsu(p, recs, { deti = [], partner = null, svatby = [], vsechnyDeti = [], rodice = [] } = {}) {
  const jmeno = (o) => String(o.name || '').split(/\s+/)[0];
  const zapisy = recs.map((r) => ({ ...r, datum: datumZapisu(r.date) }))
    .map((r) => { const m = String(r.date ?? '').match(/^(\d{1,2})\/(\d{4})$/); return m ? { ...r, datum: { y: +m[2], m: +m[1] } } : r; })   // „1/1721“ = jen měsíc
    .filter((r) => r.datum);
  const fakty = fakta(p.facts);
  const nar = fakty.find((e) => e.r.t === 'b')?.r ?? null;
  const smrtF = fakty.find((e) => e.r.t === 'd');
  const smrtRok = String(p.years || '').replace(/^žil.*/, '').match(/(?:†|–)\s*(před\s+)?(\d{4})\s*$/);
  // „† před 1718“: v roce 1718 už nežil
  const nejpozdeji = (r, pred) => (pred && !r.m ? { ...r, y: r.y - 1, pred: true } : r);
  const smrt = smrtF ? (/^†\s*po\s/i.test(smrtF.f) ? null : nejpozdeji(smrtF.r, smrtF.r.before)) : smrtRok ? nejpozdeji({ y: +smrtRok[2] }, smrtRok[1]) : null;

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
  const zacatek = (x) => x.slice(0, 3).toLocaleLowerCase('cs').replace(/(?<=^..)[ae]$/u, '');
  // svatba dítěte: jméno v názvu a stejný rok svatby v textu o tom dítěti
  for (const r of zapisy) {
    if (DRUHY[r.kind]?.[1] !== 'sňatek' || vlastni.has(r.key) || cizi.has(r.key)) continue;
    if (deti.some((o) => String(r.title).toLocaleLowerCase('cs').includes(zacatek(jmeno(o))) && (o.facts || []).some((f) => /^(?:\d\.\s*)?[×⚭]/u.test(f) && new RegExp(`^[^,;]{0,20}${r.datum.y}`).test(f)))) { cizi.set(r.key, 'dítěte'); continue; }
    if (vsechnyDeti.some((d) => d.zdroj && new RegExp(`(?:×|⚭|svatb|oženil|vdala|sňat)[^.;]{0,12}(?:\\d{1,2}\\.\\s?(?:\\(\\?\\)\\s*)?){0,2}${r.datum.y}`, 'iu').test(d.zdroj.text) && String(r.title).toLocaleLowerCase('cs').includes(d.jmeno.slice(0, 3).toLocaleLowerCase('cs')))) cizi.set(r.key, 'dítěte');
  }
  // vlastní křest je nejvýš jeden: ten u roku narození (z faktu, jinak z let života), bez něj ten, o kterém mluví fakt; ostatní patří příbuzným a kmotřencům
  const letaNar = rokNarozeni(p.years);
  const rokNar = nar && !nar.before ? nar : letaNar.rok ? { y: letaNar.rok, approx: letaNar.asi } : null;
  const prvniSvatba = Math.min(...fakty.filter((e) => e.r.t === 'm' && !e.r.before).map((e) => e.r.y));
  const rodicVNazvu = (r) => String(r.title || '').match(/,\s*(?:syna|dcery|syn|dcera)\s+(\p{Lu}\p{L}+)/u)?.[1] ?? null;   // „Křest Evy, dcery Jana Nového“ → Jana
  const krty = zapisy.filter((r) => r.kind === 'N' && !cizi.has(r.key) && r.datum.y < prvniSvatba && (rokNar || !rodicVNazvu(r)?.toLocaleLowerCase('cs').startsWith(zacatek(jmeno(p)))) && (!rokNar || Math.abs(r.datum.y - rokNar.y) <= (rokNar.approx ? 10 : 1)))
    .sort((a, b) => klicData(a.datum) - klicData(b.datum));
  const krest = krty.find((r) => vlastni.has(r.key)) ?? (rokNar ? krty[0] : krty.find((r) => (p.facts ?? []).some((f) => new RegExp(`^(?:(?:nejspíš|pravděpodobně)\\s+)?(?:pokřtěna?|křest)\\s+(?:(?:nejspíš|pravděpodobně)\\s+)?\\d[^,;]*${r.datum.y}`, 'iu').test(f))));
  const znam = new Set(fakty.map((e) => DRUH_FAKTU[e.r.t]));
  const mimoZivot = (d) => {
    if (nar && !nar.approx && !nar.before && d.y < nar.y) return true;
    if (!smrt) return false;
    return uplne(d) && uplne(smrt) ? den(d) > den(smrt) : d.y > smrt.y;
  };

  const rows = [];
  const pouzite = new Set();
  const hotove = new Set();                    // zápisy, které už jsou na řádku dítěte nebo ovdovění
  // „Křest Marie, dcery Josefa Nováka“ je zápis Marie, ne Josefa: jméno musí stát hned na začátku názvu
  const maJmeno = (r, o) => {
    return !/^děti|\d{4}\s*[–-]\s*\d{4}/iu.test(`${r.title} ${r.date}`) && String(r.title || '').split('(')[0].toLocaleLowerCase('cs').split(/\s+/).slice(1, r.kind === 'N' ? 3 : 4).some((s) => s.replace(/^maří/u, 'mari').startsWith(kmen(o).replace(/(?<=^..)[ae]$/u, '')));
  };
  const nasi = [p, partner].filter(Boolean).map((o) => zacatek(jmeno(o)));
  // zápis k události: nejbližší; známe-li den, nejvýš měsíc od něj; dítě jiného otce (bratranec téhož jména) ne
  const zapisK = (druh, o, y, tolerance = 0, kdy = null) => zapisy.filter((r) => r.kind === druh && !vlastni.has(r.key) && !hotove.has(r.key) && Math.abs(r.datum.y - y) <= tolerance && maJmeno(r, o)
      && !(druh === 'N' && rodicVNazvu(r) && !nasi.some((x) => rodicVNazvu(r).toLocaleLowerCase('cs').startsWith(x))) && !(uplne(kdy) && uplne(r.datum) && Math.abs(den(kdy) - den(r.datum)) > 31))
    .sort((a, b) => Math.abs(a.datum.y - y) - Math.abs(b.datum.y - y))[0];
  const narV = nar ?? (rokNar && krest ? krest.datum : rokNar);   // bez data narození se věk počítá od křtu nebo z let života
  const navic = (kdy, stitek, znak, hlavicka, { text = '', zapis = null, pribuzny = false, asi = false, zemrel } = {}) => {
    if (zapis) hotove.add(zapis.key);
    const d = uplne(kdy) ? `${kdy.d}. ${kdy.m}. ${kdy.y}` : null;
    rows.push({ klic: klicData(kdy), rok: kdy.y, znak, stitek, hlavicka, text: zapis?.title ?? text, zapis: zapis?.key ?? null, datum: /\(\?\)/.test(zapis?.date) ? zapis.date : d ?? (zapis ? zapis.date : null), pribuzny,
      ...(zemrel !== undefined && { vekZemreleho: vekZemreleho(zemrel, kdy) }), vek: narV && kdy.y >= narV.y ? vek({ ...narV, approx: narV.approx || asi }, kdy) : null });
  };
  for (const d of vsechnyDeti) {
    if (!d.rok || (rokNar && (d.rok < rokNar.y + 12 || d.rok > rokNar.y + (p.sex === 'F' ? 56 : 85)))) continue;   // takový věk rodiče znamená chybu v roce, ne událost
    const kr = String(d.jmeno).split(/[\s,(]/)[0], syn = jeSyn(d);
    // o rok vedle smí být zápis jen u jediného dítěte toho jména („Mariana 1696, Mariana 1697“ jsou dvě)
    const jmenovci = vsechnyDeti.filter((x) => x !== d && x.rok && Math.abs(x.rok - d.rok) <= 2 && kmen(x.jmeno) === kmen(d.jmeno)).length;
    const nz = zapisK('N', kr, d.rok, jmenovci ? 0 : 1, datumZapisu(d.den))
      ?? zapisy.find((r) => r.kind === 'N' && !vlastni.has(r.key) && r.datum.y === d.rok && /(?:dvoj|troj|čtver)čat/iu.test(r.title) && vsechnyDeti.filter((x) => x.rok === d.rok).length > 1) ?? null;   // jeden zápis pro dvojčata
    const asi = !nz && !d.den && !!(d.asi || /^\s*(?:asi|≈)/u.test(d.roky ?? ''));
    const kdy = datumZapisu(d.den) ?? (nz && uplne(nz.datum) ? nz.datum : { y: d.rok });
    if (mimoZivot(kdy) && !(smrt && p.sex !== 'F' && !smrt.pred && kdy.y === smrt.y + 1)) continue;   // dítě narozené po smrti otce
    const viceDeti = / a |, /.test(d.jmeno);
    navic(kdy, 'narození dítěte', '*', viceDeti ? `Narodily se děti: ${d.jmeno}` : /^(?:dítě|syn|dcera|mrtv|nepokřt)/iu.test(kr) ? 'Narodilo se dítě' : `${syn ? 'Narodil se syn' : 'Narodila se dcera'} ${kr}`, { zapis: nz, text: asi ? `asi ${d.rok}` : d.nejiste ? 'nejspíš' : '', asi: asi || !!d.nejiste });
    const u = viceDeti ? null : String(d.roky ?? '').match(/^[^–]*\d{4}\??\s*–\s*(\d{4})$/);
    const uz = u && zapisK('Z', kr, +u[1]);
    if (u && !mimoZivot({ y: +u[1] })) navic(uz && uplne(uz.datum) ? uz.datum : { y: +u[1] }, 'úmrtí dítěte', '†', /^(?:dítě|syn|dcera|mrtv|nepokřt)/iu.test(kr) ? 'Zemřelo dítě' : `${syn ? 'Zemřel syn' : 'Zemřela dcera'} ${kr}`, { zapis: uz ?? null, zemrel: datumZapisu(d.den) ?? (nz ? nz.datum : { y: d.rok, approx: asi }) });
  }
  const up = umrti(partner);
  if (up && !up.approx && !mimoZivot(up) && !(smrt && up.y === smrt.y && !(uplne(up) && uplne(smrt)))) {
    navic(up, partner.sex === 'F' ? 'úmrtí manželky' : 'úmrtí manžela', '†', `${partner.sex === 'F' ? 'Zemřela manželka' : 'Zemřel manžel'} ${jmeno(partner)}`, { zapis: zapisK('Z', jmeno(partner), up.y, 0, up) ?? zapisy.find((r) => r.kind === 'Z' && !vlastni.has(r.key) && !hotove.has(r.key) && (uplne(up) ? klicData(r.datum) === klicData(up) : r.datum.y === up.y && /^manžel/.test(cizi.get(r.key) ?? ''))) ?? null, zemrel: narozeni(partner) });
  }
  for (const r of rodice.filter(Boolean)) {
    const u = umrti(r);
    if (u && !u.approx && !mimoZivot(u) && (!rokNar || u.y >= rokNar.y)) navic(u, r.sex === 'F' ? 'úmrtí matky' : 'úmrtí otce', '†', r.sex === 'F' ? 'Zemřela matka' : 'Zemřel otec', { zapis: zapisK('Z', jmeno(r), u.y) ?? null, zemrel: narozeni(r) });
  }
  for (const f of p.facts || []) {
    if (!/^(?:\d\.\s*)?(?:manželství|poprvé|podruhé|rozveden|rozvod)/iu.test(f) || !/rozv[eo]d|rozlouč/iu.test(f)) continue;
    const kdy = datumZapisu(f.match(/rozv[\s\S]*/iu)?.[0]), pred = /^\S+ před\s/iu.test(f.match(/rozv[\s\S]*/iu)?.[0] ?? '');
    if (!kdy || mimoZivot(kdy)) continue;
    navic(kdy, 'rozvod', '⚮', /poprvé|první|^1\./iu.test(f) ? 'Rozvod prvního manželství' : 'Rozvod', { text: f.charAt(0).toLocaleUpperCase('cs') + f.slice(1) });
    if (pred) { rows.at(-1).klic -= 1; Object.assign(rows.at(-1), { vek: null, datum: null, pred: predCim(kdy) }); }
  }
  for (const u of udalostiZFaktu(p.facts)) {
    if (mimoZivot({ y: u.rok }) || (rokNar && u.rok <= rokNar.y)) continue;
    const j = u.datum && zapisy.find((r) => !(r.kind in PO_LIDECH) && r.kind !== 'S' && !hotove.has(r.key) && uplne(r.datum) && klicData(r.datum) === u.klic);   // kup gruntu: údaj i zápis z téhož dne
    navic(datumZapisu(u.datum) ?? { y: u.rok }, 'práce a bydlení', '•', u.text, { zapis: j || null });
  }
  for (const r of zapisy) {
    const e = vlastni.get(r.key);
    const nazev = String(r.title || '').split('(')[0];
    // „Jan Novák kmotrem“ není jeho křest ani svatba, jen u nich stál
    const kmotr = !e && !cizi.has(r.key) && /(?<!\p{L})(?:kmot|svěd(?:e?k|č))/iu.test(nazev);
    const [znak, druh] = kmotr ? ['•', 'kmotr nebo svědek'] : DRUHY[r.kind] ?? JINE;
    if (e) pouzite.add(e.f);
    if (hotove.has(r.key)) continue;
    // vlastní svatba i v druhé knize, kde je jen měsíc („1/1721“)
    if (r.kind === 'O' && !e && !r.datum.d && r.datum.m && zapisy.some((x) => x.kind === 'O' && vlastni.has(x.key) && x.datum.y === r.datum.y && x.datum.m === r.datum.m) && nazev.toLocaleLowerCase('cs').includes(zacatek(jmeno(p)))) continue;
    const moje = !!e || r.kind === 'S';
    if (!e && mimoZivot(r.datum)) continue;
    let stitek = druh;
    // bez faktu k porovnání rozhodne název: jmenuje-li někoho jiného, je to událost příbuzného; jinak se neví a zůstane jen druh
    const jineJmeno = /\s\p{Lu}/u.test(nazev) && !nazev.toLocaleLowerCase('cs').includes(jmeno(p).slice(0, 3).toLocaleLowerCase('cs'));
    const pribuzny = kmotr ? jineJmeno : !moje && r.kind in PO_LIDECH && (cizi.has(r.key) || znam.has(r.kind) || jineJmeno || (r.kind === 'N' && r !== krest));
    if (pribuzny && !kmotr) stitek = cizi.has(r.key) ? `${PO_LIDECH[r.kind]} ${cizi.get(r.key)}` : `${PO_LIDECH[r.kind]} v příbuzenstvu`;
    const kdy = e && uplne(e.r) ? e.r : r.datum;
    rows.push({ klic: klicData(kdy), rok: kdy.y, znak, stitek, text: r.title, zapis: r.key, datum: uplne(r.datum) && !/\(\?\)/.test(r.date) ? `${r.datum.d}. ${r.datum.m}. ${r.datum.y}` : r.date, pribuzny, vek: (moje || (r.kind === 'Z' && stitek === 'úmrtí' && !pribuzny)) && r.kind !== 'N' ? vek(narV, kdy) : null });
  }
  const maUmrti = fakty.some((e) => e.r.t === 'd' && !e.r.before);   // vedle doloženého úmrtí je „† před 1760“ navíc
  for (const e of fakty) {
    if (pouzite.has(e.f) || (e.r.t === 'd' && e.r.before && maUmrti)) continue;
    const [znak, druh] = DRUHY[DRUH_FAKTU[e.r.t]];
    rows.push({ klic: klicData(e.r), rok: e.r.y, znak, stitek: e.r.t === 'b' ? (e.r.krest ? 'křest' : 'narození') : druh, text: e.text, zapis: null, datum: null, pribuzny: false, ...(e.r.before && { pred: predCim(e.r) }),
      vek: e.r.t === 'b' || e.r.before ? null : vek(narV, e.r) });
  }
  // úmrtí známe jen z let života: „1931–≈2018“
  const jenRok = !smrtF && !rows.some((e) => e.stitek === 'úmrtí' && !e.pribuzny) && umrti(p);
  if (jenRok) navic(jenRok, 'úmrtí', '†', null, { text: jenRok.approx ? `asi ${jenRok.y}` : String(jenRok.y), asi: jenRok.approx });
  // táž svatba ve dvou knihách (u nevěsty i u ženicha) je na ose jednou
  for (let i = rows.length - 1; i > 0; i--) {
    const e = rows[i];
    if (e.stitek === 'sňatek' && !e.pribuzny && e.klic % 100 && rows.some((x, j) => j < i && x.stitek === 'sňatek' && !x.pribuzny && x.klic === e.klic)) rows.splice(i, 1);
  }
  // známe-li jen rok, práce a úmrtí dítěte patří až za přesná data téhož roku (dítě se napřed narodí); po smrti předka nic
  const poradi = (e) => (e.klic % 10000 === 0 && ['práce a bydlení', 'úmrtí dítěte'].includes(e.stitek) && !(smrt && smrt.y === e.rok) ? e.klic + 1232 : e.klic);
  rows.sort((a, b) => poradi(a) - poradi(b));
  // jediná událost jen když říká víc než rok, který už stojí u jména
  return rows.length >= 2 || (rows[0] && (rows[0].zapis || rows[0].datum || /\d{1,2}\.\s?\d{1,2}\.\s?\d{4}/.test(rows[0].text))) ? rows : [];
}
