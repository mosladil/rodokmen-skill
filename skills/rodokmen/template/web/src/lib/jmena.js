// Křestní jména z celého jména osoby a sjednocení podob téhož jména. Bez závislostí na datech, ať jde testovat samostatně.

/** Přídomek za jménem, který není příjmení: „Jan Novák starší“, „Jan Novák ml.“. */
const PRIDOMEK = /\s+(?:nej)?(?:star|mlad)ší$|\s+(?:st|ml)\.?$/iu;
/** Druhé příjmení nebo příjmí s uvozujícím slovem: „Jan Novák zvaný Kovář“, „Marie Nováková roz. Malá“ – od něj dál už křestní jméno není. */
const DRUHE = /\s+(?:zvan[ýá]|řečen[ýá]|psan[ýá]|jinak|vulgo|alias|recte|také|též|rozen[ýá]|roz\.|ovdovělá|provdaná|vdov(?:a|ec)|manžel(?:ka)?|žena|dcera|syn|matka|otec)(?=\s).*$/iu;
/** Šlechtický přídomek nebo cizí předložka před příjmením: „Uršula von Lhota“, „Jan Novák de Lhota“. */
const SLECHTA = /\s+(?:von|vom|van|zu[mr]?|de|di|da|du|del|della)\s+\p{L}.*$/u;
/** Místo za příjmením: „Jan Novák z Lhoty“, „Anna Nováková ze Lhoty u Hor“ (příjmení začínající na z je velkým písmenem). */
const PUVOD = /\s+(?:ze?|od|v|ve)\s+\p{Lu}.*$/u;
/** Zástupný znak místo neznámého jména („N. Novák“, „NN Novák“) nebo pouhá iniciála – není to křestní jméno. */
const NEZNAME = /^(?:\p{L}{1,2}\.|N{1,2}|\?+|[-–…]+)$/u;

/** Křestní jména (bez příjmení, závorek, otazníků a přídomku starší/mladší; dvojité jméno = dvě jména). */
export function krestniJmena(jmeno) {
  const bezPrijmeni = /\([^)]*příjmení (?:neznám|nezjiš|není)/i.test(jmeno || '');   // „Anna Marie (rodné příjmení neznámé)“ – obě jsou křestní
  let n = (jmeno || '').replace(/\([^)]*\)/g, ' ').replace(/\s+/g, ' ').trim();
  if (/^otec|^matka|neuveden/i.test(n)) return [];
  n = n.replace(/\s*,.*$/, '');                                   // „Kateřina, vdova Nováková“, „Jan Novák, také Kovář“: za čárkou jméno není
  n = n.replace(DRUHE, '').replace(SLECHTA, '');
  n = n.replace(PUVOD, '');
  while (PRIDOMEK.test(n)) n = n.replace(PRIDOMEK, '');
  const toks = n.split(' ').filter(Boolean);
  const zna = (a) => a.filter((x) => !NEZNAME.test(x));
  if (n.includes(' / ') && !/\S+ \/ \S+ \S+/.test(n)) return zna(toks.filter((x) => x !== '/'));   // „Markéta / Mariana“ – dvě podoby jména, příjmení není
  if (toks.length <= 1 || bezPrijmeni) return zna(toks);       // jen křestní jméno (bez rodného příjmení)
  return zna(toks.slice(0, -1));
}

/** Starší, jinak psané a německé nebo latinské podoby téhož jména. Domácké podoby, které mohou patřit víc jménům
 *  (Mařena, Marina), se záměrně nesjednocují. */
const PODOBY = {
  'Jiří': ['Jiřík', 'Jíra', 'Georg', 'Georgius'], 'Matouš': ['Mathauš', 'Matouž'], 'Josef': ['Jozef', 'Joseph'], 'Tomáš': ['Thomáš', 'Thomas'],
  'Jan': ['Johann', 'Johannes', 'Joannes'], 'Vilém': ['Wilhelm'], 'Šebestián': ['Sebastian', 'Sebastián'], 'Jindřich': ['Hendrich', 'Heinrich'], 'Fridrich': ['Friedrich'], 'Fridricha': ['Friedricha'],
  'František': ['Franz'], 'Václav': ['Wenzel'], 'Pavel': ['Paul'], 'Petr': ['Peter'], 'Jakub': ['Jakob', 'Jacob'], 'Ondřej': ['Andreas'], 'Vavřinec': ['Lorenz'],
  'Ludmila': ['Lidmila', 'Lydmila', 'Ludmilla'], 'Magdalena': ['Magdaléna', 'Majdalena', 'Majdaléna', 'Mandelena', 'Mandalena'], 'Marianna': ['Mariana', 'Mariána'],
  'Kateřina': ['Kateřyna', 'Katharina'], 'Terezie': ['Terezia', 'Teresie', 'Theresia'], 'Johana': ['Johanna'], 'Juliana': ['Juliána', 'Julianna'], 'Rozálie': ['Rosalie', 'Rozalie'],
  'Rozina': ['Rosina'], 'Markéta': ['Margaretha', 'Margarethe'], 'Alžběta': ['Elisabeth'], 'Barbora': ['Barbara'], 'Marie': ['Maria'],
};
const ZAKLAD = new Map(Object.entries(PODOBY).flatMap(([z, p]) => p.map((x) => [x, z])));
/** Podoba, pod kterou se jméno počítá: „Lidmila“ → „Ludmila“. */
export const zakladJmena = (j) => ZAKLAD.get(j) ?? j;

/** Jak se jméno dědilo: nejdelší řada z otce na syna (z matky na dceru) od nejstaršího a kolik lidí ho má po rodiči.
 *  lide = nositelé, ma(p) = nosí to jméno?, rodic(p) = otec syna, matka dcery */
export function dedeni(lide, ma, rodic) {
  const poRodici = (p) => { const r = rodic(p); return r && r !== p && ma(r) ? r : null; };
  let rada = [];
  for (const p of lide) {
    const r = [p];
    for (let x = poRodici(p); x && !r.includes(x); x = poRodici(x)) r.unshift(x);
    if (r.length > rada.length) rada = r;
  }
  return { rada: rada.length > 1 ? rada : [], poRodici: lide.filter(poRodici).length };
}

/** Kdy se jméno nosilo: kolik lidí v každém půlstoletí mezi od a do (roky; lidé bez roku se vynechají). */
export function poPulstoletich(roky, od, do_) {
  const kde = (r) => Math.floor((r - 1) / 50) - Math.floor((od - 1) / 50), zac = Math.floor((od - 1) / 50) * 50 + 1;   // rok 1800 patří do 18. století
  const out = Array.from({ length: kde(do_) + 1 }, (_, i) => ({ od: zac + i * 50, stoleti: Math.floor((zac + i * 50) / 100) + 1, pocet: 0 }));
  for (const r of roky) if (r != null && out[kde(r)]) out[kde(r)].pocet++;
  return out;
}
