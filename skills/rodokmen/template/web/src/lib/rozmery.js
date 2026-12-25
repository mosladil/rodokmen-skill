// Poměr stran výřezu (šířka / výška) při sestavení webu: úzký výřez se dá vedle přepisu, široký nad něj.
import fs from 'node:fs';
import path from 'node:path';

/** Šířka a výška z hlavičky JPEG, nebo null. */
export function rozmeryJpeg(b) {
  if (b.length < 4 || b[0] !== 0xff || b[1] !== 0xd8) return null;
  let i = 2;
  while (i + 9 < b.length) {
    if (b[i] !== 0xff) { i++; continue; }
    const z = b[i + 1];
    if (z >= 0xc0 && z <= 0xcf && z !== 0xc4 && z !== 0xc8 && z !== 0xcc) return { v: b.readUInt16BE(i + 5), s: b.readUInt16BE(i + 7) };
    if (z === 0xff) { i++; continue; }
    if (z === 0x01 || (z >= 0xd0 && z <= 0xd8)) { i += 2; continue; }
    i += 2 + b.readUInt16BE(i + 2);
  }
  return null;
}
export function pomerVyrezu(key) {
  try {
    const r = rozmeryJpeg(fs.readFileSync(path.join(process.cwd(), 'public', 'img', `${key}.jpg`)));
    return r && r.v ? r.s / r.v : null;
  } catch { return null; }
}
