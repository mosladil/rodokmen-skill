// Všechny známé děti rodiny, nejen to, od kterého pocházíme: z faktu rodiče „děti: Jan 1820, Marie 1822“ a z dalších příbuzných
// (SIDE), kteří jsou podle textu sourozenci. Bez dat webu, aby šlo zkoušet samostatně (tests/osoba).

const krestni = (jmeno) => String(jmeno ?? '').trim().split(/[\s,(]/)[0];
/** Začátek křestního jména, stejný i ve skloňování a zdrobnělině; Marie, Markéta a Martin se liší až čtvrtým písmenem. */
export const kmen = (jmeno) => {
  const j = krestni(jmeno).toLocaleLowerCase('cs').replace(/^maří/u, 'mari');
  return j.slice(0, /^mar./u.test(j) ? 4 : j.length > 3 ? 3 : 2);
};
const SOUROZENEC = /(?<!\p{L})(?:bratr|sestra|bratři|sestry|sourozenci|sourozenec|dvojče|dvojčata)(?!\p{L})(?:\s+(\p{Lu}\p{L}+))?(?:\s+\p{Lu}\p{L}+)?(?:\s*\((\d+)\))?/iu;
const NEJISTE = /nejspíš|pravděpodob|možn|snad|podle věku/i;

/** Je příbuzný ze SIDE sourozenec osoby o? Vrací { jmeno, roky, rok, nejiste, druh: 'vlastni' | 'otec' | 'matka' | 'nevlastni' } nebo null. */
export function sourozenec(s, o) {
  const veta = String(s.text ?? '').split(/\.\s+(?=\p{Lu})/u)[0].slice(0, 200);
  const m = veta.match(SOUROZENEC);
  if (!m || /^(?:\p{L}+ )?děti(?!\p{L})/iu.test(s.name)) return null;
  // „Bratr Josefa Nováka, tedy strýc Heleny“ u Heleny není její bratr
  if (m[2] ? +m[2] !== o.k : m[1] && /^\p{Lu}/u.test(m[1]) && !m[1].toLocaleLowerCase('cs').startsWith(kmen(o.name))) return null;
  const zavorka = s.name.match(/\(([^)]*\d{4}[^)]*)\)/)?.[1] ?? '';
  const rok = +(zavorka || veta).match(zavorka ? /^(?:\*|asi|≈|\s)*(\d{4})/ : /(?:\*|křest|křtěn[aý]?|narozen[aý]?)[^†×]*?(\d{4})/i)?.[1] || null;
  const den = veta.match(/(?:\*|křest|křtěn[aý]?|narozen[aý]?)\s*(\d{1,2}\.\s?\d{1,2}\.\s?\d{4})(?!\d)/iu)?.[1] ?? null;
  const druh = /otcov|otce z|z (?:prvního|druhého|třetího) manželství otce/i.test(veta) && /manželství|nevlastní|polorod/i.test(veta) ? 'otec'
    : /matčin/i.test(veta) ? 'matka' : /nevlastní|polorod|nemanžel|manželství/i.test(veta) ? 'nevlastni' : 'vlastni';
  return { jmeno: s.name.replace(/\s*\(.*$/, '').split(',')[0].trim() || s.name, roky: zavorka || (rok ? `* ${rok}` : ''), rok, den: rok && den?.endsWith(String(rok)) ? den : null, muz: /(?:^|\s)(?:bratr|syn)(?!\p{L})/iu.test(veta) ? true : /(?:^|\s)(?:sestra|dcera)(?!\p{L})/iu.test(veta) ? false : null, nejiste: NEJISTE.test(veta.slice(0, m.index + 1)), druh, zdroj: s };
}

/** Děti z faktu rodiče: [{ jmeno, rok }]; víc manželství v jednom seznamu poznáme podle víc sňatků nebo upřesnění. */
function zFaktu(rodic) {
  const f = (rodic?.facts ?? []).find((x) => /^děti[^:]*:/iu.test(x));
  if (!f) return null;
  const deti = f.replace(/^[^:]*:/, '').split(',').map((x) => x.trim().match(/^(\p{Lu}\p{L}+(?:\s\p{Lu}\p{L}+)*)\D*(\d{4})?/u)).filter(Boolean)
    .map((m) => ({ jmeno: m[1], rok: +m[2] || null, roky: m[2] ? `* ${m[2]}` : '', nejiste: false, druh: 'vlastni' }));
  return { deti, vicManzelstvi: /manželství/i.test(f.split(':')[0]) || rodic.facts.filter((x) => /^(?:\d\.\s*)?[×⚭]/.test(x)).length > 1 };
}

/** Rok narození z let života: „1824–1880“, „≈1662“, „* 1950“; u „? – 1737“, „† 1844“ a „před 1668“ se neví. */
export function rokNarozeni(roky) {
  const m = String(roky ?? '').match(/^\s*\*?\s*(asi|kolem|≈|~)?\s*(\d{4})(?!\d)\s*([?/])?/iu);
  return m ? { rok: +m[2], asi: !!(m[1] || m[3]) } : { rok: null, asi: false };
}

/** Děti páru podle roku narození. linie = děti v přímé linii (mají stránku), kdo = 'otec' | 'matka' | 'oba' (u sourozenců).
 *  Děti jen jednoho z rodičů se ukážou jen u něj; u sourozenců jako nevlastní. */
export function detiPary({ otec = null, matka = null, linie: vsechna = [] }, kdo = 'oba') {
  const linie = vsechna.filter((o, i) => vsechna.findIndex((x) => x.slug === o.slug) === i);   // předek na dvou místech stromu je jedno dítě
  const bok = linie.flatMap((o) => (o.side ?? []).map((s) => sourozenec(s, o)).filter(Boolean));
  const f = [[otec, 'otec'], [matka, 'matka']].sort((a, b) => (b[1] === kdo) - (a[1] === kdo)).map(([r, x]) => [zFaktu(r), x]).find(([r]) => r);   // napřed vlastní seznam osoby
  const zF = f && (!f[0].vicManzelstvi || kdo === f[1]) ? f[0].deti : [];
  const odhad = (x) => /^\s*(?:asi|kolem|≈|~)/iu.test(x.roky ?? '');
  const stejne = (a, b) => kmen(a.jmeno) === kmen(b.jmeno) && (a.rok === b.rok || !a.rok || !b.rok);
  // „asi 1773“ u příbuzného je „1774“ ze seznamu, jen když seznam nemá dítě přesně toho roku
  const vSeznamu = (b) => zF.find((d) => stejne(d, b)) ?? (odhad(b) ? zF.find((d) => kmen(d.jmeno) === kmen(b.jmeno) && Math.abs(d.rok - b.rok) <= 1) : undefined);
  const out = linie.map((o) => ({ slug: o.slug, jmeno: o.name, roky: o.years, ...rokNarozeni(o.years), druh: 'vlastni' }));
  const pridej = (d) => {
    // dítě v linii může mít v seznamu rok křtu, ve stromu odhad: stačí stejné jméno a nejvýš rok rozdílu
    if (out.some((x) => (x.slug ? kmen(x.jmeno) === kmen(d.jmeno) && (!x.rok || !d.rok || Math.abs(x.rok - d.rok) <= 1) : stejne(x, d)))) return;
    out.push(d);
  };
  for (const d of zF) pridej(bok.find((b) => b.rok && vSeznamu(b) === d && !/ a |, /.test(b.jmeno)) ?? d);
  const hromadne = (b) => / a |, /.test(b.jmeno);   // „Matouš a Dorota Novákovi“: jen když je nemáme z faktu po jednom
  for (const b of bok) if (!(hromadne(b) && zF.length) && !(b.rok && vSeznamu(b))) pridej(b);
  return out.filter((d) => kdo === 'oba' || d.druh === 'vlastni' || d.druh === kdo).sort((a, b) => (a.rok ?? 9999) - (b.rok ?? 9999));
}

/** Další manželství osoby z dalších příbuzných („Druhá manželka Jana Nováka, …“): [{ kolikaty: 'Druhá manželka', name }]. */
export function dalsiManzelstvi(p) {
  return (p.side || []).flatMap((s) => {
    const m = String(s.text || '').match(/^((?:první|druh[áý]|třetí|čtvrt[áý]) manžel(?:ka)?)\s+(\p{L}+)/iu);
    return m && kmen(p.name) && m[2].toLocaleLowerCase('cs').startsWith(kmen(p.name)) ? [{ kolikaty: m[1], name: s.name }] : [];
  });
}
