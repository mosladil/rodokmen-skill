// Kontrola povolání, která si web dopočítává z faktů (stránka osoby i Statistiky – stejná funkce).
// Porovná povolání všech osob s posledním schváleným stavem (pracovni/povolani_snimek.json) a vypíše každou změnu
// i s faktem, ze kterého nové povolání pochází. Spouštět po `npm run data`, před nasazením:
//   node web/scripts/povolani-kontrola.mjs            – jen porovnání (kód 1, když se něco změnilo)
//   node web/scripts/povolani-kontrola.mjs --schval   – změny jsou ověřené, uložit jako nový stav
// Pravidlo: povolání zapisovat výslovně („povolání: kovář (1801)“); údaje o jiných lidech u zápisu (křtitel,
// oddávající, bába, svědci, kmotři, úřad) psát jako „okolnosti zápisu: …“ – z těch se povolání nebere.
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';
import { sestavSkupiny, slovaPovolani } from '../src/lib/povolani.js';

const web = join(dirname(fileURLToPath(import.meta.url)), '..');
const snimek = join(web, '..', 'pracovni', 'povolani_snimek.json');
const site = JSON.parse(readFileSync(join(web, 'src', 'data', 'site.json'), 'utf8'));
const sk = sestavSkupiny(site.config?.povolani);

const ted = {};
for (const p of Object.values(site.people)) {
  ted[p.slug] = { jmeno: p.name, povolani: slovaPovolani(p.facts, sk).map((x) => ({ slovo: x.slovo, zdroje: x.zdroje || [] })) };
}
const slova = (o) => (o?.povolani || []).map((x) => x.slovo).sort().join(', ');

if (process.argv.includes('--schval') || !existsSync(snimek)) {
  writeFileSync(snimek, JSON.stringify(ted, null, 1));
  console.log(`Uložen stav povolání (${Object.keys(ted).length} osob): ${snimek}`);
  process.exit(0);
}
const pred = JSON.parse(readFileSync(snimek, 'utf8'));
let zmen = 0;
for (const [slug, o] of Object.entries(ted)) {
  const a = pred[slug] ? slova(pred[slug]) : '(nová osoba)';
  const b = slova(o);
  if (a === b) continue;
  zmen++;
  console.log(`\n${o.jmeno} (${slug})\n  dřív: ${a || '–'}\n  teď:  ${b || '–'}`);
  const stara = new Set((pred[slug]?.povolani || []).map((x) => x.slovo));
  for (const x of o.povolani.filter((x) => !stara.has(x.slovo))) console.log(`  + ${x.slovo} ← ${x.zdroje.join(' | ') || 'údaj „povolání:“'}`);
}
for (const slug of Object.keys(pred)) if (!ted[slug]) { zmen++; console.log(`\n${pred[slug].jmeno} (${slug}): osoba už na webu není`); }
if (zmen) {
  console.log(`\nPOZOR: povolání se změnilo u ${zmen} osob. Každou změnu ověř (patří povolání opravdu té osobě?), oprav fakta, pak --schval.`);
  process.exit(1);
}
console.log('Povolání beze změny.');
