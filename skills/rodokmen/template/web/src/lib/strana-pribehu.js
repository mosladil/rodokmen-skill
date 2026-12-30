// Strana rodiny u příběhu: podle lidí, na které odkazuje, jinak podle jeho rodu.
import { people } from './data.js';
import { spolecny, gen } from './strana.js';

const texty = import.meta.glob(['../generated/pribeh.md', '../generated/pribehy/*.md'], { eager: true, query: '?raw', import: 'default' });
/** Číslo předka, ke kterému příběh patří (1 až 3 = víc stran), nebo null. slug '' = hlavní příběh. */
export function predekPribehu(slug, rod) {
  const text = texty[slug ? `../generated/pribehy/${slug}.md` : '../generated/pribeh.md'] ?? '';
  const k = spolecny([...text.matchAll(/\/osoba\/([a-z0-9-]+)\//g)].map((m) => people[m[1]]?.k));
  return rod && (!k || gen(k) < 2 || (gen(rod) <= gen(k) ? k >> (gen(k) - gen(rod)) !== rod : true)) ? rod : k;
}
