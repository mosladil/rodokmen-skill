// Která doba patří k osobě (panel vedle příběhu na stránce osoby). Čisté výpočty bez dat webu, test: tests/osoba/test_doba.mjs.
// Hlavní doba = ta, ve které prožila nejvíc let jako dospělá (od 15 let); ostatní doby jejího života se vypíšou pod ní.

const DOSPELOST = 15;
const prunik = (a, b, c, d) => Math.max(0, Math.min(b, d) - Math.max(a, c) + 1);

/**
 * zivot: { b, bq, d, dq } – roky narození a úmrtí a jak jisté jsou ('exact' | 'approx' | 'before' | 'est'), viz timelineRows();
 * dq 'po' = d je poslední rok, kdy je osoba doložená. Kde úmrtí neznáme, věk nemá konec a u 'est' se nevypíšou pozdější doby.
 * eras: [{ id, a, b }]. Vrací null, nebo { hlavni, rok, ostatni: [{ era, vek }], vek, odhad }; věk { od, do, asi } jen se známým narozením.
 */
export function dobyZivota(zivot, eras) {
  if (!zivot || zivot.b == null || zivot.d == null) return null;
  const { b, bq, d, dq } = zivot;
  const zije = eras.map((era) => ({ era, let: prunik(b, d, era.a, era.b) })).filter((x) => x.let > 0);
  if (!zije.length) return null;
  const od = Math.min(b + DOSPELOST, d);
  const dospely = zije.map((x) => ({ ...x, dosp: prunik(od, d, x.era.a, x.era.b) }));
  const hlavni = dospely.reduce((m, x) => (x.dosp > m.dosp || (x.dosp === m.dosp && x.let > m.let) ? x : m)).era;
  const nevi = dq === 'est' || dq === 'po';
  const vek = (era) => (bq === 'est' ? null : { od: Math.max(0, era.a - b), do: nevi && d <= era.b ? null : Math.min(d, era.b) - b, asi: bq !== 'exact' || (!nevi && dq !== 'exact' && d <= era.b) });
  const rok = Math.round((Math.max(od, hlavni.a) + Math.min(d, hlavni.b)) / 2);
  return { hlavni, rok, vek: vek(hlavni), odhad: bq === 'est', ostatni: zije.filter((x) => x.era !== hlavni && (dq !== 'est' || x.era.a < hlavni.a)).map((x) => ({ era: x.era, vek: vek(x.era) })) };
}

/** „od 28 do 41 let“, „do 7 let“, „asi od 20 do 60 let“. */
export function vekText(v) {
  if (!v) return '';
  const t = v.do === null ? (v.od === 0 ? 'od narození' : `od ${v.od} let`) : v.od === 0 ? (v.do === 0 ? 'v roce narození' : `do ${v.do} ${v.do === 1 ? 'roku' : 'let'}`) : v.od === v.do ? `v ${v.od} letech` : `od ${v.od} do ${v.do} let`;
  return v.asi ? `asi ${t}` : t;
}

/**
 * Události, které se staly za života osoby: [{ rok, text, vek, asi, mistni }] od nejstarší, nejvýš `nejvys`.
 * od–do = roky, kdy osoba prokazatelně žila; narozeni { rok, asi } nebo null (pak bez věku). obce = obce osoby (místní události).
 * Přednost mají místní události, pak vaha 2. Co se stalo do čtyř let věku, se vynechá.
 */
export function udalostiZivota({ od, do: konec, narozeni, obce = [] }, udalosti, nejvys = 6) {
  if (od == null || konec == null) return [];
  return udalosti
    .filter((u) => u.rok >= od && u.rok <= konec && (!u.obce || u.obce.some((o) => obce.includes(o))))
    .map((u) => ({ rok: u.rok, text: u.text, mistni: !!u.obce, vek: narozeni ? u.rok - narozeni.rok : null, asi: !!narozeni?.asi, vaha: u.obce ? 3 : u.vaha ?? 1 }))
    .filter((u) => u.vek === null || u.vek >= 5)
    .sort((a, b) => b.vaha - a.vaha || a.rok - b.rok)
    .slice(0, nejvys)
    .sort((a, b) => a.rok - b.rok)
    .map(({ vaha, ...u }) => u);
}

/** Nejhlubší linie: z předků, jejichž cesta k výchozí osobě vede přes `pres` (slug, nebo null = kdokoli), vybere toho
 *  s nejstarším narozením a vrátí slugy od něj k dnešku. lide: { slug: { path } }, rok(slug) → rok narození nebo null;
 *  jistý(slug) = false linii vyřadí (řetěz je tak silný jako nejslabší článek). */
export function nejhlubsiLinie(lide, rok, pres = null, jisty = null) {
  let nej = null;
  for (const [slug, p] of Object.entries(lide)) {
    if (!p.path?.length || (pres && !p.path.includes(pres))) continue;
    if (jisty && !p.path.every(jisty)) continue;
    const r = rok(slug);
    if (r != null && (!nej || r < nej.r || (r === nej.r && p.path.length > nej.path.length))) nej = { r, path: p.path };
  }
  return nej ? nej.path : [];
}
