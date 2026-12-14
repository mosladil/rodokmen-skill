// Příběhy rodů na jednom místě: hlavní příběh (data/pribeh.md, rod z web.json → pribeh.rod) má stránku
// /pribehy/<rod>/, další příběhy s vlastní stránkou se přidají ve web.json →
// pribehy_rodu: [{"rod": 12, "odkaz": "/pribehy/homolkovi/", "nazev": "Příběh Homolků", "perex": "…"}].
// Používá rozcestník /pribehy/, karty Osm rodů, stránka rodu, úvod a menu.
import { config, lineByK } from './data.js';
import { pribehy as dalsi } from './pribehy.js';
import { frontmatter as main } from '../generated/pribeh.md';

export const MAIN_K = config.pribeh?.rod ?? 8;
export const mainSlug = lineByK[MAIN_K]?.slug ?? 'rod';
export const mainHref = config.maPribeh ? `/pribehy/${mainSlug}/` : null;
export const storyByK = {};
if (mainHref) storyByK[MAIN_K] = { href: mainHref, title: main.title, lead: main.lead ?? '' };
for (const s of config.pribehy_rodu ?? []) {
  if (s?.rod && s?.odkaz) storyByK[s.rod] = { href: s.odkaz, title: s.nazev || 'Příběh rodu', lead: s.perex ?? '' };
}
// další příběhy s vlastní stránkou (web.json → dalsi_pribehy, lib/pribehy.js): s rodem do karty rodu, pokud ji nic nezabralo
export const extraStories = [];
for (const p of dalsi) {
  if (p.rod && !storyByK[p.rod]) storyByK[p.rod] = { href: p.url, title: p.title, lead: p.lead ?? '' };
  else extraStories.push({ href: p.url, title: p.title, lead: p.lead ?? '' });
}
export const hasStories = Object.keys(storyByK).length > 0 || extraStories.length > 0;
