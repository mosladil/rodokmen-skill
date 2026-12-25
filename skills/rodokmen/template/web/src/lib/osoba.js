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
const zaj = strip(zajRaw).replace(/<!--[\s\S]*?-->/g, '').split(/^## /m).slice(1).map((s) => {
  const nl = s.indexOf('\n');
  const title = s.slice(0, nl).trim();
  const body = s.slice(nl + 1);
  const links = [...body.matchAll(osobaRx)].map((m) => m[1]);
  return { title, id: slugger.slug(title), body, owner: links[0] ?? null, mentions: new Set(links) };
});
const pribehMentions = new Set([...strip(pribehRaw).matchAll(osobaRx)].map((m) => m[1]));

/** Zajímavosti, které osoba otevírá (první odkaz na osobu), a odkazy na ostatní zmínky. */
export function zmínky(slug) {
  const own = zaj.filter((z) => z.owner === slug).map((z) => ({ title: z.title, html: mdHtml(z.body) }));
  const other = zaj.filter((z) => z.owner !== slug && z.mentions.has(slug)).map((z) => ({ title: z.title, href: `/zajimavosti/#${z.id}` }));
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

/** Časová osa života (pravidla v osa.js); u žijících nic. */
export function osaZivota(p, recs = []) {
  if (living.has(p.slug)) return [];
  return sestavOsu(p, recs, {
    deti: (p.children || []).map((c) => people[c]).filter((c) => c && !living.has(c.slug)),
    partner: p.spouse && !living.has(p.spouse) ? people[p.spouse] : null,
    svatby: p.ownFamily ? families[p.ownFamily]?.marriage : [],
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
