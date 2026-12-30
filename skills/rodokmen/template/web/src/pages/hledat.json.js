// Seznam pro hledání podle názvu: osoby, rody, obce, domy a příběhy (hledá v něm lib/hledani.js).
import site from '../data/site.json';
import { people, allLines, domy, href } from '../lib/data.js';
import { strana, gen } from '../lib/strana.js';
import { zkratVztah } from '../lib/vztah.js';
import { povolaniSeZdrojem } from '../lib/osoba.js';
import { living } from '../lib/zivoty.js';
import { poradi } from '../lib/stories.js';

export function GET() {
  const out = [
    ...Object.values(people).map((p) => ({ t: 'lide', n: p.name, u: href.person(p.slug), r: living.has(p.slug) ? '' : p.years || '', g: p.gen,
      p: [strana(p.k)?.text, zkratVztah(p.rel).kratce].filter(Boolean).join(' · '), k: povolaniSeZdrojem(p).map((x) => x.text).join(' ') })),
    ...Object.values(allLines).map((l) => ({ t: 'rody', n: l.name, u: href.line(l.slug), p: `rod, ${l.people.length} předků`, g: gen(l.k) })),
    ...site.places.filter((p) => p.slug).map((p) => ({ t: 'mista', n: p.name, u: `/misto/${p.slug}/`, p: p.years ? `obec, ${p.years[0]}–${p.years[1]}` : 'obec', g: 0 })),
    ...domy.map((h) => ({ t: 'mista', n: `${h.obec} čp. ${h.cp}`, u: `/dum/${h.slug}/`, p: 'dům', g: 1 })),
    ...poradi.map((s) => ({ t: 'pribehy', n: s.title, u: s.href, p: s.doba || '', k: s.lead || '' })),
  ];
  return new Response(JSON.stringify(out), { headers: { 'Content-Type': 'application/json' } });
}
