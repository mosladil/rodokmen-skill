// Odkazy na místo v mapě mimo web. Klíč ani skript třetí strany nepotřebují, poloha se odešle až klepnutím.
const bod = (n) => Number(n).toFixed(5);

/** [[popis, adresa]] pro bod na mapě. Mapy.com chce pořadí délka,šířka, Google šířka,délka. */
export const externiMapy = (lat, lon) => [
  ['Google Maps', `https://www.google.com/maps/search/?api=1&query=${bod(lat)}%2C${bod(lon)}`],
  ['Mapy.com', `https://mapy.com/fnc/v1/showmap?center=${bod(lon)},${bod(lat)}&zoom=14&marker=true`],
  ['Naplánovat cestu', `https://www.google.com/maps/dir/?api=1&destination=${bod(lat)}%2C${bod(lon)}`],
];

/** Tytéž odkazy jako HTML do okénka mapy (obsahuje jen čísla a pevné texty). */
export const externiMapyHtml = (lat, lon) => `<div class="ven">${externiMapy(lat, lon)
  .map(([popis, url]) => `<a href="${url.replace(/&/g, '&amp;')}" target="_blank" rel="noopener noreferrer">${popis}</a>`).join(' · ')}</div>`;
