// Co ukázat na úvodní stránce, spočítané z dat při každém sestavení. Bez dat webu, aby šlo zkoušet samostatně (tests/uvod).

/** Pořadové číslo dne: výběr na úvodu se podle něj střídá. */
export const dnes = () => Math.floor(Date.now() / 864e5);

/**
 * n položek rovnoměrně z celého seznamu: rozdělí ho na n stejných úseků a z každého vezme jednu, každý den další.
 * Položky v `pevne` jsou vždy a mají přednost; pořadí seznamu zůstává.
 */
export function vyber(seznam, n, den = 0, pevne = []) {
  const jiste = seznam.filter((s) => pevne.includes(s)).slice(0, n);
  const volne = seznam.filter((s) => !jiste.includes(s));
  const m = Math.min(n - jiste.length, volne.length);
  for (let i = 0; i < m; i++) {
    const od = Math.floor((i * volne.length) / m), po = Math.floor(((i + 1) * volne.length) / m);
    jiste.push(volne[od + (den % (po - od))]);
  }
  return seznam.filter((s) => jiste.includes(s));
}

/** Rok narození z „y“ osoby („~1590 – 1679“, „* asi 1611“, „1665“); jen úmrtí nebo zmínka („† 1668“, „doložen 1651“) = null. */
export function rokNarozeni(y) {
  const m = String(y ?? '').match(/^[\s*~≈]*(?:(?:asi|kolem|okolo|před|cca)\s+)?(\d{4})/);
  return m ? Number(m[1]) : null;
}

/** Nejstarší známý předek a nejstarší doložený matrikou: { znamy, dolozeny } s { slug, rok }, nebo null. */
export function nejstarsiPredci(lide) {
  const serazeni = lide.map((p) => ({ slug: p.slug, st: p.st, rok: rokNarozeni(p.y) })).filter((p) => p.rok).sort((a, b) => a.rok - b.rok);
  return { znamy: serazeni[0] ?? null, dolozeny: serazeni.find((p) => p.st === 'doc') ?? null };
}

/** Oddíly „## Nadpis“ z markdownu: [{ nadpis, text (první odstavec bez značek), pribeh (odkazuje na příběh) }]. */
export function oddily(md) {
  return md.replace(/<!--[\s\S]*?-->/g, '').split(/^## /m).slice(1).map((cast) => {
    const [nadpis, ...zbytek] = cast.split('\n');
    const telo = zbytek.join('\n').trim();
    const odstavec = telo.split(/\n\s*\n/).find((o) => !/^\s*(!\[|<|[|>#-])/.test(o)) ?? '';
    return { nadpis: cisty(nadpis), text: cisty(odstavec), pribeh: /\]\(\/pribehy\//.test(telo) };
  }).filter((o) => o.nadpis && o.text);
}
const cisty = (t) => t.replace(/!\[[^\]]*\]\([^)]*\)/g, '').replace(/\[([^\]]*)\]\([^)]*\)/g, '$1').replace(/[*_`]+/g, '').replace(/\s+/g, ' ').trim();

const km = (a, b) => 111 * Math.hypot(a.lat - b.lat, (a.lon - b.lon) * Math.cos((a.lat * Math.PI) / 180));
const median = (cisla) => cisla.sort((a, b) => a - b)[Math.floor(cisla.length / 2)];
/** Rozdělí místa na ta kolem domova (do 500 km od středu) a daleká, aby kvůli jedné cestě za moře nebyla mapa na úvodu přes půl světa. */
export function kolemDomova(mista) {
  if (!mista.length) return { blizko: [], daleko: [] };
  const stred = { lat: median(mista.map((p) => p.lat)), lon: median(mista.map((p) => p.lon)) };
  return { blizko: mista.filter((p) => km(p, stred) <= 500), daleko: mista.filter((p) => km(p, stred) > 500) };
}
