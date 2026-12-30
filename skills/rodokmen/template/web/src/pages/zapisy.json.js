// Seznam zápisů pro stránku Zápisy z matrik: hledá se v něm přímo v prohlížeči, stránka sama zůstane malá.
import { recordList, people, dateKey } from '../lib/data.js';
export const GET = () => new Response(JSON.stringify([...recordList].sort((a, b) => dateKey(a.date) - dateKey(b.date))
  .map((r) => [r.key, r.title, r.date, r.kindName, r.volume || r.vdesc || '', r.people.map((s) => people[s]?.name).filter(Boolean).join(', ')])),
{ headers: { 'Content-Type': 'application/json' } });
