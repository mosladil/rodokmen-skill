// Data exported from the research repo by tools/export_web.py (re-run `npm run data` after changes).
import site from '../data/site.json';
import { puvodDitete } from './puvod-ditete.js';

export const { people, families, stats, issues, hypotheses, docs, config } = site;
// dítě svobodné matky, u kterého zápis otce neuvádí: totéž jako zástupný záznam „otec neuveden“ v data/osoby.py
for (const p of Object.values(people)) {
  p.puvod = puvodDitete(p, people[p.father], people[p.mother]);
  if (!p.father && p.puvod?.otec === 'neuveden') p.fatherUnknown = true;
}
for (const f of Object.values(families)) if (!f.father && people[f.child]?.fatherUnknown) f.fatherUnknown = true;
/** Všechny rody včetně rodů ve větvích (LINES s číslem > 15, „sub“). */
export const allLines = site.lines;
/** Osm rodů pradědečků a prababiček (většina stránek pracuje jen s nimi). */
export const lines = Object.fromEntries(Object.entries(site.lines).filter(([, l]) => !l.sub));
/** Rody ve větvích: rod po meči od předka k (s manželkami), např. rod babiččiny matky. */
export const subLines = Object.values(site.lines).filter((l) => l.sub).sort((a, b) => a.k - b.k);
/** Žádosti archivům a úřadům (data/zadosti.md, tools/zadosti.py); prázdné, když web.json nemá "zadosti_na_webu": true. */
export const requests = site.requests ?? [];
/** Co je nového (data/novinky.md, tools/novinky.py), nejnovější první: [{ datum, iso, nadpis, text, zapisy, obr }]. */
export const news = site.news ?? [];
/** Zdroje pod příběhy (tools/zdroje_pribehu.py): { '': hlavní příběh, <slug>: [{ zapis } | { text }] }. */
export const storySources = site.storySources ?? {};
/** Co ještě najít (tools/co_najit.py): { polozky: [{ slug, partner, druh, roky, misto, asi, uroven, urad, kniha }], zbytek, vazby }. */
export const toFind = site.toFind ?? { polozky: [], zbytek: 0 };
/** Nejisté vazby podle toho, kolik předků na nich stojí (tools/vazby.py): { celkem, dolozeno, polozky: [{ slug, pocet }] }. */
export const vazby = { celkem: 0, dolozeno: 0, ...toFind.vazby, polozky: (toFind.vazby?.polozky ?? []).filter((x) => people[x.slug]) };
export const maCoNajit = toFind.polozky.length > 0 || vazby.polozky.length > 0;
export const requestsUpdated = site.requestsUpdated ?? '';
/** Domy předků (web/src/data/domy.json vyrábí tools/export_domy.py; chybí-li soubor nebo je prázdný, stránka Domy se nevytvoří). */
const domyFile = import.meta.glob('../data/domy.json', { eager: true });
export const domy = Object.values(domyFile)[0]?.default ?? [];
export const maDomy = domy.length > 0;
/** Počet rodů slovem pro nadpisy („Osm rodů“). */
export const linesTitle = (n) => (['Žádný rod', 'Jeden rod', 'Dva rody', 'Tři rody', 'Čtyři rody', 'Pět rodů', 'Šest rodů', 'Sedm rodů', 'Osm rodů'][n] ?? `${n} rodů`);
export const root = people[site.root];
export const records = Object.fromEntries(site.records.map((r) => [r.key, r]));
export const recordList = site.records;
export const byK = Object.fromEntries([
  ...Object.values(people).map((p) => [p.k, p]),
  ...Object.entries(site.aliases ?? {}).map(([k, slug]) => [Number(k), people[slug]]),
]);
export const lineByK = Object.fromEntries(Object.values(allLines).map((l) => [l.k, l]));

export const href = {
  person: (slug) => `/osoba/${slug}/`,
  family: (id) => `/rodina/${id}/`,
  line: (slug) => `/rod/${slug}/`,
  record: (key) => `/zdroj/${key}/`,
};

/** Sortable number from dates like "12. 5. 1811", "3/1867", "12/1790", "1797". */
export function dateKey(date) {
  const iso = date.match(/(?<!\d)(\d{4})-(\d{1,2})-(\d{1,2})(?!\d)/);   // 1856-09-21: měsíc je druhý, ne poslední
  if (iso) return Number(iso[1]) * 10000 + Number(iso[2]) * 100 + Number(iso[3]);
  const y = (date.match(/\d{4}/) || ['9999'])[0];
  const parts = date.replace(y, '').match(/\d+/g) || [];
  const [d, m] = parts.length >= 2 ? [parts[0], parts[1]] : [0, parts[0] || 0];
  return Number(y) * 10000 + Number(m) * 100 + Number(d);
}

export const genName = (g) =>
  ['výchozí osoba', 'rodiče', 'prarodiče', 'praprarodiče'][g] ?? `${g}. generace`;

export const statusClass = (st) => ({ doc: 'st-doc', prob: 'st-prob', fam: 'st-fam', mh: 'st-mh' })[st] ?? 'st-unk';
