// Kroky života pro stránku /zivot/<osoba>/ z dat webu (pravidla jsou v zivot.js). Žijící osoby stránku nemají.
import site from '../data/site.json';
import { people, records, dateKey } from './data.js';
import { living } from './zivoty.js';
import { osaZivota, doba } from './osoba.js';
import { krokyZivota } from './zivot.js';

const mista = Object.fromEntries(site.places.map((m) => [m.slug, m]));
const udalosti = new Map();
for (const e of site.events ?? []) {
  const m = mista[e.pl];
  if (!m || m.hypothesis) continue;
  if (!udalosti.has(e.p)) udalosti.set(e.p, []);
  udalosti.get(e.p).push({ y: e.y, t: e.t, nazev: m.name, slug: m.slug, lat: m.lat, lon: m.lon });
}
const pamet = new Map();

/** Zápisy osoby od nejstaršího (stejné pořadí jako na stránce osoby). */
export const zapisyOsoby = (p) => [...new Set(p.records)].filter((r) => records[r]).sort((a, b) => dateKey(records[a].date) - dateKey(records[b].date)).map((r) => records[r]);

export function kroky(slug) {
  if (!pamet.has(slug)) {
    const p = people[slug];
    pamet.set(slug, !p || living.has(slug) ? [] : krokyZivota({
      osa: osaZivota(p, zapisyOsoby(p)), fakta: p.facts, sex: p.sex, jmeno: p.name.split(' ')[0], zapisy: records, mista: udalosti.get(slug) ?? [], svet: doba(p)?.udalosti ?? [], narozeni: doba(p)?.narozeni ?? null,
    }));
  }
  return pamet.get(slug);
}
export const maZivot = (slug) => kroky(slug).length > 0;
