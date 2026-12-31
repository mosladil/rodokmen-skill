// Hlavní menu (Base.astro) a přepínače mezi příbuznými stránkami (Prepinac.astro). Na jednom místě, ať menu nekyne:
// co je jen jiný pohled na totéž, patří do přepínače, ne do menu.

/** Jiné pohledy na totéž: [adresa, název]. */
export const POHLEDY = {
  strom: [['/strom/', 'Jedna osoba'], ['/cely-strom/', 'Celý strom'], ['/vejir/', 'Vějíř']],
  mapa: [['/mapa/', 'Mapa'], ['/mista/', 'Obce a stěhování'], ['/domy/', 'Domy']],
  hledani: [['/hledame/', 'Otevřené otázky'], ['/co-najit/', 'Chybějící zápisy'], ['/zadosti/', 'Žádosti úřadům'], ['/denik/', 'Deník']],
};

/** Položky menu; `ma` říká, které stránky web má: { pribehy, kronika, osa, statistiky, promena, cesty, novinky, zadosti }.
 *  Přímý odkaz { nazev, url, ikona }, skupina { nazev, ikona, odkazy: [{ url, nazev, popis, ikona, take: [další adresy] }] }. */
export function menu(ma) {
  const o = (je, url, nazev, popis, ikona, take = []) => je && { url, nazev, popis, ikona, take };
  const dalsi = (skupina) => POHLEDY[skupina].map(([url]) => url).slice(1);
  return [
    ma.pribehy && { nazev: 'Příběhy', url: '/pribehy/', ikona: 'kniha' },
    { nazev: 'Zajímavosti', url: '/zajimavosti/', ikona: 'hvezda' },
    { nazev: 'Předci', ikona: 'lide', odkazy: [
      o(true, '/predci/', 'Seznam předků', 'po generacích', 'lide', ['/osoba/', '/zivot/']),
      o(true, '/rody/', 'Rody', 'rodiny podle příjmení', 'generace', ['/rod/', '/rodina/']),
      o(true, '/strom/', 'Strom a vějíř', 'jedna osoba nebo všichni', 'strom', dalsi('strom')),
      o(ma.osa, '/casova-osa/', 'Časová osa', 'kdo s kým žil', 'pruhy'),
      o(ma.cesty, '/cesta/', 'Cesta časem', 'rodič za rodičem do minulosti', 'cesta'),
      o(ma.promena, '/promena/', 'Proměna rodu', 'v oblečení své doby', 'clovek'),
    ].filter(Boolean) },
    ma.statistiky && { nazev: 'Statistiky', url: '/statistiky/', ikona: 'graf' },
    { nazev: 'Jména', url: '/jmena/', ikona: 'pero' },
    { nazev: 'Místa a doby', ikona: 'mapa', odkazy: [
      o(true, '/mapa/', 'Mapa a obce', 'kde žili a kam se stěhovali', 'mapa', [...dalsi('mapa'), '/misto/', '/dum/']),
      o(true, '/doby/', 'Doby', 'jak se tehdy žilo', 'hodiny'),
      o(true, '/kalendar/', 'Kalendář', 'výročí v rodině', 'kalendar'),
    ].filter(Boolean) },
    { nazev: 'Archiv', ikona: 'archiv', odkazy: [
      o(ma.kronika, '/kronika/', 'Kronika rodu', 'všechny rody popořadě', 'seznam'),
      o(true, '/zapisy/', 'Zápisy z matrik', 'vše, co jsme našli', 'listina', ['/zdroj/']),
      o(ma.zadosti, '/zadosti/', 'Žádosti', 'dotazy na archivy a úřady', 'zadost'),
      o(true, '/hledame/', 'Co hledáme', 'otázky, chybějící zápisy, deník', 'otaznik', ['/co-najit/', '/denik/']),
      o(true, '/pismo/', 'Čtení starého písma', 'slovníček a cvičení', 'pismeno'),
      o(ma.novinky, '/novinky/', 'Co je nového', 'poslední nálezy', 'zvonek'),
    ].filter(Boolean) },
  ].filter(Boolean);
}

/** Je stránka `path` tahle položka, nebo k ní patří? */
export const patri = (polozka, path) => [polozka.url, ...(polozka.take ?? [])].some((u) => path.startsWith(u));

/** Druh stránky pro hledání v textu (filtr Pagefindu); stránky bez druhu se neprohledávají, jen by opakovaly totéž. */
const DRUHY = [['/pribehy/', 'pribehy'], ['/zajimavosti/', 'pribehy'], ['/zdroj/', 'zapisy'], ['/osoba/', 'lide'], ['/rodina/', 'lide'], ['/misto/', 'mista'], ['/dum/', 'mista'], ['/doby/', 'doby']];
export const druhStranky = (path) => DRUHY.find(([u]) => path.startsWith(u))?.[1] ?? null;
