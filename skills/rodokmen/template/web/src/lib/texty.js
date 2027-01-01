// Drobnosti pro psaní textu na stránkách i ve skriptech prohlížeče. Bez dat webu.

/** Velké první písmeno, zbytek beze změny. */
export const velke = (t) => t.charAt(0).toLocaleUpperCase('cs') + t.slice(1);

/** Text do HTML i do atributu v uvozovkách. */
export const esc = (t) => String(t ?? '').replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);

/** Adresa z textu, kterou smí mít odkaz: web, e-mail, stránka webu nebo místo na stránce. Jiné (javascript: apod.) ne. */
export const bezpecnaAdresa = (url) => /^(?:https?:\/\/|mailto:|\/(?![/\\])|#)/i.test(url);
