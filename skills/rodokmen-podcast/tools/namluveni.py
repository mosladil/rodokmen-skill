"""Namluvení dílu v Google AI Studiu přes prohlížeč a kontrola nahrávky. Postup: reference/namluveni.md.

Použití:
  python3 -I namluveni.py skript <text.txt> <stažená.wav> <skript.js> [--mluvci Algieba] [--styl Podcast] [--tts gemini-3.8-flash-tts]
      Vyrobí skript pro Playwright (browser_run_code_unsafe): ověří model, mluvčího a styl, vloží text, ztlumí přehrávání,
      dá Run, počká a nahrávku stáhne. Při chybě vrátí STOP nebo CHYBA a nestáhne nic. Cesty piš celé.
  python namluveni.py cisla <text.txt> <model> <nahrávka.wav>
      Porovná letopočty, věky a počty v textu a v nahrávce. Vypíše podezřelá místa s časem.
  python namluveni.py presne <model> <nahrávka.wav> <od> <do> [<od> <do> …]
      Tři nezávislé přepisy téhož úseku s jistotou u každého slova. Rozhodne, jestli jde o chybu hlasu, nebo přepisu.
  python3 -I namluveni.py opravy <složka oprav> <složka dílu>:<NN> …
      Spojí části k přemluvení (i z víc dílů) do <složka oprav>/cely_dil.txt.
  python3 -I namluveni.py vloz <složka oprav>
      Opravené a rozdělené části (cely_dil.py rozdel <složka oprav> …) vrátí do zvuk/ jejich dílů.
<model> je název nebo složka modelu pro faster-whisper; cisla a presne potřebují faster-whisper, numpy a ffmpeg."""
import argparse
import difflib
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cely_dil

JS = r"""async (page) => {
  const text = @TEXT@;
  const ta = page.getByLabel('Speech block text');
  await ta.first().waitFor({ timeout: 60000 });
  await page.waitForTimeout(4000);
  if (await ta.count() !== 1) return 'STOP: bloků textu je ' + await ta.count();
  const telo = await page.locator('body').innerText();
  const mluvci = (await page.getByRole('button', { name: /Speaker 1 - / }).first().innerText()).trim();
  const styl = (await page.getByRole('button', { name: 'Style' }).first().innerText()).trim();
  if (!telo.includes(@MODEL@)) return 'STOP: jiný model';
  if (!mluvci.includes('Speaker 1 - ' + @MLUVCI@)) return 'STOP: mluvčí ' + mluvci;
  if (!styl.startsWith(@STYL@)) return 'STOP: styl ' + styl;
  await page.evaluate(() => {
    if (window.__ztlumeno) return;
    window.__ztlumeno = true;
    const play = HTMLMediaElement.prototype.play;
    HTMLMediaElement.prototype.play = function () { this.muted = true; return play.call(this); };
  });
  await ta.fill(text);
  const vlozeno = await ta.inputValue();
  if (vlozeno !== text) return 'STOP: vloženo ' + vlozeno.length + ' z ' + text.length + ' znaků';
  const run = page.getByRole('button', { name: /^Run/ }).last();
  if (!(await run.isEnabled())) return 'STOP: Run není aktivní';
  const cas = async () => { const b = await page.locator('body').innerText(); return (b.slice(b.indexOf('Add speech block'), b.indexOf('Run settings')).match(/\d+:\d\d/g) || []).pop() || ''; };
  const predtim = await cas();
  await run.click();
  const start = Date.now();
  const bezi = page.getByRole('button', { name: /Stop/ });
  const pauza = page.locator('button', { hasText: 'pause_circle' });
  await page.waitForTimeout(5000);
  while (Date.now() - start < 1500000 && await bezi.count()) {
    if (await pauza.count()) await pauza.first().click().catch(() => {});
    await page.waitForTimeout(2000);
  }
  const t = await page.locator('body').innerText();
  const stav = { mluvci, styl, znaku: text.length, sekund: Math.round((Date.now() - start) / 1000), bezi: await bezi.count() > 0, prehravac: t.slice(t.indexOf('Add speech block'), t.indexOf('Run settings')) };
  const tl = page.locator('button', { hasText: /^download$/ }).first();
  stav.predtim = predtim; stav.delka = await cas();
  if (stav.bezi || stav.delka === predtim || /^0:0\d$/.test(stav.delka) || t.includes('Failed to generate') || stav.sekund < 5 || !(await tl.count())) return { ...stav, CHYBA: t };
  const [d] = await Promise.all([page.waitForEvent('download', { timeout: 100000 }), tl.click()]);
  await d.saveAs(@CIL@);
  return { ...stav, nazev: d.suggestedFilename(), chyba: await d.failure() };
}
"""


def skript(text, cil, vystup, mluvci, styl, tts):
    t = text.read_text(encoding="utf-8").strip()
    js = JS
    for znacka, hodnota in (("@MODEL@", tts), ("@MLUVCI@", mluvci), ("@STYL@", styl), ("@CIL@", str(cil.expanduser().absolute())), ("@TEXT@", t)):
        js = js.replace(znacka, json.dumps(hodnota, ensure_ascii=False))
    vystup.write_text(js, encoding="utf-8")
    print(f"{vystup}: {len(t)} znaků, {len(t.split())} slov")


def bez(s):
    return "".join(z for z in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(z))


JED = [("jeden|jedna|jedno|jedne|jednoho|jednom|jednu|prvni|prvniho|prvnim|jednim", 1), ("dva|dve|dvou|dvema|druhy|druhe|druheho|druhem|druhou", 2), ("tri|tri|trech|tremi|trem|treti|tretiho|tretim", 3),
       ("ctyri|ctyr|ctyrech|ctyrmi|ctvrty|ctvrteho|ctvrtem|ctvrte|ctvrtou", 4), ("pet|peti|paty|pateho|patem|pate|patou", 5), ("sest|sesti|sesty|sesteho|sestem|seste", 6), ("sedm|sedmi|sedmy|sedmeho|sedmem|sedme", 7),
       ("osm|osmi|osmy|osmeho|osmem|osme", 8), ("devet|deviti|devaty|devateho|devatem|devate", 9), ("deset|deseti|desaty|desateho|desatem|desate", 10)]
TAB = {w: n for ws, n in JED for w in ws.split("|")}
NACT = {"jedenact": 11, "dvanact": 12, "trinact": 13, "ctrnact": 14, "patnact": 15, "sestnact": 16, "sedmnact": 17, "osmnact": 18, "devatenact": 19}
DES = {"dvacet": 20, "dvacat": 20, "tricet": 30, "tricat": 30, "ctyricet": 40, "ctyricat": 40, "padesat": 50, "sedesat": 60, "sedmdesat": 70, "osmdesat": 80, "devadesat": 90}
ZLOZ = {"jeden": 1, "jedna": 1, "dva": 2, "tri": 3, "ctyri": 4, "peta": 5, "sesta": 6, "sedma": 7, "osma": 8, "deveta": 9}
PULKY = {"jedena", "dvaa", "tria", "ctyria", "peta", "sesta", "sedma", "osma", "deveta"}
KON = "|i|y|eho|em|emu|a|e|ou|ych|iny|ky|ti|ity|iti|aty"


def slovo(w):
    if w in TAB: return TAB[w]
    for k, v in NACT.items():
        if w.startswith(k) and w[len(k):] in KON.split("|"): return v
    for k, v in DES.items():
        if w.startswith(k) and len(w) - len(k) <= 3: return v
        for z, j in ZLOZ.items():
            for s in (z + k, z + "a" + k):
                if w.startswith(s) and (len(w) - len(s) <= 3 or w[len(s):].startswith(("ilet", "itilet"))): return v + j
    return None


def cisla(slova):
    """[(slovo, popis)] → [(číslo, popis)]; 1–3 samotná vynechá, přepis je píše různě"""
    rozdelene = []
    for w, misto in slova:
        s = re.fullmatch(r"(\w{2,})(set|sta|ste)", w)
        rozdelene += [(s[1], misto), (s[2], misto)] if s and slovo(s[1]) else [(w, misto)]
    slova = rozdelene
    for k in range(len(slova) - 2, -1, -1):
        if slova[k][0] in PULKY and (slovo(slova[k + 1][0]) or 0) in range(20, 100, 10):
            slova[k:k + 2] = [(slova[k][0] + slova[k + 1][0], slova[k][1])]
    out, i = [], 0
    while i < len(slova):
        w, p = slova[i]
        if re.fullmatch(r"\d+", w):
            v = int(w); i += 1
            while i < len(slova) and re.fullmatch(r"\d{3}", slova[i][0]) and v < 1000 and len(w) <= 3: v = v * 1000 + int(slova[i][0]); i += 1
            if i < len(slova) and slova[i][0].startswith("tisic") and v < 1000: v *= 1000; i += 1
            out.append((v, p)); continue
        celkem, cast, nic, j = 0, 0, True, i
        while j < len(slova):
            s = slova[j][0]; v = slovo(s)
            if v is not None:
                if cast % 10 and cast % 100 not in range(11, 20) and v < 100 and not (cast % 100 == 0): break
                if cast % 100 in range(10, 20): break
                if cast % 100 and v >= 10: break
                cast += v; nic = False
            elif s in ("set", "sta", "ste", "sty") and cast: cast *= 100
            elif s in ("sto", "stu") and not cast: cast = 100; nic = False
            elif s in ("tisic", "tisice", "tisici") : celkem += (cast or 1) * 1000; cast = 0; nic = False
            else: break
            j += 1
        if nic: i += 1; continue
        out.append((celkem + cast, p)); i = j
    return [x for x in out if x[0] > 3]


def prevrat(v):
    return int(f"{v % 10}{v // 10}0") if 20 < v < 100 and v % 10 else v


def jen_zapis(ta, hl):
    """Stejné číslo, jen ho přepis zapsal jinak („osma čtyřicet“ jako 40, 8 + 40 nebo 840)."""
    rozlozene = [y for v in ta for y in ((v % 10, v - v % 10) if 20 < v < 100 and v % 10 > 3 else (v - v % 10,) if 20 < v < 100 and v % 10 else (v,))]
    return not ta or [prevrat(v) for v in ta] == hl or rozlozene == hl or (len(ta) == len(hl) and all(str(h).endswith(str(v)) for v, h in zip(ta, hl)))


def porovnej(text, prepis):
    """text a přepis [[slovo, čas], …] → [(čas, čísla v textu, čísla v nahrávce, okolí v textu, okolí v nahrávce)]"""
    tw = re.findall(r"\w+", re.sub(r"<[^>]*>", " ", text))
    pw = [(s, t) for w, t in prepis for s in re.findall(r"\w+", re.sub(r"(?<=\d)[ .](?=\d{3}\b)", "", w))]
    cek, sly = cisla([(bez(w), i) for i, w in enumerate(tw)]), cisla([(bez(w), i) for i, (w, _) in enumerate(pw)])
    nalezy = []
    for op, a, b, c, d in difflib.SequenceMatcher(None, [v for v, _ in cek], [v for v, _ in sly], autojunk=False).get_opcodes():
        ta, hl = [v for v, _ in cek[a:b]], [v for v, _ in sly[c:d]]
        if op == "equal" or jen_zapis(ta, hl):
            continue
        ia = cek[a][1]
        ib = sly[min(c, len(sly) - 1)][1] if sly else 0
        nalezy.append((pw[ib][1] if pw else 0, ta, hl, " ".join(tw[max(0, ia - 6):ia + 12]), " ".join(w for w, _ in pw[max(0, ib - 6):ib + 12])))
    return nalezy


def kontrola_cisel(text, nazev_modelu, nahravka):
    f = cely_dil.soubor_prepisu(nahravka)
    if not f.exists() or f.stat().st_mtime < Path(nahravka).stat().st_mtime:
        cely_dil.prepis(cely_dil.model(nazev_modelu), cely_dil.nacti(nahravka, "-ar", str(cely_dil.SR)).astype("float32") / 32768, nahravka)
    nalezy = porovnej(text.read_text(encoding="utf-8"), json.loads(f.read_text(encoding="utf-8")))
    print(f"{Path(nahravka).name}: {len(nalezy)} podezřelých míst")
    for t, ta, hl, v_textu, slysim in nalezy:
        print(f"  {int(t // 60)}:{int(t % 60):02d} text {ta} × hlas {hl}\n      text: {v_textu}\n      slyš: {slysim}")


def presne(nazev_modelu, nahravka, casy):
    x, m = cely_dil.nacti(nahravka, "-ar", str(cely_dil.SR)).astype("float32") / 32768, cely_dil.model(nazev_modelu)
    for od, do in zip(casy[::2], casy[1::2]):
        for posun in (0, 3, 8):
            a = max(0, od - posun)
            useky = m.transcribe(x[int(a * cely_dil.SR):int(do * cely_dil.SR)], language="cs", word_timestamps=True, condition_on_previous_text=False)[0]
            print(f"[{a:.0f}–{do:.0f}]", " ".join(f"{w.word.strip()}({w.probability:.2f})" for s in useky for w in s.words if w.start + a >= od - 1))


def opravy(slozka, polozky):
    (slozka / "scenar").mkdir(parents=True)
    mapa = {}
    for i, polozka in enumerate(polozky, 1):
        dil, cast = polozka.rsplit(":", 1)
        zdroj, = (Path(dil) / "scenar").glob(f"{cast}_*.txt")
        jmeno = f"{i:02d}_{zdroj.stem}"
        shutil.copy(zdroj, slozka / "scenar" / f"{jmeno}.txt")
        mapa[jmeno] = str(Path(dil).absolute() / "zvuk" / f"{zdroj.stem}.wav")
    (slozka / "mapa.json").write_text(json.dumps(mapa, ensure_ascii=False, indent=1), encoding="utf-8")
    cely_dil.text(slozka)


def vloz(slozka):
    mapa = json.loads((slozka / "mapa.json").read_text(encoding="utf-8"))
    chybi = [j for j, cil in mapa.items() if not (slozka / "zvuk" / f"{j}.wav").exists() or not Path(cil).exists()]
    if chybi:
        sys.exit(f"Chybí zvuk: {', '.join(chybi)}. Nic neměním.")
    for jmeno, cil in mapa.items():
        shutil.copy(slozka / "zvuk" / f"{jmeno}.wav", cil)
        print("vloženo", cil)


def main():
    p = argparse.ArgumentParser(usage=__doc__)
    p.add_argument("prikaz", choices=["skript", "cisla", "presne", "opravy", "vloz"])
    p.add_argument("zbytek", nargs="+")
    p.add_argument("--mluvci", default="Algieba")
    p.add_argument("--styl", default="Podcast")
    p.add_argument("--tts", default="gemini-3.8-flash-tts")
    a = p.parse_args()
    z = a.zbytek
    if a.prikaz == "skript" and len(z) == 3:
        skript(*map(Path, z), a.mluvci, a.styl, a.tts)
    elif a.prikaz == "cisla" and len(z) == 3:
        kontrola_cisel(Path(z[0]), z[1], z[2])
    elif a.prikaz == "presne" and len(z) >= 4 and len(z) % 2 == 0:
        presne(z[0], z[1], [float(v) for v in z[2:]])
    elif a.prikaz == "opravy" and len(z) >= 2:
        opravy(Path(z[0]), z[1:])
    elif a.prikaz == "vloz" and len(z) == 1:
        vloz(Path(z[0]))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
