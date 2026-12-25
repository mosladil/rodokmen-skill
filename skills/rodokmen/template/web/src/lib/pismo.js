// Slovníček starých slov v přepisech matrik (slovnicek.json): najde slovo i ve starém pravopisu a řekne, co znamená.
// Čisté funkce bez dat webu, test: tests/pismo/test_pismo.mjs.
import data from './slovnicek.json' with { type: 'json' };

export const JAZYKY = { la: 'latinsky', de: 'německy', cs: 'starší čeština', zk: 'zkratka' };
export const skupiny = data.skupiny;
/** Všechna hesla za sebou; pořadí = číslo hesla v odkazu #slovo-12. */
export const hesla = skupiny.flatMap((s) => s.slova);

/** Zjednodušení starého pravopisu: „Dczerau“ → „dcerau“, „Richtarz“ → „richtar“, „ejusdem“ → „eiusdem“. */
export const zjednodus = (s) => s.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase()
  .replace(/ß/g, 's').replace(/ſ/g, 's').replace(/w/g, 'v').replace(/[jy]/g, 'i').replace(/cz/g, 'c').replace(/rz/g, 'r').replace(/(\p{L})\1+/gu, '$1');

const vzory = hesla.map((h) => new RegExp(`^(?:${h.t})$`));
const pamet = new Map();
/** Číslo hesla pro slovo z přepisu, nebo -1. */
export function heslo(slovo) {
  const z = zjednodus(slovo);
  if (!pamet.has(z)) pamet.set(z, vzory.findIndex((r) => r.test(z)));
  return pamet.get(z);
}

const NEMECKY = /(?<!\p{L})(?:der|und|des|von|aus|dem|den|ist|mit)(?!\p{L})/giu;
/** Text rozdělený na kousky: [{ text, h }], h = číslo hesla nebo -1. Spojením textů vznikne původní přepis. */
export function rozdel(text) {
  const nemecky = (text.match(NEMECKY) || []).length >= 2;
  const out = [];
  let od = 0;
  const pridej = (t, h) => { if (!t) return; if (h < 0 && out.length && out.at(-1).h < 0) out.at(-1).text += t; else out.push({ text: t, h }); };
  for (const m of text.matchAll(/(?:\d{1,2}(?=b(?:e?r|ris?)(?!\p{L})))?\p{L}[\p{L}\p{M}]*/giu)) {
    // „die“ je v německém zápisu člen, v latinském den; samotné „die“ se vysvětlí jen v latinském
    const h = m[0].length < 3 || (nemecky && /^die$/i.test(m[0])) ? -1 : heslo(m[0]);
    pridej(text.slice(od, m.index), -1);
    pridej(m[0], h);
    od = m.index + m[0].length;
  }
  pridej(text.slice(od), -1);
  return out;
}

/** Přepisy k procvičení, od nejmladších k nejstarším: z každého století nejvýš `zeStoleti` kratších zápisů s výřezem,
 *  pokaždé jiná událost (křest, svatba, úmrtí). pomer(klíč) = šířka / výška výřezu; příliš úzký proužek se nedá číst. */
export function cviceni(zapisy, { zeStoleti = 2, pomer = () => null } = {}) {
  const stoleti = new Map();
  for (const r of zapisy) {
    const rok = +(String(r.date).match(/\d{4}/)?.[0] ?? 0);
    if (!r.img || !r.orig || !r.cs || !rok || !['N', 'O', 'Z'].includes(r.kind) || r.orig.length < 70 || r.orig.length > 420) continue;
    const s = Math.ceil(rok / 100);
    // přednost má zápis s označeným místem, bez nečitelných a nejistých slov a s více slovy ze slovníčku
    const slov = rozdel(r.orig).filter((x) => x.h >= 0).length;
    const body = Math.min(slov, 12) + (r.boxes?.length ? 3 : 0) - 4 * (r.orig.match(/\(\?\)|\[|\.\.\./g) || []).length;
    if (!stoleti.has(s)) stoleti.set(s, []);
    stoleti.get(s).push({ r, body });
  }
  const pocet = { N: 0, O: 0, Z: 0 }, out = [];
  for (const [s, x] of [...stoleti].sort((a, b) => b[0] - a[0])) {
    x.sort((a, b) => b.body - a.body);
    for (let n = 0; n < zeStoleti; n++) {
      const druhy = Object.keys(pocet).filter((d) => !out.some((o) => o.stoleti === s && o.r.kind === d)).sort((a, b) => pocet[a] - pocet[b]);
      const v = druhy.map((d) => x.find((y) => y.r.kind === d && y.body > 0 && (pomer(y.r.key) ?? 1) <= 7)).find(Boolean);
      if (!v) break;
      pocet[v.r.kind]++;
      out.push({ stoleti: s, r: v.r });
    }
  }
  return out;
}
