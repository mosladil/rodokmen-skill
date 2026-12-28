"""Kontrola a stav dílu podcastu.

python3 -I podcast.py sumar     <složka dílu>   má každé období sumáře Čechy, místo, život lidí, dopad na člověka a rodinu?
python3 -I podcast.py opakovani <složka dílu>   kde scénář mluví o věcech podrobně vyložených v jiném dílu
python3 -I podcast.py kontrola  <složka dílu>   délka částí, hustota jmen a čísel (ukazatele, ne zákazy)
python3 -I podcast.py kotvy     <složka dílu>   ví posluchač na začátku částí i během nich, jaký je rok a kdo z rodiny žil?
python3 -I podcast.py zakazy    <složka dílu>   není v dílu něco, co uživatel odmítl (zakazy.txt)?
python3 -I podcast.py zlozvyky  <složka dílu>   slova a obraty, které se v dílu opakují
python3 -I podcast.py pomer     <složka dílu>   kolik slov má která vrstva, podle vrstvy.txt
python3 -I podcast.py mereni    <složka dílu>   změří díl a zapíše ho do podcast/MERENI.csv (viz reference/mereni.md)
python3 -I podcast.py namluveno <složka dílu> [část…]   zapamatuje texty, ke kterým je hotový zvuk
python3 -I podcast.py stav      <složka dílu>   co je potřeba znovu namluvit
python3 -I podcast.py svy       <složka dílu>   neopakuje začátek části, co řekl konec předchozí?
python3 -I podcast.py pocty     <složka dílu>   věk, „kdo je doma“, „nevíme“, předbíhání, hodnotící uvození citátů a výklad ve víc částech za celý díl
"""
import csv
import hashlib
import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

SLOV_ZA_MINUTU = 130
VELKE = "A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ"
MALE = "a-záčďéěíňóřšťúůýž"
JMENO = re.compile(rf"\b[{VELKE}][{MALE}]+(?: [{VELKE}][{MALE}]+)+")
ROK = re.compile(
    r"\b(?:(?:čtrnáct|patnáct|šestnáct|sedmnáct|osmnáct|devatenáct) set|1[4-9]\d\d\b|20\d\d\b)", re.I)

CISLO = re.compile(
    r"\b(?:\d+|(?:dva|tři|čtyři|pět|šest|sedm|osm|devět)(?:cet|cát|desát|náct)?\w*|deset\w*|jedenáct\w*|čtrnáct\w*|patnáct\w*"
    r"|devatenáct\w*|sto|stě|sta|set|tisíc\w*)\b", re.I)
NEVIME = re.compile(r"\b(?:nevíme|neví se|neumíme|neříkají?|neuvádí|nikde nestojí|mlčí|(?:se|ho|ji|je) nenaš\w+)\b", re.I)
CASTKA = re.compile(r"\b(?:kop(?:a|y|u|ou|ách|ami)?|zlat(?:ý|ých|é|ými)|krejcar\w*|groš\w*|korun\w*)\b", re.I)
KUPNI_SILA = re.compile(r"\b(?:kr[aá]v\w*|mzd\w*|vydělal\w*|měsíc\w* práce|rok\w* práce|dn\w* práce)\b", re.I)
ODKAZ_NA_ROK = re.compile(r"ve? (?:stejném|témž|tom) roce|(?:téhož|toho) roku|rok (?:předtím|nato|poté)|(?:rok|roky|let) (?:po|před) (?!konc)|\bo \w+ (?:rok|roky|let) později", re.I)
BEZ_JMENA = re.compile(r"\b(?:válk|válc|válek|povstání|mír(?:u|em)?\b)", re.I)
JMENO_UDALOSTI = re.compile(r"třicetilet|sedmilet|světov|slezsk|prusk|napoleon|dědictví|selské", re.I)
ZACATEK_SLOV = 70
VATA = ("tedy", "totiž", "přitom", "ovšem", "však", "vlastně", "nejspíš", "možná", "asi", "prý", "přesto", "také", "ještě")
HODNOCENI = ("typ", "zmena", "porozumeni", "ztraceno", "bez_opory", "posluchacu", "nit", "pozornost", "vtazeni", "lide", "dejiny",
             "pomer", "vyhrady", "dalsi", "poslech")

VRSTVY = ("Čechy", "místo", "jak se žilo", "ženy a děti", "co to znamenalo pro člověka", "most k rodině")
UDALOST = ("co to bylo", "proč vznikl[aoy]?", "kdo", "průběh a konec", "v našem kraji", "pro obyčejného člověka")
HLEDANI = "Jak jsme předky našli"
KROKY_HLEDANI = ("nejstarší předek", "cesta k němu", "prameny", "proč ne dál", "omyly a nejistoty", "co by ještě pomohlo")


def chybi(text, radky):
    return [r for r in radky if not re.search(rf"^- (?:\*\*)?{r}:(?:\*\*)?(?: *\S| *\n +\S)", text, re.M)]


def sumar(dil):
    cely = (dil / "sumar.md").read_text(encoding="utf-8")
    latka = re.search(r"^## 5\..*?(?=^## 6\.)", cely, re.M | re.S)
    obdobi = re.split(r"^### ", latka.group() if latka else "", flags=re.M)[1:]
    hledani = [t for t in obdobi if t.startswith(HLEDANI)]
    obdobi = [t for t in obdobi if t not in hledani]
    if not obdobi:
        sys.exit("CHYBA: oddíl 5 nemá žádné „### Období …“.")
    chyby = [f"{HLEDANI}: chybí „{r}“" for t in hledani for r in chybi(t, KROKY_HLEDANI)]
    if re.search(r"\bdil: *1\b", cely) and not hledani:
        chyby.append(f"první díl řady nemá „### {HLEDANI}“")
    for text in obdobi:
        nazev = text.splitlines()[0]
        if not nazev.startswith("Období"):
            chyby.append(f"{nazev}: nadpis má začínat „Období“")
        chyby += [f"{nazev}: chybí „{v}“" for v in chybi(text, VRSTVY)]
        udalosti = re.findall(r"^#### Událost: (.*)\n((?:(?!#### ).*\n?)*)", text, re.M)
        if not udalosti:
            chyby.append(f"{nazev}: chybí „#### Událost: …“, vysvětlená velká událost")
        chyby += [f"{nazev}, {jmeno}: chybí „{r.split('[')[0]}“" for jmeno, telo in udalosti for r in chybi(telo, UDALOST)]
        if not re.search(r"^#### (?!Událost:)", text, re.M):
            chyby.append(f"{nazev}: chybí událost rodiny (####)")
    if not re.search(r"^- jména pro kontrolu: \S", cely, re.M):
        chyby.append("oddíl 4: chybí „### Kdo z nás tehdy žil“ s řádkem „- jména pro kontrolu: …“")
    if not re.search(r"^- \*\*Kupní síla", cely, re.M):
        chyby.append("oddíl 7: chybí „- **Kupní síla <roky>:** …“")
    hl = hlavicka(dil)
    if hl.get("druh", "").strip() not in ("časový", "podrobný", "vzpomínkový", "o místě"):
        chyby.append("hlavička: druh má být časový / podrobný / vzpomínkový / o místě")
    if not re.match(r"desetiletí|měsíce", hl.get("tempo", "").strip()):
        chyby.append("hlavička: chybí „tempo: desetiletí“ nebo „tempo: měsíce“")
    if hl.get("druh", "").strip() == "vzpomínkový" and not hl.get("tema", "").strip().startswith("žádné"):
        chyby.append("hlavička: vzpomínkový díl nemá téma, „tema: žádné“")
    if not (dil / "co_bylo_drive.md").exists():
        chyby.append("chybí co_bylo_drive.md: co zaznělo ve starší verzi a kam to přišlo (krok 5)")
    if chyby:
        sys.exit("CHYBA:\n" + "\n".join(chyby))
    print(f"{len(obdobi)} období, každé má Čechy, místo, život lidí, dopad na člověka, rodinu a vysvětlenou událost.")


def casti(dil):
    soubory = sorted((dil / "scenar").glob("*.txt"))
    if not soubory:
        sys.exit(f"V {dil / 'scenar'} nejsou žádné části (*.txt).")
    return soubory


def otisk(soubor):
    return hashlib.sha256(" ".join(soubor.read_text(encoding="utf-8").split()).encode()).hexdigest()[:12]


def kontrola(dil):
    videna, celkem = set(), 0
    print(f"{'část':<34}{'slov':>6}{'min':>6}{'roky':>6}{'nová jména':>12}")
    for soubor in casti(dil):
        text = soubor.read_text(encoding="utf-8")
        slov = len(text.split())
        nova = set(JMENO.findall(text)) - videna
        videna |= nova
        celkem += slov
        print(f"{soubor.stem:<34}{slov:>6}{slov / SLOV_ZA_MINUTU:>6.1f}{len(ROK.findall(text)):>6}{len(nova):>12}")
    print(f"celkem {celkem} slov, asi {celkem / SLOV_ZA_MINUTU:.0f} minut")


def kotvy(dil):
    m = re.search(r"^- jména pro kontrolu: (.+)$", (dil / "sumar.md").read_text(encoding="utf-8"), re.M)
    if not m:
        sys.exit("CHYBA: sumář nemá v oddílu 4 „### Kdo z nás tehdy žil“ s řádkem „- jména pro kontrolu: …“.")
    rodina, chyby, hl = re.compile(m[1].strip()), [], hlavicka(dil)
    o_miste, mesice = hl.get("druh", "").strip() == "o místě", hl.get("tempo", "").startswith("měsíc")
    hlidat = [("rok", ROK)] + ([] if o_miste else [("někdo z rodiny", rodina)])
    for cast in casti(dil):
        text = cast.read_text(encoding="utf-8")
        zacatek = " ".join(text.split()[:ZACATEK_SLOV])
        for co, vyraz in hlidat:
            if not vyraz.search(zacatek) and not (mesice and co == "rok"):
                chyby.append(f"{cast.stem}: na začátku chybí {co}: „{zacatek[:90]}…“")
            mista = [0] + [len(text[:n.start()].split()) for n in vyraz.finditer(text)] + [len(text.split())]
            for a, b in zip(mista, mista[1:]):
                if b - a > 2 * SLOV_ZA_MINUTU:
                    chyby.append(f"{cast.stem}: {(b - a) / SLOV_ZA_MINUTU:.1f} min nezazní {co}, od „{' '.join(text.split()[a:a + 10])}…“")
    if chyby:
        sys.exit("DOPLNIT ORIENTACI:\n" + "\n".join(chyby))
    print("Každá část začíná rokem a někým z rodiny a nikde nechybí déle než dvě minuty.")


def zakazy(dil):
    soubor, poruseno = dil / "zakazy.txt", []
    if not soubor.exists():
        sys.exit("CHYBA: chybí zakazy.txt, co uživatel v dílu nechce (krok 7).")
    for radek in soubor.read_text(encoding="utf-8").splitlines():
        if not radek.strip() or radek.startswith("#"):
            continue
        vyraz, kde, proc = (p.strip() for p in radek.split(" | "))
        for cast in casti(dil):
            if kde != "nikde" and re.search(kde, cast.stem):
                continue
            for veta in re.split(r"(?<=[.!?“])\s+", cast.read_text(encoding="utf-8")):
                if re.search(vyraz, veta, re.I):
                    poruseno.append(f"{cast.stem}: {veta[:110]} ({proc})")
    if poruseno:
        sys.exit("CHYBA, tohle uživatel nechce:\n" + "\n".join(poruseno))
    print("Nic, co uživatel odmítl, v dílu není.")


def zlozvyky(dil):
    texty = {s.stem: s.read_text(encoding="utf-8") for s in casti(dil)}
    na_5min = sum(len(t.split()) for t in texty.values()) / (5 * SLOV_ZA_MINUTU)
    slova, obraty, zacatky = Counter(), Counter(), Counter()
    for text in texty.values():
        for veta in re.split(r"(?<=[.!?“])\s+", text):
            v = re.findall(r"\w+", veta.lower())
            slova.update(w for w in v if w in VATA)
            obraty.update(" ".join(v[i:i + 3]) for i in range(len(v) - 2))
            zacatky.update([" ".join(v[:2])] if len(v) > 2 else [])
    print("Vycpávková slova (nad 2 na pět minut projít):")
    for slovo, pocet in slova.most_common():
        print(f"  {slovo}: {pocet}× ({pocet / na_5min:.1f} na pět minut)")
    for cast, text in texty.items():
        if CASTKA.search(text) and not KUPNI_SILA.search(text):
            print(f"CHYBÍ KUPNÍ SÍLA: {cast} mluví o penězích a neříká, co se za ně dalo mít.")
    print("Odkazy na rok bez letopočtu a války bez jména:")
    for cast, text in texty.items():
        for veta in re.split(r"(?<=[.!?“])\s+", text):
            if ODKAZ_NA_ROK.search(veta) and not ROK.search(veta):
                print(f"  {cast}: KTERÝ ROK? {veta[:110]}")
            if BEZ_JMENA.search(veta) and not JMENO_UDALOSTI.search(veta):
                print(f"  {cast}: {veta[:110]}")
    for nadpis, citac, mez in (("Opakované obraty", obraty, 4), ("Stejné začátky vět", zacatky, 4)):
        print(f"{nadpis} (aspoň {mez}×):")
        for obrat, pocet in citac.most_common():
            if pocet >= mez:
                print(f"  {obrat}: {pocet}×")


def opakovani(dil):
    dil = dil.resolve()
    tady = f"{dil.parent.name}/{dil.name}"
    for radek in (dil.parent.parent / "REJSTRIK.md").read_text(encoding="utf-8").splitlines():
        pole = [p.strip() for p in radek.strip().strip("|").split("|")]
        if not radek.startswith("|") or len(pole) != 4 or pole[0] == "věc" or set(pole[0]) <= set("-: ") or pole[2] == tady:
            continue
        slova = [s.strip().lower() for s in pole[1].split(",") if s.strip()]
        for soubor in casti(dil):
            vety = re.split(r"(?<=[.!?])\s+", soubor.read_text(encoding="utf-8"))
            nalez = [v for v in vety if any(s in v.lower() for s in slova)]
            if nalez:
                print(f"{'PŘEČÍST' if len(nalez) > 2 else 'v pořádku?'} | {pole[0]} | {soubor.stem} | vět: {len(nalez)} "
                      f"| podrobně v {pole[2]} | {nalez[0][:90]}")


PISMENA = {"S": "svět", "C": "Čechy", "M": "místo", "Z": "život", "R": "rodina", "H": "hledání"}


def odstavce(dil):
    radky = dict(r.split(":", 1) for r in (dil / "vrstvy.txt").read_text(encoding="utf-8").splitlines() if ":" in r)
    for soubor in casti(dil):
        texty = [o for o in re.split(r"\n\s*\n", soubor.read_text(encoding="utf-8")) if o.strip()]
        znacky = radky.get(soubor.stem, "").split()
        if len(znacky) != len(texty) or set(znacky) - set(PISMENA):
            sys.exit(f"{soubor.stem}: {len(texty)} odstavců, ve vrstvy.txt {len(znacky)} značek {' '.join(PISMENA)}")
        yield soubor.stem, [(z, len(o.split())) for z, o in zip(znacky, texty)]


def pomer(dil):
    celkem = dict.fromkeys(PISMENA, 0)
    print(f"{'část':<34}" + "".join(f"{n:>9}" for n in PISMENA.values()))
    for nazev, dvojice in odstavce(dil):
        slova = dict.fromkeys(PISMENA, 0)
        for znacka, pocet in dvojice:
            slova[znacka] += pocet
        for z in PISMENA:
            celkem[z] += slova[z]
        print(f"{nazev:<34}" + "".join(f"{100 * v / sum(slova.values()):>8.0f}%" for v in slova.values()))
    print(f"{'celkem':<34}" + "".join(f"{100 * v / sum(celkem.values()):>8.0f}%" for v in celkem.values()))


def mereni(dil):
    dil = dil.resolve()
    text = "\n\n".join(s.read_text(encoding="utf-8") for s in casti(dil))
    slov = len(text.split())
    na_5min = slov / (5 * SLOV_ZA_MINUTU)
    radek = {"dil": f"{dil.parent.name}/{dil.name}", "text": hashlib.sha256(" ".join(text.split()).encode()).hexdigest()[:8],
             "datum": date.today().isoformat(), "minut": round(slov / SLOV_ZA_MINUTU),
             "roky_5min": round(len(ROK.findall(text)) / na_5min, 1), "cisla_5min": round(len(CISLO.findall(text)) / na_5min),
             "nevime_5min": round(len(NEVIME.findall(text)) / na_5min, 1)}
    if (dil / "vrstvy.txt").exists():
        slova, bez, nejdelsi = dict.fromkeys(PISMENA, 0), 0, 0
        for _, dvojice in odstavce(dil):
            for znacka, pocet in dvojice:
                slova[znacka] += pocet
                bez = 0 if znacka in "RH" else bez + pocet
                nejdelsi = max(nejdelsi, bez)
        zaklad = (sum(slova.values()) - slova["H"]) / 100
        radek |= {"rodina": round(slova["R"] / zaklad), "misto_zivot": round((slova["M"] + slova["Z"]) / zaklad),
                  "cechy": round(slova["C"] / zaklad), "svet": round(slova["S"] / zaklad),
                  "bez_rodiny_min": round(nejdelsi / SLOV_ZA_MINUTU, 1)}
    hodnoceni = dil / "hodnoceni.txt"
    if hodnoceni.exists():
        udaje = dict(r.split(":", 1) for r in hodnoceni.read_text(encoding="utf-8").splitlines() if ":" in r)
        if set(udaje) - set(HODNOCENI):
            sys.exit(f"hodnoceni.txt: neznámé klíče {sorted(set(udaje) - set(HODNOCENI))}")
        radek |= {k: v.strip() for k, v in udaje.items()}
    sloupce = ["dil", "text", "datum", "minut", "roky_5min", "cisla_5min", "nevime_5min", "rodina", "misto_zivot", "cechy", "svet",
               "bez_rodiny_min", *HODNOCENI]
    tabulka = dil.parent.parent / "MERENI.csv"
    radky = list(csv.DictReader(tabulka.open(encoding="utf-8"))) if tabulka.exists() else []
    radky = [r for r in radky if (r["dil"], r["text"]) != (radek["dil"], radek["text"])] + [radek]
    with tabulka.open("w", encoding="utf-8", newline="") as vystup:
        zapisovac = csv.DictWriter(vystup, sloupce, restval="", lineterminator="\n")
        zapisovac.writeheader()
        zapisovac.writerows(radky)
    for klic in sloupce:
        print(f"{klic}: {radek.get(klic, '–')}")


def zapis(dil):
    return dil / "zvuk" / "otisky.json"


def nacti(dil):
    return json.loads(zapis(dil).read_text(encoding="utf-8")) if zapis(dil).exists() else {}


def namluveno(dil, vybrane):
    soubory = {s.stem: s for s in casti(dil)}
    nezname = set(vybrane) - set(soubory)
    if nezname:
        sys.exit(f"Neznámé části: {', '.join(sorted(nezname))}")
    data = nacti(dil)
    for nazev in vybrane or soubory:
        if not (dil / "zvuk" / f"{nazev}.wav").exists():
            print(f"{nazev}: chybí zvuk/{nazev}.wav, nezapsáno")
            continue
        data[nazev] = otisk(soubory[nazev])
        print(f"{nazev}: zapsáno")
    zapis(dil).parent.mkdir(exist_ok=True)
    zapis(dil).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def stav(dil):
    data = nacti(dil)
    nazvy = set()
    for soubor in casti(dil):
        nazvy.add(soubor.stem)
        if not (dil / "zvuk" / f"{soubor.stem}.wav").exists():
            vysledek = "NAMLUVIT (zvuk chybí)"
        elif soubor.stem not in data:
            vysledek = "NEZNÁMÝ (spusť namluveno, pokud zvuk odpovídá textu)"
        elif data[soubor.stem] != otisk(soubor):
            vysledek = "NAMLUVIT ZNOVU (text se změnil)"
        else:
            vysledek = "v pořádku"
        print(f"{soubor.stem}: {vysledek}")
    for wav in sorted((dil / "zvuk").glob("*.wav")):
        if wav.stem not in nazvy:
            print(f"{wav.stem}: zvuk bez textu (část zrušená nebo přejmenovaná)")


def hlavicka(dil):
    cely = (dil / "sumar.md").read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---", cely, re.S)
    return dict(re.findall(r"^(\w+): *(.*)$", m[1], re.M)) if m else {}


def rodina_vyraz(dil):
    m = re.search(r"^- jména pro kontrolu: (.+)$", (dil / "sumar.md").read_text(encoding="utf-8"), re.M)
    return re.compile(m[1].strip()) if m else re.compile(r"(?!)")


def vety(text):
    return [v for v in re.split(r"(?<=[.!?“])\s+", text) if v.strip()]


def vlastni_jmena(text, rodina):
    jmena = set()
    for veta in vety(text):
        for m in re.finditer(rf"\b[{VELKE}][{MALE}]+", veta.strip(" „\"")):
            if m.start() > 0 and not rodina.search(m[0]):
                jmena.add(m[0])
    return jmena


def kmeny(text):
    return {w[:6] for w in re.findall(rf"\b[{MALE}]{{6,}}\b", text) if w[:6] not in KMENY_BEZNE}


KMENY_BEZNE = {"protož", "potom", "kteréh", "takové", "jejich", "nejspí", "všechn", "devate", "sedmná", "osmnác", "šestná",
               "patnác", "čtrnác", "dvacet", "třicet", "čtyřic", "padesá", "šedesá", "sedmde", "osmdes", "devade", "tisíce"}


def svy(dil):
    rodina, nalezy = rodina_vyraz(dil), 0
    soubory = casti(dil)
    for a, b in zip(soubory, soubory[1:]):
        konec = [o for o in re.split(r"\n\s*\n", a.read_text(encoding="utf-8")) if o.strip()][-1]
        zacatek = " ".join([o for o in re.split(r"\n\s*\n", b.read_text(encoding="utf-8")) if o.strip()][:2])
        jmena = vlastni_jmena(konec, rodina) & vlastni_jmena(zacatek, rodina)
        cisla = {c.lower() for c in CISLO.findall(konec)} & {c.lower() for c in CISLO.findall(zacatek)}
        slova = kmeny(konec) & kmeny(zacatek)
        if jmena or len(cisla) > 1 or len(slova) >= 4:
            nalezy += 1
            print(f"ŠEV {a.stem} → {b.stem}: jména {sorted(jmena) or '–'}, čísla {sorted(cisla) or '–'}, slova {sorted(slova) or '–'}")
            print(f"   konec:   …{konec.strip()[-160:]}")
            print(f"   začátek: {zacatek.strip()[:160]}…")
    print(f"{nalezy} švů k přečtení." if nalezy else "Žádný šev neopakuje konec předchozí části.")


VEK = re.compile(r"\b(?:mu|jí|jim) +(?:je|bylo|bude|byl[oa]?)\b|\b(?:je|bylo|bude) +(?:mu|jí|jim)\b|\bv +\w+i +letech\b"
                 r"|\b(?!(?:třiceti|sedmi|sto|pěti|deseti)let)\w+let(?:ý|á|é|ého|ém|ou|ému)\b|\bje +\w+(?:cet|náct|desát)\w*\b", re.I)
DOMA = re.compile(r"\b(?:doma|v chalupě|na chalupě|v domě)\b[^.]{0,60}\b(?:jsou|byl[aiy]?|žil[aiy]?|zůstal[aiy]?|zapsal)\b"
                  r"|\bzůstal[aiy]? +(?:doma|sama?|sám)\b", re.I)
NEZNAME = re.compile(r"\bnevíme\b|\bneznáme\b|\bneví se\b|\bnení (?:to )?jist\w*|\bnedochoval\w*|\bnikdo nezapsal|\bnikdy ne(?:řekl|vyprávěl|mluvil|přiznal)\w*"
                     r"|\bne(?:řekl|vyprávěl)\w* +(?:svým +)?dět", re.I)
UVOZENI = re.compile(r"\b(?:jednou|jedinou|jedné) +vět\w*|\bpár +slov\w*|\b(?:jedno|dvě|tři|čtyři|pět) +(?:slov[oa]?|vět[ay]?)\b"
                     r"|\b(?:jedním|dvěma|třemi|čtyřmi|několika) +(?:slov|vět)\w*|\bslov[oa]? +navíc\b|\bshrnul\w*|\bsuše\b"
                     r"|\bpo svém\b|\bs uznáním\b|\bslovy doby\b|\bvěcně *:", re.I)
PREDBIHANI = re.compile(r"\bjednou\b[^.]{0,40}\bbud(?:e|ou)\b|\bbud(?:e|ou)\b[^.]{0,40}\bjednou\b|\bpřijd\w*\b[^.]{0,40}\bza\b[^.]{0,30}\blet"
                        r"|\bza\b[^.]{0,30}\blet\b[^.]{0,30}\bpřijd", re.I)


def pocty(dil):
    hl, rodina = hlavicka(dil), rodina_vyraz(dil)
    texty = {s.stem: s.read_text(encoding="utf-8") for s in casti(dil)}
    tempo, druh = hl.get("tempo", "?").strip(), hl.get("druh", "?").strip()
    meze = {"věk": 3 if tempo.startswith("měsíc") else None, "kdo je doma": 3, "nevíme": 3,
            "předbíhání": 0 if druh == "o místě" else None, "hodnotící uvození citátu": 0}
    print(f"druh: {druh}, tempo: {tempo}")
    for nazev, vyraz in (("věk", VEK), ("kdo je doma", DOMA), ("nevíme", NEZNAME), ("předbíhání", PREDBIHANI),
                         ("hodnotící uvození citátu", UVOZENI)):
        mista = [(c, v) for c, t in texty.items() for v in vety(t) if vyraz.search(v)
                 and (vyraz is not UVOZENI or re.search(r"[:„]|\b(?:na|za|po|z)?psal\b|\břekl\b", v))]
        mez = meze[nazev]
        stav = "" if mez is None else (" PŘES MEZ" if len(mista) > mez else " v mezích")
        print(f"\n{nazev}: {len(mista)}×{'' if mez is None else f' (mez {mez})'}{stav}")
        for c, v in mista:
            print(f"  {c}: {v[:120]}")
    vyskyty = {}
    for c, t in texty.items():
        for v in vety(t):
            for jmeno in vlastni_jmena(v, rodina):
                vyskyty.setdefault(jmeno, Counter())[c] += 1
    print("\nVýklad ve víc částech (jméno ve 2+ větách jedné části a znovu v jiné; přečíst, vysvětlit jednou):")
    for jmeno, castky in sorted(vyskyty.items()):
        if 2 <= len(castky) <= max(2, len(texty) // 3) and max(castky.values()) >= 2:
            print(f"  {jmeno}: " + ", ".join(f"{c} {n}×" for c, n in sorted(castky.items())))


def main():
    prikazy = {"sumar": sumar, "opakovani": opakovani, "kontrola": kontrola, "kotvy": kotvy, "zakazy": zakazy, "zlozvyky": zlozvyky,
               "pomer": pomer, "mereni": mereni, "stav": stav, "svy": svy, "pocty": pocty}
    if len(sys.argv) < 3 or sys.argv[1] not in (*prikazy, "namluveno"):
        sys.exit(__doc__)
    dil = Path(sys.argv[2])
    if sys.argv[1] == "namluveno":
        namluveno(dil, sys.argv[3:])
    else:
        prikazy[sys.argv[1]](dil)


if __name__ == "__main__":
    main()
