// Příběhy rodů na jednom místě: hlavní příběh (data/pribeh.md, rod z web.json → pribeh.rod) má stránku
// /pribehy/<rod>/, další příběhy s vlastní stránkou se přidají ve web.json →
// pribehy_rodu: [{"rod": 12, "odkaz": "/pribehy/homolkovi/", "nazev": "Příběh Homolků", "perex": "…"}].
// Používá rozcestník /pribehy/, karty Osm rodů, stránka rodu, úvod a menu.
import { config, lineByK } from './data.js';
import { pribehy as dalsi } from './pribehy.js';
import { frontmatter as main } from '../generated/pribeh.md';
import { seradPribehy } from './poradi-pribehu.js';

export const MAIN_K = config.pribeh?.rod ?? 8;
export const mainSlug = lineByK[MAIN_K]?.slug ?? 'rod';
export const mainHref = config.maPribeh ? `/pribehy/${mainSlug}/` : null;
export const storyByK = {};
const hlavni = mainHref ? { href: mainHref, title: main.title, lead: main.lead ?? '', obr: main.obrazek, erb: main.obrazek_tvar === 'erb', doba: main.doba, rod: MAIN_K, slug: '' } : null;
if (hlavni) storyByK[MAIN_K] = hlavni;
for (const s of config.pribehy_rodu ?? []) {
  if (s?.rod && s?.odkaz) storyByK[s.rod] = { href: s.odkaz, title: s.nazev || 'Příběh rodu', lead: s.perex ?? '', doba: s.doba, rod: s.rod };
}
// další příběhy s vlastní stránkou (web.json → dalsi_pribehy, lib/pribehy.js): s rodem do karty rodu, pokud ji nic nezabralo
export const extraStories = [];
const karta = (p) => ({ href: p.url, title: p.title, lead: p.lead ?? '', obr: p.mod.frontmatter.obrazek, erb: p.mod.frontmatter.obrazek_tvar === 'erb', doba: p.mod.frontmatter.doba, rod: p.rod, slug: p.slug });
for (const p of dalsi) {
  if (p.rod && !storyByK[p.rod]) storyByK[p.rod] = karta(p);
  else extraStories.push(karta(p));
}
export const hasStories = Object.keys(storyByK).length > 0 || extraStories.length > 0;
// všechny příběhy v pořadí čtení: podle doby, o které vyprávějí (hlavička „doba“), jinak rody a pak další příběhy
export const { poradi, podleDoby } = seradPribehy([...Object.values(storyByK), ...(hlavni ? [hlavni] : []), ...extraStories]);
