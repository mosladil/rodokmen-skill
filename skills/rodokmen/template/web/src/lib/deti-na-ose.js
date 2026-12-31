// Osa života na stránce osoby: narození mnoha dětí se sbalí do jednoho řádku a mezi události se vloží, co se dělo v zemi. Bez dat webu (tests/osoba/test_nevime.mjs).

export const MNOHO = 5;   // od kolika dětí se jejich narození sbalí

/** Řádky osy s navíc: { souhrn: { pocet, od, do } } před prvním dítětem, sbalene: true u dětí, doba: true u událostí v zemi. */
export function osaSDobou(osa, udalosti = []) {
  const deti = osa.filter((e) => e.stitek === 'narození dítěte'), sbalit = deti.length >= MNOHO, out = [];
  for (const e of osa) {
    if (sbalit && e === deti[0]) out.push({ rok: e.rok, souhrn: { pocet: deti.length, od: e.rok, do: deti.at(-1).rok }, vek: null });
    out.push(sbalit && e.stitek === 'narození dítěte' ? { ...e, sbalene: true } : e);
  }
  for (const u of udalosti) {
    let i = out.findIndex((e) => e.rok > u.rok);   // ve stejném roce až po vlastních událostech
    if (i < 0) i = out.length;
    if (i === out.length && out.at(-1)?.stitek === 'úmrtí') i--;
    out.splice(i, 0, { ...u, doba: true });
  }
  return out;
}
