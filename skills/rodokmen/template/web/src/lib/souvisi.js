// Statistiky říkají, jak to bylo běžně, zajímavosti ukazují konkrétní osudy: která část statistik patří ke kterému tématu.
// Témata si pojmenovává rodina sama, proto se párují podle ikony (lib/ikony.js).
import { ikonaTematu } from './ikony.js';
const CASTI = { svatby: ['prsteny', 'deti'], prace: ['dum', 'kladivo'], zivoty: ['blesk', 'lahvicka'], jmena: ['pero'] };

/** Témata zajímavostí k části statistik: [{ tema, href }]; sedi = která zajímavost patří do výběru větve. */
export const temataCasti = (cast, temata, sedi = () => true) => temata.map((t, i) => ({ tema: t.tema, href: `/zajimavosti/#tema-${i}`, polozky: t.polozky }))
  .filter((t) => CASTI[cast].includes(ikonaTematu(t.tema)) && t.polozky.some(sedi)).map(({ tema, href }) => ({ tema, href }));
/** Část statistik k tématu zajímavostí: kotva, nebo null. */
export const castTematu = (tema) => { const c = Object.keys(CASTI).find((x) => CASTI[x].includes(ikonaTematu(tema))); return c ? { cast: c === 'jmena' ? 'zivoty' : c, kotva: c } : null; };
