// Pomocník pro prohlížeč DigiArchivu SOA Třeboň (digi.ceskearchivy.cz) – reference/portaly.md.
// Celý soubor vlož JEDNOU do nástroje pro JavaScript v prohlížeči (browser_evaluate / javascript_tool) na stránce
// digi.ceskearchivy.cz. Uloží se do localStorage, takže po každé další navigaci stačí:  eval(localStorage.rodokmenDA)
// Nic nestahuje mimo to, co prohlížeč stejně zobrazuje; tempo dál drží Claude (aspoň 10 s mezi stránkami).
//
//   await zz(x0, y0, x1, y1, m)  přiblíží obdélník ze snímku okna (rohy zápisu) a vrátí trvalý odkaz
//                                /<kniha>/<snímek>/<x>/<y>/<zoom>/0; m = innerWidth / šířka snímku okna, když snímek
//                                okna není v CSS px (snímek 800 px při okně 1400 px → m = 1.75; výchozí 1).
//                                Souřadnice ber z celého snímku po načtení nebo po rs(). Počká, až se prohlížeč snímku
//                                načte, a když se přiblížení nechytí, zkusí ho ještě jednou.
//   await rs()                   vrátí celý snímek (reset přiblížení), počká 2,5 s
//   poznamky()                   text panelu „Index | Poznámky uživatelů“ – dobrovolníci tam píšou rozpis vsí po
//                                snímcích („snímky: 273-281 <obec>“) a výpisy rejstříků → zapiš do mapa_svazku.py
//   oddily()                     z poznámek vybere řádky „snímky: od-do <obec>“ jako příkazy mapa_svazku.py oddil
//   pocet()                      počet snímků knihy
//   knihy()                      na stránce obce (rám „Matriční knihy“) seznam knih: id | text řádku
(() => {
  const kod = String.raw`
  window.daDok = () => { const ds = []; const jdi = d => { ds.push(d);
      d.querySelectorAll('iframe').forEach(f => { try { if (f.contentDocument) jdi(f.contentDocument); } catch (e) {} }); };
    jdi(document); return ds; };
  window.daCekej = ms => new Promise(ok => setTimeout(ok, ms));
  window.daVp = async () => {   // prohlížeč snímku (Zoomify) – po navigaci se načítá ještě několik sekund
    for (let i = 0; i < 30; i++) {
      const f = document.querySelector('iframe[name=ram_obsah]'), w = f && f.contentWindow, vp = w && w.Z && w.Z.Viewport;
      if (vp && vp.getViewW && vp.getViewW() > 0 && vp.getZoom() > 0) return [f, vp];
      await daCekej(500);
    }
    throw new Error('prohlížeč snímku se nenačetl – obnov stránku a zkus to znovu');
  };
  window.zz = async (x0, y0, x1, y1, m) => {
    m = m || 1; [x0, y0, x1, y1] = [x0 * m, y0 * m, x1 * m, y1 * m];
    const [f, vp] = await daVp(), d = f.contentDocument;
    if (!d.getElementById('rodokmen-skryj')) d.head.insertAdjacentHTML('beforeend',
      '<style id="rodokmen-skryj">#navigat_b,#thumbs_b{display:none!important}</style>');
    const r = f.getBoundingClientRect(), z = vp.getZoom(), c = vp.calculateCurrentCenterCoordinates();
    const W = vp.getViewW(), H = vp.getViewH();
    const obr = (x, y) => ({x: (x - r.left - W / 2) / z + c.x, y: (y - r.top - H / 2) / z + c.y});
    const a = obr(x0, y0), b = obr(x1, y1), pred = location.href;
    for (let pokus = 0; pokus < 2 && location.href === pred; pokus++) {   // první pokus se po načtení občas nechytí
      vp.zoomAndPanToView((a.x + b.x) / 2, (a.y + b.y) / 2, Math.min(W / (b.x - a.x), H / (b.y - a.y)));
      await daCekej(6000);
    }
    return location.href;
  };
  window.rs = async () => { const [, vp] = await daVp(); vp.reset(); await daCekej(2500); return location.href; };
  window.poznamky = () => { const t = daDok().map(d => d.body ? d.body.innerText : '').join('\n');
    const i = t.indexOf('Poznámky uživatelů'); return i < 0 ? '(bez poznámek)' : t.slice(i, i + 4000).trim(); };
  window.oddily = () => { const kniha = location.pathname.split('/')[1];
    return [...poznamky().matchAll(/sn[ií]m(?:ky|ek)\s*:?\s*(\d+)\s*[-–]\s*(\d+)\s+([^\n(]+?)\s*(?:\(|\n|$)/gi)]
      .map(m => 'mapa_svazku.py oddil trebon_' + kniha + ' "' + m[3].trim() + '" ' + m[1] + '-' + m[2] + ' --zdroj "poznámka uživatelů"')
      .join('\n') || '(žádný rozpis snímků v poznámkách)'; };
  window.pocet = () => Math.max(0, ...daDok().flatMap(d => [...d.querySelectorAll('select')].map(s => s.options.length)));
  window.knihy = () => daDok().flatMap(d => [...d.querySelectorAll('tr')]).map(tr => {
      const m = tr.innerHTML.match(/id=(\d+)/); return m ? m[1] + ' | ' + tr.innerText.replace(/\s+/g, ' ').trim() : null; })
    .filter(Boolean).filter((v, i, a) => a.indexOf(v) === i).join('\n');
  `;
  localStorage.rodokmenDA = kod;
  eval(kod);
  return 'uloženo: po navigaci eval(localStorage.rodokmenDA); funkce zz, rs, poznamky, oddily, pocet, knihy';
})()
