// Začátek delšího textu po celých větách.
/** Celé věty, které se vejdou do `nejvic` znaků, aspoň první. Tečka za zkratkou, datem nebo iniciálou větu nekončí. */
export function zacatek(text, nejvic = 200) {
  const vety = String(text ?? '').replace(/\s+/g, ' ').trim().split(/(?<=[^\s.\d]{3}[.!?]|[)“][.!?]|(?<!\d)\d{4}[.!?])\s+(?=[„A-ZÁČĎÉĚÍĽŇÓŘŠŤÚŮÝŽ])/u);
  let out = vety.shift();
  while (vety.length && out.length + vety[0].length < nejvic) out += ` ${vety.shift()}`;
  return out;
}
