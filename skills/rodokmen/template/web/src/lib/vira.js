// Vyznání a křest z faktů osoby. Bez dat webu, ať jde zkoušet samostatně (tests/osoba/test_vira.mjs).
// Hlavní je fakt „vyznání: římskokatolické (křest 1890), od 1922 bez vyznání, 1927 československé“; bez něj se vezme, co stojí jinde.
const VIRY = [
  ['československé', /československ\S*\s+c[íi]rk|c[íi]rk\S*\s+československ|^\s*(?:\d{4}\s+)?českosloven/i], ['pravoslavné', /pravoslavn/i], ['židovské', /židov|izraelit|mojžíš/i],
  ['evangelické', /evangeli|luterán|augsbur|augšpur|helvet|reformovan|kalvín|protestant|českobratr/i], ['nekatolické', /nekatol/i],
  ['bez vyznání', /bez vyznání|bezvěř|bez konfes/i], ['katolické', /katol/i],
];
const druh = (t) => VIRY.find(([, r]) => r.test(t))?.[0] ?? null;
const rokZ = (t) => { const m = t.match(/\b(1[5-9]\d\d|20\d\d)\b/g); return m ? +m[0] : null; };
const CIZI = /\b(?:syn|dcer|bratr|sestr|otec|otce|matk|manžel(?!em|kou)|děti|dětí|rodin|vnuk|vnučk)/i;
const VYSTOUPIL = /vystoup\S*(?:\s+\S+){0,2}?\s+(?:z\s+\S*\s*(?:katol\S*\s+)?c[íi]rk|do\s+c[íi]rk|z\s+c[íi]rk)/i;

/** Části oddělené čárkou nebo středníkem, ne uvnitř závorky. */
const casti = (t) => t.split(/[,;](?![^(]*\))/).map((x) => x.trim()).filter(Boolean);

function krok(t, prvni) {
  const venku = t.replace(/\([^)]*\)/g, ' ');
  if (/vystoup|přestup|vstoup/i.test(venku)) {
    const kam = venku.match(/(?:vstoup\S*|přestup\S*|\bdo|\bke?)\s+(.*)$/i)?.[1];
    const nova = kam && druh(kam);
    return { co: nova || 'z církve', rok: rokZ(venku) ?? rokZ(t), zmena: true };
  }
  const co = druh(venku);
  if (co && /tajn/i.test(venku)) return { co, rok: rokZ(t), zmena: false, tajne: true, asi: /nejspíš|pravděpodobně|snad|asi\b/i.test(venku) };   // vedle katolického křtu, ne místo něj
  return co && { co, rok: rokZ(venku) ?? (prvni ? null : rokZ(t)), zmena: /\bod\b|později|návrat|vrátil/i.test(venku) || !prvni };
}

/** [{ co, rok, zmena }] v pořadí života: první je vyznání, ve kterém ho známe, další jsou změny. */
export function vira(facts = []) {
  const f = facts.filter((x) => typeof x === 'string'), hlavni = f.find((x) => /^vyznání\s*:/i.test(x)), jinde = [];
  for (const x of f) {
    if (x === hlavni) continue;
    const t = x.replace(/^okolnosti zápisu:\s*/i, '');
    if (VYSTOUPIL.test(t) || /^(?:[\d. ]+)?přestup/i.test(t)) { if (!/jeho syn|její syn/i.test(t)) jinde.push(krok(casti(t).find((c) => /vystoup|přestup/i.test(c)) ?? t, false)); if (jinde.at(-1)) jinde.at(-1).rok ??= rokZ(t.replace(/\(č[^)]*\)|\(zápis[^)]*\)/g, '')); continue; }
    if (/^bez vyznání/i.test(t)) { jinde.push({ co: 'bez vyznání', rok: rokZ(t), zmena: true }); if (/c[íi]rkve se vrátil/i.test(t)) jinde.push({ co: 'zpět v církvi', rok: null, zmena: true }); continue; }
    const vlastni = /^[*×⚭]|^(?:\d\.?\s*)?[×⚭]|^křest\s+\d|^(?:po)?křtěn/i.test(t);
    const c = vlastni ? t : casti(t.replace(/:/g, ',')).find((y) => /(?:^|\s)(?:ne)?katol(?:ík|ička|ický|ická)\b/i.test(y) && !/rodina|způsob/i.test(y) && !CIZI.test(y));
    const co = c && druh(c);
    if (co && !(vlastni && co === 'katolické')) jinde.push({ co, rok: rokZ(t), zmena: false, kde: /[×⚭]/.test(t.slice(0, 4)) ? 'svatba ' : /^\*|k?křt|křest/i.test(t.slice(0, 8)) ? 'křest ' : '' });   // kostel, kde byla svatba, ještě není jistota
  }
  jinde.sort((a, b) => (a.rok ?? 9999) - (b.rok ?? 9999));
  const out = hlavni ? casti(hlavni.replace(/^vyznání\s*:/i, '')).map((c, i) => krok(c, i === 0)).filter(Boolean) : jinde;
  if (hlavni) for (const j of jinde.filter((x) => x.zmena && x.co !== 'katolické')) {
    const uz = out.find((x) => x.co === j.co);
    if (uz) uz.rok ??= j.rok; else if (!out.some((x) => x.zmena)) out.push(j);
  }
  return out.filter((x, i) => x.co !== out[i - 1]?.co || x.tajne !== out[i - 1]?.tajne);
}

const velke = (t) => t.charAt(0).toUpperCase() + t.slice(1);
/** Kroky jako krátké řádky: ["Katolické", "od 1922 bez vyznání", "od 1927 československé"]. */
export const viraRadky = (kroky, sex) => kroky.map((x, i) => {
  if (x.co === 'z církve') return `${x.rok ? `${x.rok} v` : i ? 'v' : 'V'}ystoupil${sex === 'F' ? 'a' : ''} z církve`;
  if (x.co === 'zpět v církvi') return `později se do církve vrátil${sex === 'F' ? 'a' : ''}`;
  if (x.tajne) { const s = `${x.asi ? 'nejspíš ' : ''}tajně ${x.co}${x.rok ? ` (${x.rok})` : ''}`; return i ? s : velke(s); }
  if (i && x.zmena) return `${x.rok ? `od ${x.rok}` : 'později'} ${x.co}`;
  const t = x.co !== 'katolické' && x.rok ? `${x.co} (${x.kde ?? ''}${x.rok})` : x.co;
  return i ? t : velke(t);
});

const DEN = String.raw`(\d{1,2})\.\s*(\d{1,2})\.(?:\s*(\d{4}))?`;
/** Vlastní křest: { datum: „29. 2. 1756“ nebo null, rok, asi, zapis } z faktů, jinak ze zápisu o křtu na ose (radek z osa.js); neznámý null. */
export function krest(facts = [], radek = null) {
  const zapis = radek?.zapis && radek.stitek === 'křest' && /k[řr]est|křt/i.test(radek.text) ? radek.zapis : null;
  for (const f of facts) {
    if (typeof f !== 'string') continue;
    const narozeni = f.match(/^\*[^;]*?(\d{4})/), hned = /^(?:(?:nejspíš|pravděpodobně|snad)\s+)?(?:křest|(?:po)?křt[ěe]na?)\s/i.test(f);
    if (!f.startsWith('*') && !hned) continue;
    const m = f.match(new RegExp(`(?:křest|křt[ěe]na?)\\)?\\s*(?:(?:nejspíš|pravděpodobně|asi|snad)\\s+)?${DEN}`, 'i'));
    const rok = m && (m[3] ?? narozeni?.[1]);
    if (rok) return { datum: `${+m[1]}. ${+m[2]}. ${rok}`, rok: +rok, asi: /nejspíš|pravděpodobně|snad/i.test(f.slice(0, m.index + m[0].length)), zapis };
  }
  if (!zapis) return null;
  // den v zápisu může být i den narození: když ho fakta uvádějí jako narození, stačí rok
  const den = String(radek.datum ?? '').match(/^\d{1,2}\. \d{1,2}\. \d{4}$/)?.[0];
  return { datum: den && !facts.some((f) => String(f).startsWith(`* ${den}`)) ? den : null, rok: radek.rok, asi: false, zapis };
}
