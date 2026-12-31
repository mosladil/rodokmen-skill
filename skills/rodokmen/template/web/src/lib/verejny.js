// Veřejný život z faktů: rychtář, starosta, legionář, strana. Zkouší se samostatně (tests/osoba/test_verejny.mjs).
// Fakt „veřejný život: člen agrární strany (1924)“ se vypíše tak, jak je; úřady se poznají i z ostatních faktů o osobě samé.
const URADY = ['rychtář', 'purkmistr', 'konšel', 'starosta', 'radní', 'zastupitel', 'poslanec', 'legionář'];
const W = String.raw`(?<![\p{L}])`, K = String.raw`(?![\p{L}])`;
// před úřadem ve stejné části věty mluví o někom jiném: „svědci Jan Nový, rychtář“, „kmotr Jan“, „syn Petra“
const CIZI = /(?<!\p{L})(?:svědc|svědek|svědk|kmotř|kmotra|kmotr\s+(?:\p{L}|$)|otec|otce|syn\p{Ll}*\s|dcer|manžel|zeť|tchán|bratr|ženich|nevěst|poručník|družb|držel|oddal|křtil|soused\s)/iu;
const velke = (t) => t.charAt(0).toUpperCase() + t.slice(1);

/** Roky úřadu tak, jak je známe, přestávky se nezacelují: „1761–1762, 1771–1773“; víc než tři údaje „mezi 1721 a 1745“. */
function rokyText(useky) {
  const u = [...useky].sort((a, b) => a[0] - b[0] || b[1] - a[1]).filter(([a, b], i, vse) => !vse.some(([c, d], j) => j !== i && c <= a && b <= d && (c < a || b < d || j < i)));
  if (!u.length) return '';
  return ` (${u.length > 3 ? `mezi ${u[0][0]} a ${Math.max(...u.map((x) => x[1]))}` : u.map(([a, b]) => (a === b ? a : `${a}–${b}`)).join(', ')})`;
}

/** Krátké řádky: ["Rychtář v Lhotě (1761–1762, 1771–1773)", "Člen agrární strany (1924)"]. */
export function verejnyZivot(facts = [], sex = 'M', years = '') {
  const smrt = +(String(years).match(/(?:†\s*|–)(\d{4})$/)?.[1] ?? 9999);   // zápis po smrti už úřad nedatuje
  const f = facts.filter((x) => typeof x === 'string'), rucne = [], nalez = new Map();
  for (const x of f) {
    const r = x.match(/^veřejný život\s*:\s*(.+)$/i);
    if (r) { rucne.push(...r[1].split(/;(?![^(]*\))/).map((t) => velke(t.trim())).filter(Boolean)); continue; }
    if (sex === 'F' || /^(?:\d\.?\s*)?[×⚭]|^okolnosti zápisu/.test(x)) continue;   // „rychtářka“ bývá žena rychtáře
    for (const cast of x.replace(/^povolání:\s*/i, '').split(/;/)) for (const u of URADY) {
      const m = cast.match(new RegExp(`${W}${u}${K}(?:\\s*\\([^)]*\\)|\\s+a\\s+\\p{Ll}+)?(\\s+ve?\\s+(?:\\p{Lu}\\p{Ll}+\\s?)+)?`, 'u'));
      if (!m || CIZI.test(cast.slice(0, m.index))) continue;
      const n = nalez.get(u) ?? { roky: [], kde: null, jiste: false };
      if (!/^†/.test(x) && !/bývalý|někdejší/i.test(cast)) {
        const vlastni = cast.slice(m.index).match(/\([^)]*\d{4}[^)]*\)/)?.[0];   // „rychtář v Lhotě (1786), pak výměnkář (1802)“
        for (const y of (vlastni ?? x).matchAll(/(?<!\d)(1[5-9]\d\d)(?:\s*(?:[–-]|(?<=mezi (?:roky |lety )?\d{4} )a)\s*(1[5-9]\d\d))?(?!\d)/g)) {
          const od = +y[1], az = +(y[2] ?? y[1]);
          if (od <= smrt) n.roky.push([od, Math.min(az, smrt)]);
        }
      }
      n.kde ??= m[1]?.trim() ?? null;
      n.jiste ||= !/nejspíš|snad|pravděpodobně/i.test(cast.slice(0, m.index));
      nalez.set(u, n);
    }
  }
  const zFaktu = [...nalez].filter(([u]) => !rucne.some((t) => t.toLowerCase().includes(u))).map(([u, n]) => {
    return `${velke(`${n.jiste ? '' : 'nejspíš '}${u}`)}${n.kde ? ` ${n.kde}` : ''}${rokyText(n.roky)}`;
  });
  return [...zFaktu, ...rucne];
}
