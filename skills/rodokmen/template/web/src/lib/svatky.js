// Jméno podle svatého: jak daleko od svátku svého patrona se kdo narodil. Dny podle starého církevního kalendáře, ne podle dnešních jmenin.
// Chybí jména, která měla svátek kdykoli (Marie), nebo u kterých se den v českých zemích měnil.
const SVATKY = {
  'Adam': '24.12.', 'Alois': '21.6.', 'Alžběta': '19.11.', 'Anna': '26.7.', 'Antonín': '17.1. 13.6.', 'Apolena': '9.2.', 'Augustin': '28.8.', 'Barbora': '4.12.', 'Bartoloměj': '24.8.',
  'Blažej': '3.2.', 'Cecílie': '22.11.', 'Dorota': '6.2.', 'Eva': '24.12.', 'Florián': '4.5.', 'František': '2.4. 4.10. 3.12.', 'Havel': '16.10.', 'Ignác': '31.7.', 'Jakub': '1.5. 25.7.',
  'Jan': '16.5. 24.6. 27.12.', 'Jiří': '24.4.', 'Josef': '19.3.', 'Karel': '4.11.', 'Kašpar': '6.1.', 'Kateřina': '25.11.', 'Klára': '12.8.', 'Leopold': '15.11.', 'Linhart': '6.11.',
  'Lucie': '13.12.', 'Ludmila': '16.9.', 'Lukáš': '18.10.', 'Magdalena': '22.7.', 'Marek': '25.4.', 'Markéta': '13.7.', 'Martin': '11.11.', 'Matěj': '24.2.', 'Matouš': '21.9.',
  'Melichar': '6.1.', 'Michal': '29.9.', 'Mikuláš': '6.12.', 'Norbert': '6.6.', 'Ondřej': '30.11.', 'Pavel': '25.1. 29.6.', 'Petr': '29.6.', 'Prokop': '4.7.', 'Rozálie': '4.9.',
  'Řehoř': '12.3.', 'Šebestián': '20.1.', 'Šimon': '28.10.', 'Štěpán': '26.12.', 'Terezie': '15.10.', 'Tomáš': '21.12.', 'Urban': '25.5.', 'Václav': '28.9.', 'Valentin': '14.2.',
  'Vavřinec': '10.8.', 'Vincenc': '22.1.', 'Vít': '15.6.', 'Vojtěch': '23.4.', 'Voršila': '21.10.', 'Zuzana': '11.8.',
};
const denRoku = (m, d) => Math.round((Date.UTC(2001, m - 1, Math.min(d, m === 2 ? 28 : 31)) - Date.UTC(2001, 0, 1)) / 864e5);
const dny = (jmeno) => SVATKY[jmeno]?.split(' ').map((s) => { const [d, m] = s.split('.').map(Number); return denRoku(m, d); });

/** Kolik dní dělí narození od nejbližšího svátku patrona (0–182), nebo null, když jméno v seznamu není. */
export function odSvatku(jmeno, m, d) {
  const b = denRoku(m, d);
  const x = dny(jmeno)?.map((s) => Math.min(Math.abs(s - b), 365 - Math.abs(s - b)));
  return x ? Math.min(...x) : null;
}
/** Jaká část roku leží nejvýš `kolik` dní od svátku: tolik by jich vyšlo náhodou. */
export function nahodou(jmeno, kolik) {
  const s = dny(jmeno);
  if (!s) return 0;
  let n = 0;
  for (let b = 0; b < 365; b++) if (s.some((x) => Math.min(Math.abs(x - b), 365 - Math.abs(x - b)) <= kolik)) n++;
  return n / 365;
}
