// Čárové ikony k nadpisům (24 × 24, kreslí je components/Ikona.astro) a výběr ikony podle názvu tématu zajímavostí.
export const IKONY = {
  cesta: '<circle cx="5" cy="18.5" r="2"/><path d="M7 18.5h7.5a3 3 0 0 0 0-6H9.500a3 3 0 0 1 0-6H13"/><path d="M18 9.500c-1.900-2.100-2.800-3.500-2.800-4.700a2.800 2.800 0 0 1 5.600 0c0 1.200-.9 2.600-2.800 4.700z"/>',
  kolebka: '<path d="M3.500 11.500h17a8.500 6.500 0 0 1-17 0zM3.500 11.500a8 8 0 0 1 8-8v8M5 20c4.500 1.700 9.500 1.700 14 0"/>',
  kapka: '<path d="M12 3c3.500 4.500 6 7.500 6 11a6 6 0 0 1-12 0c0-3.500 2.500-6.500 6-11z"/>',
  krouzky: '<circle cx="8.700" cy="12" r="5.700"/><circle cx="15.300" cy="12" r="5.700"/>',
  rozvod: '<circle cx="6.300" cy="13" r="4.300"/><circle cx="17.700" cy="13" r="4.300"/><path d="M13.800 4 10.200 21"/>',
  krizek: '<path d="M12 3v18M6.500 8.500h11"/>',
  prsteny: '<circle cx="8.500" cy="14.500" r="5.500"/><circle cx="15.500" cy="14.500" r="5.500"/><path d="M6.500 5.500 8.500 3l2 2.500L8.500 9z"/>',
  kalendar: '<rect x="3.500" y="5" width="17" height="15.500" rx="2"/><path d="M3.500 10h17M8 2.800V7M16 2.800V7"/><path d="M12 18c-2.300-1.500-3-2.400-3-3.500a1.500 1.500 0 0 1 3-.4 1.500 1.500 0 0 1 3 .4c0 1.100-.7 2-3 3.500z"/>',
  deti: '<circle cx="6" cy="8" r="2.300"/><circle cx="18" cy="8" r="2.300"/><circle cx="12" cy="10.500" r="2.300"/><path d="M2.500 18v-2.500A3.500 3.500 0 0 1 7.500 12.400M21.500 18v-2.500a3.500 3.500 0 0 0-5-3.100M8.500 20.500V18.500a3.500 3.500 0 0 1 7 0v2"/>',
  rodic: '<circle cx="8.500" cy="5.500" r="2.700"/><path d="M3.500 20.500V14a5 5 0 0 1 8.700-3.300"/><circle cx="16.500" cy="12" r="2.200"/><path d="M12.500 20.500V19a4 4 0 0 1 8 0v1.500"/>',
  klas: '<path d="M12 21.500V9M12 9c-2-1.200-2.500-3.500 0-6.500 2.500 3 2 5.300 0 6.500zM12 13.500c-3.200.3-4.800-1.200-5-4.200 3 .1 4.800 1.400 5 4.200zM12 13.500c3.200.3 4.800-1.200 5-4.200-3 .1-4.800 1.400-5 4.200zM12 18.500c-3.200.3-4.800-1.200-5-4.200 3 .1 4.800 1.400 5 4.200zM12 18.500c3.200.3 4.800-1.200 5-4.200-3 .1-4.800 1.400-5 4.200z"/>',
  dum: '<path d="M3 11.500 12 4l9 7.500M5.500 9.700V20h13V9.700M10 20v-5.500h4V20M16 7V4.200"/>',
  kostel: '<path d="M12 2v4M10.300 3.700h3.400M7 20.500V11l5-5 5 5v9.500M3 20.500h18M10.300 20.500v-4.200a1.700 1.700 0 0 1 3.400 0v4.200"/>',
  obec: '<path d="M7 2v4M5.500 3.500h3M3.500 20.500V11L7 6l3.500 5v9.500M10.500 20.500v-6L15.500 10l5.500 4.500v6zM2 20.500h20.500M14 20.500v-3h3v3M7 12.500v2"/>',
  hodiny: '<path d="M6 3h12M6 21h12M7.500 3v3.500c0 2.500 4.500 4 4.500 5.500s-4.500 3-4.500 5.500V21M16.500 3v3.500c0 2.500-4.500 4-4.500 5.500s4.500 3 4.500 5.500V21M10 18.500h4"/>',
  pero: '<path d="M20.500 3C13 3.500 8 8 6.500 15.500L4 20.500M6.500 15.500c5.500.5 10-2 11.500-6l-3-.5 4-1.500c.8-1.500 1.300-3 1.500-4.500M11 20.500h9"/>',
  generace: '<circle cx="12" cy="4.500" r="2.200"/><circle cx="12" cy="12" r="2.200"/><circle cx="12" cy="19.500" r="2.200"/><path d="M12 6.700v3.100M12 14.200v3.100"/>',
  opakovani: '<path d="M4 11.500V10a3.500 3.500 0 0 1 3.500-3.500H20M17 3.500l3 3-3 3M20 12.500V14a3.500 3.500 0 0 1-3.500 3.500H4M7 20.500l-3-3 3-3"/>',
  blesk: '<path d="M13.500 2.500 5 13.500h6.500L10 21.500l9-11.500h-6.500z"/>',
  lahvicka: '<path d="M9 3h6M10 3v4.200C7.500 8 6 10 6 12.500v6A2.500 2.500 0 0 0 8.500 21h7a2.500 2.500 0 0 0 2.500-2.500v-6C18 10 16.500 8 14 7.200V3M12 12v5M9.500 14.500h5"/>',
  mece: '<path d="M4 3.500 16.500 16M20 3.500 7.500 16M14 18.500l4.500-4.500M10 18.500 5.500 14M17 16.500l3.500 3.500M7 16.500 3.500 20"/>',
  kladivo: '<path d="M8.500 3.500h7l3.500 3v3H8.500a3 3 0 0 1 0-6zM12 9.500h3V21h-3z"/>',
  listina: '<path d="M18.500 12V5.500a2 2 0 0 0-2-2h-11a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2H11M7 8h8M7 12h5"/><circle cx="16.500" cy="15.500" r="2.700"/><path d="M15 18v4l1.500-1 1.500 1v-4"/>',
  kniha: '<path d="M12 6.500C10 5 6.500 4.500 3 5v13.500c3.500-.5 7 0 9 1.500 2-1.500 5.500-2 9-1.500V5c-3.500-.5-7 0-9 1.500zM12 6.500V20M6 9c1.200 0 2.200.2 3.200.6M6 12.500c1.200 0 2.200.2 3.200.6"/>',
  clovek: '<circle cx="9.500" cy="8" r="3.500"/><path d="M3 20.500V19a6.500 6.500 0 0 1 13 0v1.500M18.500 3l1 2.300 2.500.2-1.900 1.600.6 2.400-2.200-1.300-2.200 1.300.6-2.400L15 5.500l2.500-.2z"/>',
  svet: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.800 2.600 4 5.600 4 9s-1.200 6.400-4 9c-2.800-2.600-4-5.600-4-9s1.200-6.400 4-9z"/>',
  lide: '<circle cx="9" cy="8" r="3.200"/><path d="M3 19.500v-1a6 6 0 0 1 12 0v1M16 5a3.200 3.200 0 0 1 0 6M17.500 13.200a6 6 0 0 1 3.500 5.300v1"/>',
  strom: '<rect x="9" y="3" width="6" height="4.500" rx="1"/><rect x="3" y="16.500" width="6" height="4.500" rx="1"/><rect x="15" y="16.500" width="6" height="4.500" rx="1"/><path d="M12 7.500V12M6 16.500V12h12v4.500"/>',
  mapa: '<path d="M3 6.500 9 4l6 2.500L21 4v13.500L15 20l-6-2.500L3 20zM9 4v13.500M15 6.500V20"/>',
  graf: '<path d="M3.500 20.500h17M6.500 17v-5M11 17V6.500M15.500 17v-7M20 17V4"/>',
  pruhy: '<path d="M3.500 6h9M8 12h11.500M5 18h8"/>',
  archiv: '<path d="M3.500 4h17v4.500h-17zM5 8.500V20h14V8.500M10 12.500h4"/>',
  seznam: '<path d="M9 6h11.500M9 12h11.500M9 18h11.500M4.500 6h.1M4.500 12h.1M4.500 18h.1" stroke-width="2"/>',
  zadost: '<path d="M3.500 6h17v12.500h-17zM3.500 6.500 12 13l8.500-6.500"/>',
  otaznik: '<circle cx="12" cy="12" r="9"/><path d="M9.500 9.500a2.500 2.500 0 1 1 3.600 2.300c-.8.400-1.100.9-1.100 1.700M12 16.700v.1"/>',
  lupa: '<circle cx="10.500" cy="10.500" r="6.500"/><path d="M15.500 15.500 21 21"/>',
  pismeno: '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8.500 16.500 12 7.500l3.500 9M9.700 13.500h4.600"/>',
  zvonek: '<path d="M6 16.500V11a6 6 0 0 1 12 0v5.500l1.500 1.500h-15zM10 20.500a2.200 2.200 0 0 0 4 0M12 5V3"/>',
  hvezda: '<path d="m12 3 2.700 5.700 6.300.8-4.600 4.300 1.200 6.200L12 17l-5.600 3 1.200-6.200L3 9.500l6.300-.8z"/>',
};

const PODLE_ZNAKU = { '*': 'kolebka', '×': 'krouzky', '⚭': 'krouzky', '⚮': 'rozvod', '†': 'krizek', '⌂': 'dum' };
/** Jméno ikony k události na časové ose podle znaku a štítku („křest“, „práce a bydlení“). */
export function ikonaUdalosti(znak, stitek = '', text = '') {
  if (/^práce/.test(stitek) && /(?:vystoup|přestup|vstoup|vrátil).{0,30}církv|vyznání/i.test(text)) return 'kostel';
  if (znak === '*' && /^křest/.test(stitek)) return 'kapka';
  return PODLE_ZNAKU[znak] ?? (/^práce/.test(stitek) ? 'kladivo' : /^kmotr/.test(stitek) ? 'lide' : 'listina');
}

// Témata pojmenovává rodina sama, proto se ikona hledá podle slova; rozhoduje to, které je v názvu první.
const PODLE_SLOVA = [
  ['generace', /vzor(ec|ce)/], ['opakovani', /opakov/], ['prsteny', /lask|svat[be]|manzel/], ['blesk', /nestest|drama|pohrom|tragedi|pozar/],
  ['lahvicka', /nemoc|zdrav|smrt|umrti|leci/], ['mece', /valk|valec|vojak|vojn/], ['pero', /jmen/], ['dum', /\bdum|\bdom[uyo]|chalup|statk|bydl/],
  ['kladivo', /remesl|prac|povolan|zivnost/], ['listina', /urad|soud|pravo|kurioz|majet|penez|peni/], ['obec', /\bvir[ay]|kostel|cirk|farar|obec|obce|vesni/],
  ['kniha', /pisar|zapis|matri|prame/], ['deti', /\bdet|rodic|sourozen/], ['clovek', /\blid|osobnost|postav|predk/],
  ['svet', /dejin|\bdob[ay]|svet|amerik/], ['cesta', /cest|stehov|puvod/],
];
/** Jméno ikony k tématu; neznámé téma má hvězdu. */
export function ikonaTematu(tema) {
  const t = tema.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase();
  const nalez = PODLE_SLOVA.map(([i, re]) => [i, t.search(re)]).filter(([, p]) => p >= 0).sort((a, b) => a[1] - b[1])[0];
  return nalez ? nalez[0] : 'hvezda';
}
