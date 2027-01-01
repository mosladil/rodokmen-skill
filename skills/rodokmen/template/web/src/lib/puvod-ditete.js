// Dítě svobodné matky a dítě narozené po smrti otce, z vlastních faktů osoby. Bez dat webu, ať jde zkoušet samostatně (tests/osoba/test_puvod.mjs).
const ROK = /(?<!\d)1[5-9]\d\d(?!\d)/;
// fakt o osobě samé; „1900 se jí narodil nemanželský syn“ začíná rokem a mluví o jejím dítěti
const VLASTNI = /^(?:\*|(?:po)?křt[ěe]na?(?!\p{L})|křest|narozena?(?!\p{L})|(?:jako )?nemanžel|(?:z?legitim)|pohrob|otec (?:neuveden|nezapsán|není zapsán|ji |ho |se k n))/iu;
const koren = (jmeno) => (jmeno ?? '').replace(/\(.*?\)|,.*/g, '').trim().split(/\s+/).at(-1).toLowerCase().replace(/(?:ová|á|a|ý|e|o)$/u, '').replace(/e([klcr])$/, '$1');
const den = (facts, znak) => { const m = (facts ?? []).map((f) => String(f).match(new RegExp(`^${znak}\\s*(\\d{1,2})\\.\\s*(\\d{1,2})\\.\\s*(1[5-9]\\d\\d)`))).find(Boolean); return m && Date.UTC(+m[3], m[2] - 1, +m[1]) / 864e5; };

/** null, { druh: 'pohrobek' }, nebo { druh: 'svobodna', otec: 'prihlasil' | 'svatba' | 'pozdeji' | 'neuveden', poMatce }.
 *  prihlasil = otec dítě uznal, svatba = rodiče se později vzali, pozdeji = otce známe odjinud než ze křtu, neuveden = neznáme ho. */
export function puvodDitete(p, otec, matka) {
  const jine = p.sex === 'F' ? /nemanželsk\S* (?:syn|děti|dět)/i : /nemanželsk\S* (?:dcer|děti|dět)/i;
  const fakta = (p.facts ?? []).filter((f) => typeof f === 'string' && VLASTNI.test(f) && !jine.test(f));
  const veta = (p.note ?? '').split(/(?<=[.;])\s+/).filter((v) => /^nemanželsk(?:ý syn|á dcera) /i.test(v) && !jine.test(v));
  const t = [...fakta, ...veta].join(' ; ');
  if (p.fatherUnknown || /(?<!není )nemanžel|před svatbou rodičů|legitimován|otec (?:neuveden|nezapsán|není zapsán)/i.test(t)) {
    const stav = /přihlásil|uznal/i.test(t) ? 'prihlasil' : /legitimován|před svatbou rodičů|rodiče se (?:později )?vzali/i.test(t) ? 'svatba' : otec ? 'pozdeji' : 'neuveden';
    return { druh: 'svobodna', otec: stav, poMatce: Boolean(matka && koren(p.name) === koren(matka.name) && koren(p.name) !== koren(otec?.name)) };
  }
  const n = den(p.facts, '\\*'), u = den(otec?.facts, '†');
  return /pohrob|po smrti otce/i.test(t) || (n && u && n > u && n - u <= 300) ? { druh: 'pohrobek' } : null;
}

/** Věta do karty Rodiče: „Narodila se svobodné matce, otec se k ní později přihlásil“. Neuvedeného otce říká už řádek otce. */
export function puvodVeta(x, sex) {
  const z = sex === 'F', nar = z ? 'Narodila' : 'Narodil';
  if (x?.druh === 'pohrobek') return `${nar} se po smrti otce`;
  return { prihlasil: `${nar} se před svatbou rodičů, otec se k ${z ? 'ní' : 'němu'} přihlásil`, svatba: `${nar} se před svatbou rodičů`, pozdeji: `${nar} se svobodné matce, otec je odvozený z jiných zápisů` }[x?.otec] ?? '';
}
