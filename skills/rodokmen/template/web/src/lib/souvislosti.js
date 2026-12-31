// Věty o době ve Statistikách, když je vybrané století (svatby podle roku svatby, lidé podle narození). Co pro století není, se nenapíše.
// Jen obecně platné pro české země; o rodině samotné mluví čísla.
const DOBY = {
  vzdalenost: {
    17: 'Poddaný potřeboval ke svatbě i k odchodu z panství souhlas vrchnosti, ženich a nevěsta proto bývali odsud, nebo z vedlejší vsi.',
    18: 'Do roku 1781 potřeboval poddaný ke svatbě i k odchodu z panství souhlas vrchnosti. Pak nevolnictví skončilo a stačilo svatbu ohlásit.',
    19: 'Bez nevolnictví a později i díky železnici se lidé stěhovali za prací a brali si častěji někoho z větší dálky.',
    20: 'Rodiny odcházely za prací do měst a páry se častěji potkaly až tam, každý odjinud.',
  },
  svatba: {
    19: 'Plnoletost byla od roku 1812 až ve 24 letech. Kdo byl mladší, potřeboval ke svatbě souhlas otce.',
    20: 'Plnoletost klesla v roce 1919 z 24 na 21 let a v roce 1950 na 18, souhlas rodičů tak potřebovalo méně snoubenců.',
  },
  kdy: {
    20: 'Polní práce a půst už termín svatby tolik neurčovaly. Od roku 1919 šlo mít místo církevní svatby občanskou, v letech 1950 až 1992 platila jen ta.',
  },
  deti: {
    18: 'Zhruba čtvrtina dětí se nedožila prvních narozenin.',
    19: 'Zhruba čtvrtina dětí se nedožila prvních narozenin.',
    20: 'Rodiny se rychle zmenšovaly a naprostá většina dětí už se dožila dospělosti.',
  },
  profese: {
    17: 'Většina lidí žila na vsi a na vrchnostenských polích robotovala.',
    18: 'Většina lidí žila na vsi. Robotu omezily patenty Marie Terezie, skončila až v roce 1848.',
    19: 'V roce 1848 skončila robota a lidé postupně odcházeli z polí do továren a do měst.',
    20: 'Z polí a dílen se odcházelo do továren, na dráhu a do kanceláří.',
  },
  jmena: {
    20: 'Jméno po rodičích, kmotrovi nebo světci ustupovalo, rodiče stále častěji vybírali podle vkusu.',
  },
  zivot: {
    20: 'Naděje dožití při narození se v českých zemích během století zvedla zhruba ze 40 na 75 let, hlavně proto, že přestaly umírat malé děti.',
  },
};
/** Věta o době k části stránky, nebo ''. */
export const souvislost = (cast, stoleti) => DOBY[cast]?.[stoleti] ?? '';
