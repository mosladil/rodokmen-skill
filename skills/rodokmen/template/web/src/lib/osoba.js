// Doplňky stránky osoby: povolání, dům, časová osa života, zajímavosti a příběh, které osobu zmiňují.
import GithubSlugger from 'github-slugger';
import site from '../data/site.json';
import { people, families, domy, config } from './data.js';
import { living, timelineRows } from './zivoty.js';
import { ERAS } from './doby.js';
import { dobyZivota, udalostiZivota } from './doba-osoby.js';
import obecne from './udalosti.json';
import { sestavSkupiny, slovaPovolani } from './povolani.js';
import { sestavOsu } from './osa.js';
import { detiPary } from './sourozenci.js';
import { cislaFaktu } from './skupiny-faktu.js';
import { pribuzniOsoby, sOdkazy } from './odkazy-pribehu.js';
import { mdHtml } from './md.js';
import fanSvg from '../generated/fan.svg?raw';

const raw = (glob) => Object.values(glob)[0] ?? '';
const zajRaw = raw(import.meta.glob('../generated/zajimavosti.md', { query: '?raw', import: 'default', eager: true }));
const pribehRaw = raw(import.meta.glob('../generated/pribeh.md', { query: '?raw', import: 'default', eager: true }));

const strip = (t) => t.replace(/^---[\s\S]*?\n---\n/, '');
const osobaRx = /\]\(\/osoba\/([^/)\s]+)\/?\)/g;

const slugger = new GithubSlugger();
const [zajZacatek, ...zajOddily] = strip(zajRaw).replace(/<!--[\s\S]*?-->/g, '').split(/^## /m);
const radek = (s, co) => s.match(new RegExp(`^${co}:\\s*(.+?)\\s*$`, 'm'))?.[1] ?? '';
const zaj = zajOddily.map((s) => {
  const nl = s.indexOf('\n');
  const title = s.slice(0, nl).trim();
  const vse = s.slice(nl + 1);
  const tema = radek(vse, 'Téma');
  // „Řada: slug | co se opakuje; slug | …“ – lidé, u kterých se rodinný vzorec opakuje, od nejstaršího
  const rada = radek(vse, 'Řada').split(';').map((x) => x.split('|').map((y) => y.trim())).filter(([x]) => people[x]).map(([x, text = '']) => ({ p: people[x], text }));
  const body = vse.replace(/^(?:Téma|Řada):.*\n?/gm, '');
  const links = [...body.matchAll(osobaRx)].map((m) => m[1]);
  return { title, id: slugger.slug(title), tema, rada, body, owner: links.find((x) => people[x]) ?? null, mentions: new Set(links) };
});
const pribehMentions = new Set([...strip(pribehRaw).matchAll(osobaRx)].map((m) => m[1]));

/** Text před první zajímavostí a všechny zajímavosti v pořadí souboru (stránka Zajímavosti). */
export const zajimavostiUvod = mdHtml(zajZacatek.replace(/^# .*$/m, '').trim());
// odkazy z řádku „Zápisy:“ patří na stránce Zajímavosti pod „Odkud to víme“, ne pod text
const radekZapisu = /^Zápisy?: (.+)$/gm;
const naWeb = (z) => ({ id: z.id, title: z.title, html: mdHtml(z.body.replace(radekZapisu, '').trim()), rada: z.rada, owner: people[z.owner] ?? null,
  zapisy: [...z.body.matchAll(radekZapisu)].flatMap((m) => [...m[1].matchAll(/\[((?:\\.|[^\]])+)\]\(([^)]+)\)/g)]).map(([, title, odkaz]) => ({ title: title.replace(/\\(.)/g, '$1'), odkaz })) });
export const zajimavosti = zaj.map(naWeb);
/** Výběr po tématech: jen zajímavosti s řádkem „Téma:“, vzorce první; bez témat (starší projekt) prázdný a stránka ukáže všechny. */
export const VZORCE = 'Vzorce v rodině', OSUDY = 'Osudy, které se opakovaly';
const poradi = (t) => (t === VZORCE ? 0 : t === OSUDY ? 1 : 2);
export const zajimavostiTemata = [...new Set(zaj.map((z) => z.tema).filter(Boolean))].sort((a, b) => poradi(a) - poradi(b))
  .map((tema) => ({ tema, polozky: zaj.filter((z) => z.tema === tema).map(naWeb) }));
/** Má-li projekt výběr a k němu další kusy, je všechno na jedné stránce /zajimavosti/vse/ po stoletích. Rok: z nadpisu, z textu, jinak podle zmíněných lidí. */
export const maVsechny = zajimavostiTemata.length > 0 && zaj.some((z) => !z.tema);
const rokZ = (t) => Number(String(t ?? '').match(/(?<!\d)1[5-9]\d\d(?!\d)|(?<!\d)20\d\d(?!\d)/)?.[0]) || null;
const rokKusu = (z) => rokZ(z.title) ?? rokZ(z.rada.map((r) => r.text).join(' ')) ?? rokZ(z.body.replace(/\]\([^)]*\)/g, '')) ?? [...z.mentions].map((s) => rokZ(people[s]?.years)).find(Boolean) ?? rokZ(z.rada[0]?.p.years);
export const zajimavostiPoStoletich = () => {
  const s = new Map();
  zaj.map((z) => ({ ...naWeb(z), rok: rokKusu(z), jen: !z.tema && !z.owner })).sort((a, b) => (a.rok ?? 9999) - (b.rok ?? 9999))
    .forEach((z) => { const c = z.rok && Math.floor((z.rok - 1) / 100) + 1; s.set(c, [...(s.get(c) ?? []), z]); });
  return [...s];
};
/** Kde je zajímavost celá: ve výběru, jinak na stránce osoby, kterou otevírá. */
const kde = (z) => (maVsechny && !z.tema && !people[z.owner] ? `/zajimavosti/vse/#${z.id}` : !zajimavostiTemata.length || z.tema || !z.owner || !people[z.owner] ? `/zajimavosti/#${z.id}` : `/osoba/${z.owner}/`);
export const zajimavostHref = (nadpis) => kde(zaj.find((z) => z.title === nadpis) ?? { tema: 'x', id: '' });

/** Zajímavosti, které osoba otevírá (první odkaz na osobu), a odkazy na ostatní zmínky. */
export function zmínky(slug) {
  const own = zaj.filter((z) => z.owner === slug).map((z) => ({ title: z.title, html: mdHtml(z.body), href: z.tema ? kde(z) : null }));
  const other = zaj.filter((z) => z.owner !== slug && (z.mentions.has(slug) || z.rada.some((r) => r.p.slug === slug))).map((z) => ({ title: z.title, href: kde(z) }));
  if (pribehMentions.has(slug) && config?.pribeh) other.push({ title: config.pribeh.menu || 'Příběh', href: '/pribehy/' });
  return { own, other };
}

/** Dům (čp.), kde žilo víc předků – jen ten první, kde osoba je. */
export function dumOsoby(slug) {
  if (living.has(slug)) return null;
  const h = domy.find((x) => x.people?.[slug] && Object.keys(x.people).length > 1);
  return h ? { href: `/dum/${h.slug}/`, label: `${h.obec} čp. ${h.cp}` } : null;
}

/** Povolání osoby slovy z jejích faktů („mlynář (1763)“); u žijících nic. */
const skupiny = sestavSkupiny(config?.povolani);
/** Povolání i s fakty, ze kterých je web vyčetl (aby šlo chybu poznat na stránce osoby). */
export const povolaniSeZdrojem = (p) => (living.has(p.slug) ? [] : slovaPovolani(p.facts, skupiny).map((x) => ({ text: x.rok ? `${x.slovo} (${x.rok})` : x.slovo, zdroje: x.zdroje || [] })));
export const povolani = (p) => (living.has(p.slug) ? [] : slovaPovolani(p.facts, skupiny).map((x) => (x.rok ? `${x.slovo} (${x.rok})` : x.slovo)));

/** Vyprávění o osobě (data/vypraveni.md) jako HTML s odkazy na příbuzné a s čísly faktů, o které se opírá:
 *  { html, fakta: Set čísel }. Bez vyprávění a u žijících prázdné. */
export function vypraveni(p) {
  if (!p.story || living.has(p.slug)) return { html: '', fakta: new Set() };
  const cisla = cislaFaktu(p.facts);
  const { text, pouzite } = sOdkazy(p.story, pribuzniOsoby(p, people), p.facts, (i) => cisla[i]);
  const videno = new Set();
  const html = mdHtml(text).replace(/⟦(\d+)⟧/g, (_, n) => {
    const id = videno.has(n) ? '' : ` id="z-pribehu-${n}"`;   // sem vede šipka zpět od faktu
    videno.add(n);
    return `<sup class="na-fakt"${id}><a href="#fakt-${n}" aria-label="Fakt ${n}">${n}</a></sup>`;
  });
  return { html, fakta: pouzite };
}

/** Všechny známé děti osoby, nejen ti v přímé linii. */
export function detiOsoby(p) {
  if (!p.child) return [];
  const [ja, on] = p.sex === 'F' ? ['matka', 'otec'] : ['otec', 'matka'];
  return detiPary({ [ja]: p, [on]: people[p.spouse], linie: p.children.map((c) => people[c]) }, ja).map((d) => (d.slug ? { ...d, sex: people[d.slug].sex, den: people[d.slug].facts?.[0]?.match(/^\*\s*(\d{1,2}\.\s?\d{1,2}\.\s?\d{4})/)?.[1] ?? null } : d));
}
/** Časová osa života (pravidla v osa.js); u žijících nic. */
export function osaZivota(p, recs = []) {
  if (living.has(p.slug)) return [];
  return sestavOsu(p, recs, {
    deti: (p.children || []).map((c) => people[c]).filter((c) => c && !living.has(c.slug)),
    partner: p.spouse && !living.has(p.spouse) ? people[p.spouse] : null,
    svatby: p.ownFamily ? families[p.ownFamily]?.marriage : [],
    vsechnyDeti: detiOsoby(p),
    rodice: [people[p.father], people[p.mother]].filter((r) => r && !living.has(r.slug)),
  });
}

/** Doba, ve které osoba žila, pro panel vedle příběhu (doba-osoby.js); u žijících a bez známých let null. */
const zivoty = Object.fromEntries(timelineRows().map((r) => [r.s, r]));
export function doba(p) {
  if (living.has(p.slug)) return null;
  let z = zivoty[p.slug];
  const mezi = p.facts.map((f) => f.match(/^†\s*mezi\D*(?:\d{1,2}\.\s*)*(\d{4})/)).find(Boolean);   // „† mezi únorem 1807 a květnem 1824“: jistě žil jen do 1807
  if (z && mezi) z = { ...z, d: +mezi[1], dq: 'po' };
  else if (z?.dq === 'before') z = { ...z, dq: 'est' };   // „† před 1717“: poslední rok života neznáme
  const po = /[–-]\s*po\s+\d{4}|^\s*\?\s*–\s*po/.test(p.y || '') && !p.facts.some((f) => f.startsWith('†'));   // „1714 – po 1755“
  const x = dobyZivota(z && po ? { ...z, dq: 'po' } : z, ERAS);
  if (!x) return null;
  // prokazatelně žil: od narození (jinak svatby) do úmrtí, jinak do poslední svatby nebo narození dítěte
  const deti = p.children.map((c) => zivoty[c]).filter((c) => c && c.bq === 'exact').map((c) => c.b);
  const znamo = [...(z.m ?? []), ...(p.sex === 'F' ? deti : deti.map((r) => r - 1))];
  const od = z.bq !== 'est' ? z.b : znamo.length ? Math.min(...znamo) : null;
  const konec = z?.dq !== 'est' || po ? z.d : znamo.length ? Math.max(...znamo) : null;
  const obce = site.places.filter((o) => o.lines.some((l) => l.people.includes(p.slug))).map((o) => o.name);
  const narozeni = z.bq !== 'est' ? { rok: z.b, asi: z.bq !== 'exact' } : null;
  const udalosti = udalostiZivota({ od, do: konec, narozeni, obce }, [...obecne.udalosti, ...(config?.udalosti ?? [])]);
  return { ...x, narozeni, udalosti, povolani: slovaPovolani(p.facts, skupiny).map((y) => y.slovo) };
}

/** Je osoba ve vějíři předků (ne každý hluboký předek nebo alias v něm je)? */
const vevejiri = new Set([...fanSvg.matchAll(/<a href="\/osoba\/([^/"]+)\/"/g)].map((m) => m[1]));
export const vVejiri = (slug) => vevejiri.has(slug);
