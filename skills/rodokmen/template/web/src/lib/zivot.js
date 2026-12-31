// Procházka životem (/zivot/<osoba>/): z časové osy, faktů a míst složí kroky, které jdou číst jeden po druhém.
// Čisté funkce bez dat webu, test: tests/zivot/test_zivot.mjs. Nic se nedomýšlí: krok vznikne jen z datovaného údaje.
import { skupinaFaktu } from './skupiny-faktu.js';
import { vety } from './odkazy-pribehu.js';

const VLASTNI = {   // štítek z osy → [nadpis u muže, u ženy, druh místa v events]
  'narození': ['Narodil se', 'Narodila se', 'birth'], 'křest': ['Pokřtili ho', 'Pokřtili ji', 'birth'],
  'sňatek': ['Svatba', 'Svatba', 'marriage'], 'úmrtí': ['Zemřel', 'Zemřela', 'death'],
  'sčítání': ['Sčítání lidu', 'Sčítání lidu', 'residence'], 'rozvod': ['Rozvod', 'Rozvod', 'residence'],
};
const RODINA = {
  'narození dítěte': 'Narodilo se dítě', 'křest dítěte': 'Narodilo se dítě', 'svatba dítěte': 'Svatba dítěte', 'úmrtí dítěte': 'Zemřelo dítě',
  'úmrtí manželky': 'Zemřela manželka', 'úmrtí manžela': 'Zemřel manžel',
};

/** Fakt bez odkazů na knihy v závorkách, čitelný jako věta: „oženil se (úmrtní zápis, s. 228)“ → „oženil se“. */
export const bezCitaci = (t) => String(t ?? '').replace(/\s*\((?=[^)]*(?:zápis|matri|snímek|sn\.|sv\.|s\. \d|č\. j\.|kniha|křestní list|oddací list|úmrtní list))[^)]*\)/giu, '').replace(/\s+([,.;])/g, '$1').trim();
/** Fakt začínající přibližným rokem: „asi 1624 (podle věku při úmrtí)“ → text „Podle věku při úmrtí“. */
const PRIBLIZNE = /^(asi|kolem|snad|≈|okolo|před|po)\s*(?:roku\s*)?(\d{1,2}\.\s?(?:\d{1,2}\.\s?)?)?(\d{4}(?:[–-]\d{4})?)(?!\d)/iu;
/** Shrnutí zápisu ke čtení: bez názvu knihy na začátku, jen první věty do `nejvys` znaků (celý zápis je o klepnutí dál). */
export function zkrat(text, nejvys = 300) {
  const t = String(text).replace(/^(?=[^:]{0,90}(?:fara|kniha|matrika|narození|list)(?!\p{L}))[^:]{0,130}:\s+(?=\S)/iu, '').replace(/^[*†×⚭]\s*/u, '').trim();
  if (t.length <= nejvys) return velke(t);
  let out = '';
  for (const v of vety(t)) { if (out.length > 90 && out.length + v.text.length > nejvys) break; out += (out ? ' ' : '') + v.text; if (out.length > nejvys) break; }
  if (out.length > nejvys) {   // první věta je sama dlouhá: konec u poslední čárky nebo středníku, který se vejde
    const kus = out.slice(0, nejvys), k = Math.max(kus.lastIndexOf('; '), kus.lastIndexOf(', '), 0);
    return velke(kus.slice(0, k || kus.lastIndexOf(' '))) + ' …';
  }
  return velke(out);
}
/** Píše zápis o rodiči jako o zemřelém („dcera zemřelého Jana“, „syn † Pavla“)? Pak jeho životem ta událost neprošla. */
const uzNezil = (text, jmeno) => new RegExp(`(?:zemřel(?:ého|é)|zesnul(?:ého|é)|nebožtíka|neb\\.|†)\\s+(?:\\p{L}+\\s+){0,2}?${jmeno.slice(0, Math.max(3, jmeno.length - 2)).replace(/[^\p{L}]/gu, '')}`, 'iu').test(text);
/** Fakt z této skupiny, který je ve skutečnosti o rodině, křtu nebo svatbě, nebo bez začátku věty nedává smysl. */
const NENI_PRACE = /^(?:se|si|jí|mu|při|a|i|z|ze|jako|až)\s|křt|kmotr|kmotř|svěd[ek]|svědci|narodil|narozen|zemřel|svatb|oddán|sňat|vdala|oženil|pohřb/iu;
/** Je obec jmenovaná v textu? Porovnává se začátek jména, aby prošlo i skloňování („v Lhotě“, „z Holic“). */
const zminena = (nazev, text) => text.toLocaleLowerCase('cs').includes(nazev.toLocaleLowerCase('cs').slice(0, Math.max(3, nazev.length - (nazev.length > 5 ? 2 : 1))));
const velke = (s) => (s ? s[0].toLocaleUpperCase('cs') + s.slice(1) : s);

/** Datované události z práce a bydlení: „3. 9. 1912 odešel ze Lhoty“, „1925 kovář v Horní Lhotě“. */
export function udalostiZFaktu(fakta) {
  return (fakta || []).filter((f) => skupinaFaktu(f) === 'prace').map((f) => {
    const m = f.match(/^(?:(\d{1,2})\.\s?(\d{1,2})\.\s?)?(1[4-9]\d\d|20\d\d)(?![\d–-])[:,]?\s+(\S[\s\S]*)$/u);
    const konec = m ? null : f.match(/^([^(\d][^(]*?)\s*\((?:zápis[y]?\s+)?(1[4-9]\d\d|20\d\d)(?:[\s,–-]+\d{4})*\)$/u);   // „chalupník ve Lhotě čp. 9 (1801)“
    if (!m && !konec) return null;
    // „1816, 1818 a 1820 podruh“ → „podruh (1816, 1818 a 1820)“
    const vice = m && !m[1] && f.match(/^((?:\d{4}(?:,\s*|\s+a\s+))+\d{4})[:,]?\s+(\S[\s\S]*)$/u);
    if (vice) m[4] = /\d{4}/.test(vice[2]) ? vice[2] : `${vice[2]} (${vice[1]})`;
    const [, d, mes, y, text] = m ?? [null, null, null, konec[2], konec[1].replace(/^povolání:\s*/iu, '')];
    return { klic: +y * 10000 + (+mes || 0) * 100 + (+d || 0), rok: +y, datum: d ? `${+d}. ${+mes}. ${y}` : null, text: NENI_PRACE.test(bezCitaci(text)) ? '' : zkrat(bezCitaci(text), 220) };
  }).filter((x) => x && x.text);
}

const klicRadku = (e) => { const m = String(e.datum ?? '').match(/^(\d{1,2})\. (\d{1,2})\. (\d{4})$/); return m && +m[3] === e.rok ? e.rok * 10000 + +m[2] * 100 + +m[1] : (e.klic ?? e.rok * 10000); };

/**
 * osa = řádky sestavOsu(), fakta = fakta osoby, sex 'M' | 'F', jmeno = křestní jméno, zapisy = { klíč: { summary, img } },
 * mista = [{ y, t, nazev, slug, lat, lon }] události osoby na mapě, svet = [{ rok, text }] dobové události jejího života,
 * narozeni = { rok, asi } | null (co nesedí s rokem narození, je zápis o někom jiném).
 * Vrací [{ rok, rokText, datum, nadpis, text, vek, asi, zapis, obr, misto, vlastni, smrt, odstup, svet }]; méně než tři kroky = [].
 */
export function krokyZivota({ osa, fakta = [], sex = 'M', jmeno = '', zapisy = {}, mista = [], svet = [], narozeni = null }) {
  const kroky = [];
  let nar = null;
  osa.forEach((e, poradi) => {
    const v = !e.pribuzny && VLASTNI[e.stitek];
    const r = (e.pribuzny || e.hlavicka) && RODINA[e.stitek] && (e.hlavicka ?? RODINA[e.stitek]);
    if (!v && !r) return;
    if (e.stitek === 'narození dítěte' && !e.zapis && !e.datum) return;   // jen rok a jméno: je na ose, na samostatný krok to nestačí
    const z = e.zapis ? zapisy[e.zapis] : null;
    if (narozeni && (e.rok < narozeni.rok - (narozeni.asi ? 15 : 1) || (v && v[2] === 'birth' && e.rok > narozeni.rok + (narozeni.asi ? 15 : 1)))) return;   // zápis o někom jiném (svatba rodičů, křest jmenovce)
    if (v && v[2] === 'birth') { if (nar) return; nar = e.rok; }   // křest po vlastním narození patří někomu jinému (osoba byla u křtu kmotrou)
    const pribl = e.zapis ? null : e.text.match(PRIBLIZNE);
    let text = bezCitaci(z?.summary || e.text);
    if (r && jmeno && uzNezil(text, jmeno)) return;
    if (z?.summary) text = zkrat(text);
    if (pribl && !pribl[2]) { const zbytek = text.replace(PRIBLIZNE, '').trim(); text = velke(zbytek.replace(/^\(([^()]*)\)$/, '$1').replace(/^[,;]\s*/, '').replace(/^(\d{4}):? (\d+ let)$/, `v roce $1 ${sex === 'F' ? 'měla' : 'měl'} $2`)); }
    else if (pribl) text = velke(text);
    kroky.push({
      klic: klicRadku(e), poradi, rok: e.rok, rokText: pribl ? `${pribl[1].toLowerCase()} ${pribl[3]}` : String(e.rok), datum: e.datum, nadpis: v ? v[sex === 'F' ? 1 : 0] : r,
      text, vek: e.vek?.let ?? null, asi: !!e.vek?.asi, zapis: e.zapis, obr: !!z?.img,
      vlastni: !!v, smrt: e.stitek === 'úmrtí', druh: v ? v[2] : 'residence',
    });
  });
  const konec = Math.max(...kroky.filter((k) => k.smrt && k.vlastni).map((k) => k.klic), -Infinity);
  for (const u of udalostiZFaktu(fakta)) {
    if (Number.isFinite(konec) && u.klic > konec) continue;
    if (nar && u.rok <= nar) continue;
    kroky.push({ ...u, rokText: String(u.rok), poradi: 900, nadpis: 'Práce a bydlení', vek: nar ? u.rok - nar : null, asi: true, zapis: null, obr: false, vlastni: true, smrt: false, druh: 'residence' });
  }
  kroky.sort((a, b) => a.klic - b.klic || a.poradi - b.poradi);
  if (kroky.length < 3) return [];
  return kroky.map(({ klic, poradi, druh, ...k }, i) => {
    const dalsi = kroky[i + 1]?.rok ?? k.rok;
    const m = mista.find((x) => x.t === druh && (druh === 'residence' ? x.y === k.rok && zminena(x.nazev, k.text) : Math.abs(x.y - k.rok) <= 1)) ?? null;
    return {
      ...k, misto: m && { nazev: m.nazev, slug: m.slug, lat: m.lat, lon: m.lon },
      odstup: i ? k.rok - kroky[i - 1].rok : 0,
      svet: i < kroky.length - 1 ? svet.filter((s) => s.rok >= k.rok && s.rok < dalsi) : [],
    };
  });
}

/** „o rok později“, „o 5 let později“; ve stejném roce nic. */
export function odstupText(n) {
  return n <= 0 ? '' : n === 1 ? 'o rok později' : n < 5 ? `o ${n} roky později` : `o ${n} let později`;
}
