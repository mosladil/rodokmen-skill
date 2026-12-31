// Co o osobě ještě nevíme: rodiče, narození nebo křest, svatba a úmrtí. Bez dat webu, ať jde zkoušet samostatně (tests/osoba/test_nevime.mjs).
// polozky = řádky ze stránky Chybějící zápisy (tools/co_najit.py) k této osobě; osa = řádky z osa.js.

/** { hledat: [{ co, kde, kniha }], bezeStopy: ['rodiče', 'úmrtí (po roce 1866)'] }: kde začít hledat a co zatím nemá ani místo, ani rok. */
export function coNevime(p, { osa = [], polozky = [] } = {}) {
  const sam = osa.filter((e) => !e.pribuzny && !e.pred), leta = String(p.years ?? '');
  // údaj na začátku faktu; „před“, „po“, „asi“ a „mezi“ nejsou známé datum, „nejspíš“ ano
  const fakta = (znak) => (p.facts ?? []).map((f) => f.match(new RegExp(`^(?:\\d\\.\\s*)?(?:(?:nejspíš|pravděpodobně)\\s+)?${znak}\\s*(.*)`, 'u'))?.[1]).filter((t) => t && !/^\(?(?:před|po|asi|mezi|kolem|≈)(?!\p{L})/u.test(t));
  const den = (znak) => fakta(znak).some((t) => /^[^,;]*?\d{1,2}\.\s*(?:\(\?\)\s*)?\d{1,2}\.\s*(?:1\d|20)\d\d/.test(t));
  const zname = (znak, ...stitky) => fakta(znak).some((t) => /^[^,;(]*(?<!\d)(?:1\d|20)\d\d/.test(t)) || sam.some((e) => stitky.includes(e.stitek) && !/^asi\s/.test(e.text ?? ''));
  const hledat = [], bezeStopy = [];
  const pridej = (druh, co, znak, stitky, asi = '') => {
    if (den(znak)) return;   // datum známe, chybí jen zápis: ten je na stránce Chybějící zápisy
    const x = polozky.find((y) => y.druh === druh);
    if (x) hledat.push({ co: co.charAt(0).toUpperCase() + co.slice(1), kde: `${x.asi ? 'asi ' : ''}${x.misto}, ${x.roky}`, kniha: x.kniha ?? null });
    else if (!zname(znak, ...stitky)) bezeStopy.push(co + (asi && ` (${asi})`));
  };
  // co aspoň víme: „nejpozději 1782“, „mezi roky 1810 a 1816“, „asi 1711“; z faktu, jinak z let života
  const priblizne = (znak, zLet) => {
    const f = (p.facts ?? []).map((x) => x.match(new RegExp(`^(?:\\d\\.\\s*)?${znak}\\s*(před|po|asi|kolem|mezi)(?!\\p{L})([^,;(]*)`, 'u'))).find((m) => /(?<!\d)(?:1\d|20)\d\d/.test(m?.[2] ?? ''));
    const roky = f?.[2].match(/(?<!\d)(?:1\d|20)\d\d(?!\d)/g);
    if (f?.[1] === 'mezi' && roky.length > 1 && roky[0] !== roky.at(-1)) return `mezi roky ${roky[0]} a ${roky.at(-1)}`;
    const m = f ? [null, f[1], roky[0]] : leta.match(zLet);
    return m ? `${m[1] === 'před' ? (/\d\.\s*\d/.test(f?.[2] ?? '') ? 'nejpozději' : 'před rokem') : m[1] === 'po' ? 'po roce' : 'asi'} ${m[2]}` : '';
  };
  pridej('narození', 'křest', '(?:\\*|(?:křest|pokřtěna?)(?=\\s+(?:(?:nejspíš|pravděpodobně)\\s+)?\\d))', ['narození', 'křest'], priblizne('\\*', /^\s*\*?\s*(asi|kolem|≈|~)\s*(\d{4})/));
  const chybi = [!p.father && !p.fatherUnknown && 'otec', !p.mother && 'matka'].filter(Boolean);
  if (chybi.length) bezeStopy.push(chybi.length > 1 ? 'rodiče' : chybi[0]);
  if (p.child) pridej('sňatek', 'svatba', '[×⚭]', ['sňatek'], priblizne('[×⚭]', /(?!)/));
  pridej('úmrtí', 'úmrtí', '†', ['úmrtí'], priblizne('†', /(?:†|–)\s*(před|po|asi|≈)\s*(\d{4})/));
  return { hledat, bezeStopy };
}
