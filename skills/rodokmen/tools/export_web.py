#!/usr/bin/env python3
"""Export dat rodokmenu (data/*) do webu ve složce web/.

Čte data/osoby.py, data/zaznamy.json, data/svazky.json, data/prepisy.json, data/zvyrazneni.json,
data/mista.json, data/web.json, data/dokumenty.json a markdownové poznámky. Zapisuje
web/src/data/site.json, web/src/generated/*, web/public/{img,zdroje}, web/public/prihlaseni.html,
web/nginx.conf, web/apache.htaccess a web/netlify/edge-functions/brana.js.

Spouští se z web/ příkazem `npm run data` (nebo přímo `python3 -I tools/export_web.py`, na Windows `python -I -X utf8 …`).
"""
import datetime, hashlib, html, json, os, re, shutil, subprocess, sys, unicodedata
if sys.argv[1:2] in (["-h"], ["--help"]):   # nápověda místo pádu
    sys.exit(__doc__.strip())
for _s in (sys.stdout, sys.stderr):   # UTF-8 výstup i na Windows bez -X utf8 (cp1250 neumí třeba „→“)
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("RODOKMEN_PROJEKT") or os.path.dirname(TOOLS)   # RODOKMEN_PROJEKT = složka projektu, když nástroje leží jinde
DATA = os.path.join(ROOT, "data")
WEB = os.environ.get("RODOKMEN_WEB") or os.path.join(ROOT, "web")   # RODOKMEN_WEB = složka webu mimo projekt
VYREZY = os.path.join(ROOT, "vyrezy")      # výřezy zápisů a dokumentů (asi 1800 px) – zobrazují se na webu
ZDROJE = os.path.join(ROOT, "zdroje")      # tytéž výřezy v plném rozlišení (proklik)

LINE_COLORS = {8: "#EFB45F", 9: "#F09A78", 10: "#E58AA6", 11: "#B99AE0",
               12: "#86B8E8", 13: "#6FCBB9", 14: "#9CD17A", 15: "#D3D46A"}
SUB_COLORS = ["#5B8DB8", "#C0784A", "#6A9F58", "#A45C8F", "#B8A040", "#4E9C9C", "#8C6D52", "#7B7FC4",
              "#C46A6A", "#5F9E7F", "#9C7B3C", "#6C88A8"]   # rody ve větvích (LINES s číslem > 15)
STATUS = {"doc": "doloženo matrikou", "prob": "pravděpodobné", "fam": "údaj od rodiny",
          "mh": "jen z cizího rodokmenu", "unk": "neznámé"}
KINDS = {"N": "křest / narození", "O": "sňatek", "Z": "úmrtí", "I": "rejstřík", "S": "sčítání lidu",
         "G": "pozemková kniha", "K": "kniha nebo noviny", "J": "jiný pramen"}


def jload(name, default):
    path = os.path.join(DATA, name)
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8-sig") as f:
        return json.load(f)


def load_people():
    ns = {}
    exec(open(os.path.join(DATA, "osoby.py"), encoding="utf-8-sig").read(), ns)
    for name, default in (("P", {}), ("SIDE", []), ("LINES", {}), ("ISSUES", []), ("HYPOTEZY", []), ("SAME", {})):
        ns.setdefault(name, default)
    return ns


def record_rows():
    svazky = jload("svazky.json", {})
    rows = []
    for z in jload("zaznamy.json", []):
        sv = svazky.get(z.get("svazek", ""), {})
        key = z["klic"]
        rows.append(dict(
            key=key, kind=z.get("druh", "J"), date=z.get("datum", ""), title=z.get("nazev", key),
            summary=z.get("shrnuti", ""), scan=z.get("snimek", ""),
            archive=sv.get("archiv", ""), volume=sv.get("svazek", ""), vdesc=sv.get("popis", ""),
            portal=sv.get("portal", "archivu"), url=z.get("odkaz") or sv.get("url", ""),
            img=os.path.exists(os.path.join(VYREZY, key + ".jpg")),
            full=os.path.exists(os.path.join(ZDROJE, key + ".jpg")),
        ))
    return rows


def zapisy_odkazy(text, nazvy):
    """Řádek „Zápisy: klíč, klíč“ v textu pro web: klíče nahradí názvy zápisů s odkazem; neznámé vynechá a ohlásí."""
    def radek(m):
        odkazy = []
        for k in re.split(r"[,;\s]+", m.group(1).strip().rstrip(".")):
            if k in nazvy:
                odkazy.append("[%s](/zdroj/%s/)" % (re.sub(r"([\[\]])", r"\\\1", nazvy[k]), k))
            elif k:
                print("POZOR: zajímavosti odkazují na neznámý zápis", k)
        return "\n%s: %s" % ("Zápis" if len(odkazy) == 1 else "Zápisy", " · ".join(odkazy)) if odkazy else ""
    return re.sub(r"^Zápisy?: (.+)$", radek, text, flags=re.M)


def strip_comments(md):
    """Poznámky <!-- … --> v markdownu jsou pro Clauda, ne pro web."""
    md = re.sub(r"<!--.*?-->\n?", "", md.replace("\r\n", "\n"), flags=re.S)
    # prázdný řádek uvnitř tabulky (mezi |…| řádky) by tabulku v markdownu ukončil – zbytek by byl jeden odstavec
    return re.sub(r"(?m)^(\|.*\|)[ \t]*\n(?:[ \t]*\n)+(?=\|)", r"\1\n", md)


# „svědci: Jan z Bezna; …; Anna z Brodců“ – celý údaj je o jiných, i za středníkem; vlastní událost (×, †) v něm platí
SVEDCI = re.compile(r"^\s*(?:\d{4}:?\s+)?(?:kmot[rř]\w*|svěd(?:ek|k|c)\w*)\b(?:(?!;\s*[*×⚭†]).)*", re.I | re.S)
PRIBUZNY = re.compile(r"^\s*(?:(?:nejspíš|pravděpodobně|snad|asi|možná)\s+)?(syn|dcera|vnuk|vnučka|bratr|sestra|otec|matka|rodiče|nevlastní)\b", re.I)


JINE_MISTO = re.compile(r"\b(?:fara|farnost|farní|(?:pohřb|pochov)\w*|pohřeb|hřbitov\w*)\b.*", re.S)   # fara ani hřbitov nemusí být obec, kde se narodil nebo zemřel


def place_events(people, places, mista, zijici=False, fary=False):
    """Kdo byl kdy v které obci (stránka Místa): narození *, sňatek ×, úmrtí † a bydliště s rokem z ostatních údajů.
    Obec se hledá výrazem z mista.json mimo závorky („(fara Kdousov)“ není místo události); u *, ×, † bere první obec,
    u ostatních údajů každou obec ve větě (po středník), kde osoba sama žila (vlastni_misto), s nejbližším rokem za ní. Statistiky webu berou obce odsud. Žijící lidé se nevypisují.
    Údaje o příbuzných („syn Josefa, sedláka v Doroticích“) se přeskakují – je to místo otce, ne osoby."""
    rx = [(p["slug"], re.compile(mista[p["name"]].get("re") or re.escape(p["name"])))
          for p in places if not p.get("hypothesis") and p["name"] in mista]
    year = re.compile(r"\b(1[4-9]\d\d|20\d\d)\b")

    def mimo_zavorky(text):
        depth, out = 0, []
        for ch in text:
            depth += ch == "("
            out.append(" " if depth else ch)
            depth -= ch == ")" and depth > 0
        return "".join(out)

    def nalezy(text, plati=lambda plain, m: FARA.search(plain[:m.start()]) or not MISTO_CIZI.search(plain[:m.start()])):
        plain = mimo_zavorky(text)
        return sorted((m.start(), m.end(), slug) for slug, r in rx for m in r.finditer(plain)
                      if plati(plain, m) and not pridavne(plain, m))

    out = []
    for p in people.values():
        if not zijici and p.get("living"):
            continue
        bez_roku, sve = [], len(out)
        for f in p.get("facts", []):
            if not isinstance(f, str) or not f.strip():
                continue
            kind = {"*": "birth", "×": "marriage", "†": "death"}.get(f[0])
            if kind:
                hits, ys = [h for h in nalezy(f) if not KREST_JINDE.search(f[:h[0]])], year.findall(mimo_zavorky(f))
                if hits and ys:
                    e = dict(p=p["slug"], pl=hits[0][2], y=int(ys[0]), t=kind)
                    if kind != "marriage" and not nalezy(JINE_MISTO.sub("", f)):
                        e["okoli"] = True   # známe jen faru nebo hřbitov: na mapu stačí, do vzdáleností ve Statistikách ne
                    out.append(e)
                continue
            krest = re.match(r"\s*(?:\d[\d. ]*)?(?:(?:po)?křt[ěe]n|křest\b)", f, re.I)
            for clause in vlastni_text([f], p.get("sex") != "F").split(";"):
                if PRIBUZNY.match(clause) or HROB.search(clause):
                    continue
                if krest:   # obec dědečka: „matka Anna, dcera Jana z Lhoty“
                    clause = re.sub(r"\b(?:matk\w*\b.*?\bdcer|dcery\b|rozen[áé]\b).*", "", clause, flags=re.S)
                zapis = [m.span() for m in re.finditer(r"\((?:podle )?zápis[^)]*\)?", clause)]
                ys = [(m.start(), int(m.group(1))) for m in year.finditer(clause)]
                if not ys and clause.strip():   # rok mohl stát až u vynechané části: „kovář v Dolanech, poddaný panství Lhota (1737)“
                    cela = next((c for c in f.split(";") if c.strip().startswith(clause.strip()[:12])), "")
                    ys = [(0, int(y)) for y in year.findall(cela)[:1]]
                hits = nalezy(clause, lambda plain, m: vlastni_misto(plain, m, fary))
                if krest:   # „křtěn 1750 v Dolanech, z Lhoty“: doma je Lhota, v Dolanech je jen kostel
                    hits = [h for h in hits if re.search(r"\bze?\s+$", clause[:h[0]])] or hits
                if not ys:
                    if (not year.search(f) or f.lstrip().startswith(clause.strip()[:12])) and not BEZ_ROKU_CIZI.search(mimo_zavorky(clause)) \
                            and not (p.get("sex") == "M" and re.match(r"\s*manželka\b", clause)):
                        bez_roku += [slug for _, _, slug in hits]
                    continue
                for start, end, slug in hits:
                    za = next((x for x in ys if x[0] >= end), ys[-1])
                    pred = [x for x in ys if x[0] < start]
                    # „kolem 1800 v Dolanech (zápis 1879)“ je 1800
                    y = pred[-1][1] if pred and za[1] not in {r for _, r in pred} and any(a <= za[0] < b for a, b in zapis) else za[1]
                    out.append(dict(p=p["slug"], pl=slug, y=y, t="residence"))
        # „sedlák v Dolanech“ bez roku: rok vezmi z jiného údaje osoby (kmotr 1664, sňatek), až nakonec z narození
        udaje = [f for f in p.get("facts", []) if isinstance(f, str) and not PRIBUZNY.match(f)]
        roky = [int(y) for f in sorted(udaje, key=lambda f: f.lstrip()[:1] in "*†") for y in year.findall(f)] + [int(y) for y in year.findall(p.get("y") or "")]
        nar = next((int(r[0]) for f in udaje if re.match(r"\s*\*", f) for r in [year.findall(f)] if r), 0)
        umrti = next((max(map(int, r)) for f in udaje if re.match(r"\s*†(?!\s*po\b)", f)
                      for r in [year.findall(re.split(r"[;,(]", f.replace("(?)", ""))[0])] if r), 9999)
        roky = [y for y in roky if nar <= y <= umrti]   # „po otci † 1657“ u člověka narozeného 1682 není jeho rok
        for e in [e for e in out[sve:] if e["t"] == "residence" and not nar <= e["y"] <= umrti]:
            out.remove(e)   # „1901 uveden jako † otec, hostinský v Dolanech“: obec platí, rok je z pozdějšího zápisu
            bez_roku.append(e["pl"])
        roky = roky or [y for y in (umrti, nar) if 0 < y < 9999]
        for slug in dict.fromkeys(bez_roku) if roky else ():
            if all(e["pl"] != slug for e in out[sve:]):
                out.append(dict(p=p["slug"], pl=slug, y=roky[0], t="residence", asi=True))
    uniq = {(e["p"], e["pl"], e["y"], e["t"]): e for e in out}
    return sorted(uniq.values(), key=lambda e: (e["y"], e["p"]))


def house_data(domy, dnes, slugs, places):
    """Domy předků (data/domy.json, formát v reference/data.md) pro stránky obcí: obec → slug obce na mapě, lidé
    „k“ → slug osoby, dnešní letecký snímek z data/dnes_domy.json (tools/dnes_domy.py). Bez souboru prázdný seznam."""
    by_name = {p["name"]: p["slug"] for p in places}
    out = []
    for d in domy.get("domy", []):
        if not isinstance(d, dict) or not d.get("obec"):
            continue
        place = by_name.get(d["obec"]) or slugify(d["obec"])
        lidi = [dict(slug=slugs.get(x.get("k")), text=x.get("text", "")) for x in d.get("lidi", []) if isinstance(x, dict)]
        kontext = re.sub(r"\{(\d+)\}", lambda m: f"[[{slugs.get(int(m.group(1)), '')}]]", d.get("kontext", "") or "")
        mapa = d.get("mapa") or None
        out.append(dict(id=d.get("id") or f"{place}-{d.get('cp')}", place=place, obec=d["obec"], cp=d.get("cp"),
                        doba=d.get("doba", ""), stav=d.get("stav", ""), stav_text=d.get("stav_text", ""), lidi=lidi,
                        kontext=kontext, mapa=mapa, majitele=d.get("majitele") or None,
                        dnes=(dnes.get("domy") or {}).get(d.get("id"))))
    return dict(nadpis=domy.get("nadpis", "Domy, kde žili"), uvod=domy.get("uvod", []), jak_cist=domy.get("jak_cist", ""),
                zdroj_dnes=dnes.get("zdroj", ""), domy=out)


def drivejsi_adresy():
    """{adresa: číslo osoby} z minulého exportu; napoprvé prázdné."""
    try:
        with open(os.path.join(WEB, "src", "data", "site.json"), encoding="utf-8") as f:
            return {s: p.get("k") for s, p in json.load(f).get("people", {}).items()}
    except (OSError, ValueError, AttributeError):
        return {}


def adresy_osob(zaklady, drive):
    """{číslo: adresa}. Stejně pojmenovaní („Dorota“ bez letopočtu): adresu bez čísla si nechá, kdo ji měl, aby nová osoba nepřevzala
    odkazy starší; napoprvé ji má nejnižší číslo."""
    skupiny = {}
    for k in sorted(zaklady):
        skupiny.setdefault(zaklady[k], []).append(k)
    drzi = {s: drive[s] if drive.get(s) in ks else ks[0] for s, ks in skupiny.items() if s}
    return {k: s if drzi.get(s) == k else f"{s}-{k}" for k, s in zaklady.items()}


def slugify(text):
    text = text.replace("ß", "ss").replace("ẞ", "SS")   # Rißner → rissner (NFKD by ß zahodil)
    t = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def norm_answer(text):
    """Stejná normalizace jako v prihlaseni.html: bez diakritiky, malá písmena, jen a-z0-9."""
    t = unicodedata.normalize("NFD", text)
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]", "", t)


def years(y, zena=False):
    zil = "žila " if zena else "žil "
    ODHAD = r"^(asi|≈|~|nejspíš|snad|kolem)"   # odhad nesmí vypadat jako doložený rok
    y = (y or "").strip()
    ys = re.findall(r"\d{4}", y)
    if not ys:
        return ""
    if re.match(r"(žil|dolož|zmi|uv[aá]d)", y, re.I):   # „doložen 1724–1728“: roky, kdy žil, ne narození a úmrtí
        return zil + (ys[0] if len(ys) == 1 or ys[0] == ys[-1] else f"{ys[0]}–{ys[-1]}")
    if re.match(r"\*\s*\?", y):   # „* ? – po 1750“: rok patří úmrtí nebo životu, narození neznáme
        y = y[1:].strip()
    # „* 1754 (?), † 1835“, „* 1754 † 1835“, „* asi 1650–1655, † 1700“: úmrtí začíná křížkem, ať je před ním cokoli
    zivot = None if y.startswith("†") else re.match(r"(.*\d{4}.*?)[\s,;–-]*†(.*\d{4}.*)$", y)
    if zivot:
        y = zivot[1].lstrip("* ")
    elif y.startswith("*"):
        # „* 1826“, „* asi 1700“, „* asi 1652–1657“ (rozmezí narození) → jen narození, odhad se značkou ≈;
        # „† ?“ bez roku úmrtí taky
        body = y[1:].strip()
        return "* " + ("≈" if re.match(ODHAD, body) else "") + ys[0] + ("?" if "(?)" in body else "")
    approx = "≈" if re.match(ODHAD, y) else ("před " if re.match(r"před\b", y) else "")
    head, dash, tail = (y, "–", zivot[2]) if zivot else y.partition("–")
    # „† 1822–1825“ → „† 1822/1825“, ne jistý rok 1825
    rozmezi = re.search(r"(\d{4})\s*(?:–|-|/|nebo|až)\s*(\d{4})\D*$", y if y.startswith("†") else tail)
    umrti = "/".join(rozmezi.groups()) if rozmezi else ys[-1]
    if y.startswith(("?", "†")) or (dash and not re.search(r"\d", head)) or re.match(r"po\b", y):
        # neznámé narození: ukázat jen úmrtí („? – před 1743“ → „† před 1743“, „– po 1921“ → „žil 1921“)
        if re.search(r"\bpo\b", tail or y):
            return zil + ys[-1]
        return "† " + ("před " if "před" in y else "≈" if re.search(r"(asi|≈|~|kolem)\s*†?\s*\d{4}", y) else "") + umrti
    jiste = "?" if "(?)" in head else ""   # „1750 (?) – 1820“ → „1750?–1820“
    if len(ys) == 1:
        return approx + ys[0] + jiste
    # „1889 – před 1936“ → „1889–před 1936“ (ne „1889–?“, horní odhad úmrtí se neztratí), „1849 (?)“ → „1849?“
    second = ("před " if "před" in tail else ("po " if re.search(r"\bpo\b", tail) else "") +
              ("≈" if re.search(r"(asi|≈)", tail) else "")) + umrti + ("?" if "(?)" in tail else "")
    return f"{approx}{ys[0]}{jiste}–{second}"


# Na mapu jen obce, kde osoba sama žila. Údaje zmiňují i cizí obce: faru („fara Prčice“), okres, přívlastek
# („Chlum u Hořic“), rodnou obec matky („roz. Nováková z Bašnic“, „a Juliany z Hovězí“, „a Rosiny, dcery sedláka
# z Hovězí“) a u muže obec nevěsty („× 1758 Hořice Kateřina z Bašnic“). U ženy obec muže zůstává – po svatbě
# obvykle žila u něj. Nejisté jméno „(?)“ vzor nepřeruší („a Marie Josífkové (?) z Humpolce“).
MISTO_CIZI = re.compile(r"(?:\bu(?:\s+[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ]\w*(?:ého|é|ých|ích))?|\bfara|\bokres\w*|\bkraj\w*|\bpanství\w*|\boddíl|\bsňatků|\brodu z"
                        r"|\b(?:kaplan|farář|děkan)\w*(?:\s+[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ][\w.]*){0,3}\s+ze?)\s+$")
# v údaji bez roku: obec kostela, zápisu nebo rodiny manželky, ne bydliště osoby
HROB = re.compile(r"\bzpopeln|\burn[auy]\b|\bhrob(?:u|ě|ce|ka|em)?\b", re.I)   # obec hrobu není bydliště
BEZ_ROKU_CIZI = re.compile(r"křest|křt|pohřb|pohřeb\b|rodič|\brozen|psán|uveden|v rejstř|provd", re.I)
FARA = re.compile(r"\b(?:fara|farnost[ií]?)\s+$")
# „mimo X“, „pánů z X“, „domovská příslušnost do X“ – osoba tam nežila; „poddaný …“ vynechává KOLEM_ZAPISU
VRCHNOST = re.compile(r"\b(?:mimo|vrchnost\w*|(?:pán[ůa]|hraběte|hrabat|knížete|knížat)\s+ze?"
                      r"|(?:domovsk\w+\s+(?:obec|obce|obci|list\w*|práv\w*|přísluš\w*)|příslušn\w+)(?:\s+(?:do|k|v|ve|z|ze))?)[\s:]+$", re.I)
# Název knihy, ze které údaj je: „(Hořice 12 sn. 34)“, „zapsáno v matrice Hořic“, „podle rejstříku Hořice 7“
CITACE = re.compile(r"\w*\s+(?:sign\.|(?:[A-Z]{1,3}\s?)?\d[\d/]*(?:\s+[NOZ]\b|(?:\s+[NOZ])?,?\s+(?:sn|pag|fol|str)\.))")
CITACE_PRED = re.compile(r"\b(?:matri(?:k|c)(?!ář)\w*|rejstřík\w*|knih\w*\s+(?:narozen|křt|pokřt|oddan|sňat|zemřel|úmrt)\w*)\s+$", re.I)
# „* 3. 2. 1775 Bašnice, pokřtěn v Hořicích“ – obec narození známe, za „pokřtěn“ je jen fara (s mapa_fary se počítá)
KREST_JINDE = re.compile(r"^\s*\*.*?\d{4}\s+(?:ve?\s+|na\s+\w+\s+)?[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ].*\b(?:pokřtěna?|křtěna?|křest)\b[^,;)]*$")
_Q = r"(?:\s*\(\?\))?"
_JMENO = r"[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ]\w+"
# Rodná obec matky jen ve větě o rodičích („syn Jana a Marie roz. Nováková z Bašnic“, „matka Marie z Bašnic“); vlastní
# původ osoby („roz. Nováková z Bašnic“ u ženy, „rodem z Hořic“, „rozený v Hořicích“) na mapě zůstává.
RODINA = re.compile(rf"\b(?:a|matka)\s+{_JMENO}(?:\s+{_JMENO}){{0,3}}{_Q}(?:\s+roz\.\s+\w+{_Q})?\s+ze?\s+[^,;()]+"
                    rf"|\ba\s+{_JMENO}{_Q},\s+dcery\b[^;]*?\bze?\s+[^,;()]+")


NEVESTA = re.compile(rf"(^×[^,;()]*\(ze?\s+[^()]+\)(?=\s+{_JMENO}))|(?<!ženich )\bze?\s+[^,;()]+")


# Kde se událost stala osobě, poví začátek věty; co následuje o lidech kolem zápisu (kmotři, svědci, oddávající, vrchnost,
# u muže nevěsta), jsou cizí obce: „kmotr Jan Kolář z Lhoty“, „svědci … z Dolan“, „poddaní lhotského panství“.
# „poddaný v Hořicích“ je bydliště; „poddaného v …“ bývá otec, „poddaní v …“ rodiče.
OKOLNOSTI = re.compile(r"^\s*(?:\w+\s+)?okolnosti zápisu\s*:")
KOLEM_ZAPISU = (r"\b(?:kmot[rř]|svěd[ek]|svědc|družb|družič|řečník|factor|oddáv|oddal|křtil|pokřtil|zaopat[rř]|porodní b|bába|souhlas|svolil|"
                r"přítomn|poddan(?!(?:ý|á)\s+ve?\s+[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ])|ohlášk|na rukou ho držel{})[^;]*")
KOLEM_MUZ, KOLEM_ZENA = re.compile(KOLEM_ZAPISU.format("|nevěst")), re.compile(KOLEM_ZAPISU.format(""))


def vlastni_text(fakty, muz):
    """Údaje osoby bez rodných obcí matky (a u muže bez obce nevěsty ve sňatku) – z toho se hledají obce na mapu."""
    out = []
    for f in fakty:
        if OKOLNOSTI.match(f):
            continue
        f = RODINA.sub("", SVEDCI.sub("", f))
        if not f.lstrip().startswith("×"):   # sňatek řeší NEVESTA níž
            f = (KOLEM_MUZ if muz else KOLEM_ZENA).sub("", f)
        if muz:   # jen sňatek až do středníku; „ženich ze …“ je muž sám
            # a „× 1653 Rakovník (ze Šanova) Justýna“ – závorka před jménem nevěsty – je také původ ženicha
            f = re.sub(r"×[^;]*", lambda m: NEVESTA.sub(lambda n: n.group(1) or "", m.group()), f)
        out.append(f)
    return "\n".join(out)   # údaj na řádek: konec jednoho nesmí ovlivnit obec na začátku dalšího


def jen_nazev(text, m):
    """Shoda `m` je přídavné jméno v názvu knihy nebo území („v Bílé knize“, „Červené panství“), ne obec.
    S číslem nebo jménem za ní („* 1790 Bílá kniha 5“, „v Bílé kraj Hořice“) jde o obec."""
    slovo = re.compile(r"\w*").match(text, m.end())
    return bool(re.search(r"(?:^|\s)[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ]\w*(?:[ýáé]|ou|ém|ého|ým)$", text[m.start():slovo.end()])
                and re.compile(rf"\s+(?:kni[hz]|matri[kc]|panstv|kraj)\w*(?!\w|\s+(?:\d|{_JMENO}))").match(text, slovo.end()))


def vlastni_misto(udaj, m, fary=False):
    """Shoda `m` v údaji je jinde než za „fara“, „okres“, „u“ (Chlum u Hořic)…, za „pánů z“ nebo v názvu knihy.
    S `fary` (web.json: mapa_fary) se počítá i obec za „fara“ – místo křtu nebo sňatku."""
    pred = udaj[:m.start()]
    if jen_nazev(udaj, m) or VRCHNOST.search(pred) or CITACE.match(udaj, m.end()) or CITACE_PRED.search(pred):
        return False
    if FARA.search(pred) or KREST_JINDE.search(pred):
        return fary
    return not MISTO_CIZI.search(pred)


def pridavne(text, m):
    """Shoda `m` je jen začátek přídavného jména: „Bolevecká 12“ je ulice, ne Bolevec."""
    return text[m.end():m.end() + 1].isalpha() and bool(PRIDAVNE.match(text, max(m.start(), m.end() - 2)))


def zil_v(text, rx, fary=False):
    """Obec `rx` je ve vlastním textu osoby (vlastni_text) aspoň jednou jako místo, kde žila."""
    return any(vlastni_misto(udaj, m, fary) for udaj in text.split("\n") for m in rx.finditer(udaj))


# Mapka na stránce osoby. Bydliště jen z vět o osobě samé: kde je řeč o příbuzném, kmotrovi, svědkovi nebo cizí události,
# místo se vynechá (radši méně míst než cizí).
ZNACKA = re.compile(r"^\s*(?:\d\.?\s*|(?:velmi|nejspíš|pravděpodobně|snad|asi|podruhé|potřetí)\s+)*([*×⚭†])", re.I)
SLOVY = re.compile(r"^(\s*)(?:(narozena?)|zemřela?)(?=\s+(?:\d|asi\b|před\b|po\b|kolem\b|ve?\b))", re.I)   # „narozen v X“, „zemřela 1850 v X“
UDALOST_JINEHO = re.compile(r"^\s*(?:křest|narození|sňatek|svatba|úmrtí|pohřeb)\s+(?:syn|dcer|vnu|bratr|sest|otc|matk|manžel|dít|dět)", re.I)
PRIDAVNE = re.compile(r"\w*[scčš]k(?:ý|á|é|ého|ému|ém|ou|ých|ým|ými)\b")   # „u Jana Chlumského“ není obec Chlum
POHREB = re.compile(r"\bpohř(?:ben[aoy]?|eb)\b[^,;]*|\b(?:urna )?uložen[ay]?\s+\d[^;]*", re.I)
CIZI_VETA = re.compile(
    r"\b(?:syn|dcer|dět[ie]|dítě|vnu[kč]|vnouč|rodič|ot(?:ec|ce)|matk|mat(?:eř|ce)|brat[rř]|sest[rř]|sourozen|manžel|muž\b|muže|žen[aouy]\b|vdov[aouě]?\s+po|"
    r"nevlastní|tchán|tchyn|zeť|zet[ěi]|švagr|strý|tet[ay]|neteř|synov|bratran|děd|bab|nevěst|ženich|sňat|svatb|oddá|oddac|ohlášk|"
    r"provd|vdala|vdáv|oženil|kmot|svěd|křest|křt|pokřt|naroz|zemřel|úmrt|pohř|zaopat|mimo|původ|domovsk|příslušn|panstv|poddan|farnost|když|brala?\b|"
    r"psán|zapsán|rejstřík|jmenov|zmín|nenalezen|není|nejsou|nebyd|vylouč|nepotvrz|hypot|domněn|možná|může|jeho\b|její\b)", re.I)


def mapka_osoby(fakty, muz, geo):
    """Místa života osoby: [{t: birth|marriage|home|death|grave, name, slug, lat, lon, text}]; geo = [(obec z places, výraz)].
    Prázdné, když by na mapce bylo jen jedno místo."""
    def obce(text):
        zavorky = re.sub(r"\([^()]*\)?", lambda m: " " * len(m.group()), text)
        out, konec = [], -1
        for a, _, b, m, pl in sorted(((m.start(), -m.end(), m.end(), m, pl) for pl, rx in geo for m in rx.finditer(zavorky)),
                                     key=lambda h: h[:3]):
            if pridavne(text, m):
                continue
            if a >= konec and not MISTO_CIZI.search(text[:a]) and not jen_nazev(text, m):   # překryv: delší název vyhrává
                out.append((a, pl))
                konec = b
        return out

    body = {}
    def pridej(t, pl, udaj):
        body.setdefault((t, pl["slug"]), dict(t=t, name=pl["name"], slug=pl["slug"], lat=pl["lat"], lon=pl["lon"], text=udaj.strip()))

    casti = []
    for f in fakty:   # další sňatek uvnitř údaje („tovaryš, × 1800 Holice, Anna“) je samostatná událost; u příbuzných ne
        if UDALOST_JINEHO.match(f):
            continue
        dil = [f] if PRIBUZNY.match(f) else re.split(r"(?<=[;,])\s*(?=(?:\d\.\s*)?×\s*(?:\d|asi\b|před\b|po\b))", f)
        casti += [(SLOVY.sub(lambda m: m[1] + ("*" if m[2] else "†"), d), f) for d in dil]
    for cast, f in casti:
        zn = ZNACKA.match(cast)
        cisty = vlastni_text([cast], muz)
        hrob = POHREB.search(cisty)
        if hrob and (zn and zn.group(1) == "†" or not CIZI_VETA.search(cisty[:hrob.start()].replace("zemřel", ""))):   # jen obec ve větě o pohřbu, ne „pohřben v Dolanech, z Lhoty“
            for _, pl in obce(re.sub(r"\bze?\s+.*", "", hrob.group()))[-1:]:
                pridej("grave", pl, f)
        if zn:
            t = {"*": "birth", "†": "death"}.get(zn.group(1), "marriage")
            text = cisty[:hrob.start()] if hrob else cisty
            if t == "marriage":   # původ snoubenců („Marie Nová z Dolan“) není místo sňatku
                text = re.sub(r"\bze?\s+[^,;]*", "", text)
            if t == "marriage" and (doma := re.match(rf"\s*(?:\d\.\s*)?[×⚭]\s*{_JMENO}[^;]*?,\s*\w[^;,]*?\bve?\s+", text)):
                if not muz:   # „× Jan Nový, kovář v Holicích“ – za jménem je bydliště manžela, tedy i její; u muže služba nevěsty
                    for _, pl in [x for x in obce(text) if x[0] == doma.end()][:1]:
                        pridej("home", pl, f)
                continue
            veta = CIZI_VETA.search(text, zn.end()) if t != "birth" else re.search(r"\b(?:syn|dcera|rodiče|otec|matka)\b", text)
            for _, pl in obce(text[:veta.start()] if veta else text)[:1]:
                pridej(t, pl, f)
        elif re.match(r"(?:nejspíš |pravděpodobně )?(?:pokřtěn[ay]?|křest)\b", cast.strip(), re.I):
            veta = re.search(r"[;]|\b(?:syn|dcera|děti|dětí|rodiče|otec|matka|z|ze)\b", cisty)
            for _, pl in obce(cisty[:veta.start()] if veta else cisty)[:1]:
                pridej("birth", pl, f)
        elif not hrob:
            for veta in re.split(r"[;:]", re.sub(r"\([^()]*\)?", " ", cisty)):
                if PRIBUZNY.match(veta) or re.match(r"\s*vylouč", veta, re.I):
                    break   # další věty mluví o příbuzném nebo o zavržené možnosti
                cizi = CIZI_VETA.search(veta)
                for _, pl in obce(veta[:cizi.start()] if cizi else veta):
                    pridej("home", pl, f)
                if cizi:
                    break   # „1745 svatba …, dcera …“ – co je za středníkem, patří k téže události
    return list(body.values()) if len({(b["lat"], b["lon"]) for b in body.values()}) > 1 else []


ZIVOT_LET = 110   # bez zapsaného úmrtí může žít, kdo se narodil v posledních 110 letech
ZAKLAD = "Žijící – údaje jen základní."


def rok_narozeni(y, facts):
    krty = [f for f in facts if re.match(r"\s*(?:pokřtěn|křest|narozen)", f, re.I)]
    for t in [f for f in facts if f.lstrip().startswith("*")] + [y or ""] + krty:
        m = re.search(r"\b[12]\d{3}\b", re.sub(r"\bč(?:\.\s*p|p)?\.?\s*\d+", "", t))   # číslo domu není rok
        if m:
            return int(m[0])
    return None


BLIZKY = r"(?:otec|otc|mat[kc]|manžel|žen|syn|dce|bratr|sest|děd|bab|tchán|tchyn|švagr|teta|tety|strý|vnu[kč]|dít|dět|rodič|snach|zeť|druh|družk|kmot)"
ZEMREL = re.compile(r"\s*(?:†|(?:zemřel[aiy]?|padl|pohřbena?)\b(?!\s+(?:mu|jí)\b)"
                    r"(?!\s+(?:(?:jeho|její|první|druh[áý]|třetí|nevlastní|starší|mladší|nejstarší|nejmladší)\s+)*" + BLIZKY + "))", re.I)   # „zemřela první manželka 1950“ je o někom jiném


def ma_umrti(y):
    """Roky života obsahují úmrtí. „* 1950–1955“ (rozmezí do 15 let za hvězdičkou) je nejistý rok narození, ne úmrtí."""
    m = re.search(r"\*\D*(\d{4})\s*[–-]\s*(\d{4})", y)
    return "†" in y or bool(re.search(r"\d{4}\s*-\s*\d{4}|–\D*\d{4}", y)) and not (m and int(m[2]) - int(m[1]) <= 15)


def muze_zit(p, letos):
    """Úmrtí neznáme a narození je mladší než 110 let (u rodičů a prarodičů i neznámé)."""
    y = p["y"] or ""
    if ma_umrti(y) or any(ZEMREL.match(f) for f in p["facts"]):
        return False
    rok = rok_narozeni(y, p["facts"])
    return letos - rok < ZIVOT_LET if rok else p["gen"] <= 2


def oznacen_zijici(p, letos):
    """Poznámka „Žijící…“. Slovo „žijící“ dál v textu může být o někom jiném, neplatí u toho, kdo podle dat určitě nežije."""
    pozn = (p.get("note") or "").strip().lower()
    if p.get("living") or pozn.startswith("žijící"):
        return True
    rok = rok_narozeni(p["y"], p["facts"])
    mrtvy = ma_umrti(p["y"] or "") or any(ZEMREL.match(f) for f in p["facts"]) or rok and letos - rok >= ZIVOT_LET
    return "žijící" in pozn and not mrtvy


def zije(p, k, letos):
    """Žije osoba k z data/osoby.py, nebo by mohla žít? Jediné rozhodnutí: web ho čte jako `living`, co_najit.py odsud."""
    o = dict(p, y=p.get("y"), facts=p.get("f", []), gen=gen(k))
    return bool(oznacen_zijici(o, letos) or muze_zit(o, letos))


def zije_pribuzny(s, letos):
    """Příbuzný ze SIDE: „Jan (* 1975)“ a text o něm."""
    if ma_umrti(s.get("n") or "") and not re.search(r"(?:^|[.;]\s*)Žijící", s.get("t") or ""):
        return False   # „žijící“ v textu je o někom jiném
    text = f"{s.get('n', '')} {s.get('t', '')}"
    if "žijící" in text.lower():
        return True
    if re.search(r"zemřel|padl|pohřben", text) or ma_umrti(text):
        return False
    m = re.search(r"\*[^\d]*(?:\d{1,2}\.\s*\d{1,2}\.\s*)?([12]\d{3})", text)
    return bool(m) and letos - int(m[1]) < ZIVOT_LET


def jen_zaklad(p):
    """Žijící bez povolení na webu: zůstane jméno, rok narození a místo ve stromu (reference/soukromi.md)."""
    rok = rok_narozeni(p["y"], p["facts"])
    y = f"* {rok}" if rok else ""
    p.update(y=y, years=years(y), facts=[y] if y else [], life={}, story="", note=ZAKLAD, records=[], docs=[], portrait=None, pins=[])


def pribuzny_na_web(s, recs, chranit, letos):
    if chranit and zije_pribuzny(s, letos):
        m = re.search(r"\*[^)]*?([12]\d{3})", s["n"])
        jmeno = re.sub(r"\s*\([^)]*\)|\s*\*.*$", "", s["n"]).strip()
        return dict(name=jmeno + (f" (* {m[1]})" if m else ""), text=ZAKLAD, records=[])
    return dict(name=s["n"], text=s.get("t", ""), records=[r for r in s.get("r", []) if r in recs])


def skryte_klice(P, SIDE, same, zije, recs, docs, letos):
    """Zápisy a dokumenty, které patří jen žijícím, a zápisy o narození žijících (jsou i u rodičů). Na web nejdou."""
    komu = {}   # klíč zápisu → [týká se žijícího?, …]
    for k, p in P.items():
        for r in p.get("r", []):
            komu.setdefault(r, []).append(same.get(k, k) in zije)
    for s in SIDE:
        for r in s.get("r", []):
            komu.setdefault(r, []).append(zije_pribuzny(s, letos))
    def rok(r):
        return max((int(x) for x in re.findall(r"\b[12]\d{3}\b", str(recs[r]["date"]))), default=0)
    zapisy = {r for r, kdo in komu.items() if r in recs and (all(kdo) or any(kdo) and recs[r]["kind"] == "N" and letos - rok(r) < ZIVOT_LET)}
    dokumenty = {d["img"] for d in docs if d.get("osoby") and all(same.get(k, k) in zije for k in d["osoby"])}
    return zapisy, dokumenty


def gen(k):
    return k.bit_length() - 1


def relation(k):
    g, male = gen(k), (k % 2 == 0)
    if g == 0:
        return "výchozí osoba rodokmenu"
    if g == 1:
        return "otec" if male else "matka"
    base = "dědeček" if male else "babička"
    if g <= 5:
        return "pra" * (g - 2) + base
    return f"{'předek' if male else 'předkyně'} v {g}. generaci ({'pra' * (g - 2)}{base})"


def placeholder(p):
    return p["n"].startswith(("otec neuveden", "matka neuvedena")) or p["n"] in ("", "?")


def magick_bin():   # ImageMagick 7 (magick), jinak 6 (convert) – ten ale ne na Windows, tam je convert.exe jiný program
    return shutil.which("magick") or (os.name != "nt" and shutil.which("convert")) or None


def size(path):
    w, h = subprocess.run([magick_bin(), path + "[0]", "-format", "%w %h", "info:"],
                          capture_output=True, text=True, check=True).stdout.split()
    return int(w), int(h)


def draw_boxes(src, dst, boxes, small):
    """Kopie výřezu v plném rozlišení s nakreslenými rámečky (pokud má stejný poměr stran jako webový výřez,
    na kterém se rámečky měřily). Vrací False, pak se kopíruje bez rámečků."""
    if not os.path.exists(small) or not magick_bin():
        return False
    (W, H), (w, h) = size(src), size(small)
    if abs(W / H - w / h) > 0.015 * (w / h):
        return False
    sw = max(4, round(W / 450))
    cmd = [magick_bin(), src, "-fill", "none", "-stroke", "#d7302a", "-strokewidth", str(sw)]
    for x0, y0, x1, y1 in boxes:
        cmd += ["-draw", f"rectangle {x0 * W:.0f},{y0 * H:.0f},{x1 * W:.0f},{y1 * H:.0f}"]
    subprocess.run(cmd + ["-quality", "90", dst], check=True)
    return True


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def login_files(cfg):
    """Přihlašovací brána: otázka na webu, na serveru (nginx i Netlify) jen otisk odpovědi (SHA-256).
    Stejný otisk spočítá přihlašovací stránka a uloží ho do cookie – samotná odpověď se nikam neukládá."""
    login = cfg.get("prihlaseni") or {}
    answer = norm_answer(str(login.get("odpoved", "")))   # i číslo („1923“ bez uvozovek)
    tpl = open(os.path.join(WEB, "prihlaseni.sablona.html"), encoding="utf-8").read()
    if "rodokmen:" not in tpl:   # stará šablona (do 0.4.0) ukládá do cookie odpověď – s novou bránou by se nikdo nepřihlásil
        sys.exit("CHYBA: web/ má starou šablonu přihlášení. Aktualizujte projekt: python3 -I <skill>/tools/novy_projekt.py <složka projektu>")
    contact = cfg.get("kontakt") or {}
    hint = ""
    if contact.get("email"):
        hint = (f'Neznáte odpověď? Napište {html.escape(contact.get("jmeno", ""))} na '
                f'<a href="mailto:{html.escape(contact["email"])}">{html.escape(contact["email"])}</a>.')
    page = (tpl.replace("{{NAZEV}}", html.escape(cfg.get("nazev", "Rodokmen")))
               .replace("{{UVOD}}", html.escape(login.get("uvod", "Tenhle web je jen pro rodinu a příbuzné.")))
               .replace("{{OTAZKA}}", html.escape(login.get("otazka", "Odpověď na rodinnou otázku")))
               .replace("{{NAPOVEDA}}", hint))
    write(os.path.join(WEB, "public", "prihlaseni.html"), page)

    edge = os.path.join(WEB, "netlify", "edge-functions", "brana.js")
    if answer:
        digest = hashlib.sha256(("rodokmen:" + answer).encode()).hexdigest()
        nginx_map = f'  "{digest}" 1;'
        write(edge, open(os.path.join(WEB, "netlify", "brana.sablona.js"), encoding="utf-8").read().replace("{{HASH}}", digest))
    else:   # bez přihlášení – web je otevřený
        nginx_map = "  default 1;"
        if os.path.exists(edge):
            os.remove(edge)
    nginx = open(os.path.join(WEB, "nginx.sablona.conf"), encoding="utf-8").read()
    if not answer:   # otevřený web: default 0 v mapě přihlášení nahradí default 1 (dva default nginx odmítne)
        nginx = re.sub(r"(map \$cookie_rodokmen \$rodokmen_ok \{.*?)\n *default 0;", r"\1", nginx, count=1, flags=re.S)
    nginx = nginx.replace("{{ODPOVED}}", nginx_map)
    write(os.path.join(WEB, "nginx.conf"), nginx)
    apache_tpl = os.path.join(WEB, "apache.sablona.htaccess")
    if os.path.exists(apache_tpl):   # projekt ze starší šablony ho nemá – vznikne po aktualizaci projektu
        brana = ("# bez cookie s otiskem odpovědi → 401 a přihlašovací stránka\n"
                 f"RewriteCond %{{HTTP_COOKIE}} !(?:^|;\\s*)rodokmen={digest}(?:;|$)\n"
                 "RewriteRule ^ - [R=401,L]") if answer else "# otevřený web (prihlaseni.otevreny) – bez brány"
        write(os.path.join(WEB, "apache.htaccess"),
              open(apache_tpl, encoding="utf-8").read().replace("{{BRANA}}", brana))
    cloudflare_files(cfg, digest if answer else "")
    return bool(answer)


def cloudflare_files(cfg, digest):
    """Brána pro Cloudflare (web/cloudflare/worker.js) a web/wrangler.jsonc pro `npm run nasadit-cloudflare`."""
    tpl = os.path.join(WEB, "cloudflare", "worker.sablona.js")
    if not os.path.exists(tpl):
        return
    # Adresa https://<web>.<nazev>.workers.dev: cloudflare.nazev = subdoména účtu (jedna na účet, zakládá ji
    # nasadit_cloudflare.mjs), cloudflare.web = název webu na účtu (výchozí „rodokmen“; druhý projekt na stejném
    # účtu musí mít jiný, jinak by první web přepsal).
    cf = cfg.get("cloudflare") or {}
    for pole, priklad in (("nazev", "novakovi"), ("web", "rodokmen-dvorakovi")):
        hodnota = (cf.get(pole) or "").strip()
        if hodnota and not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,48}[a-z0-9])?", hodnota):
            sys.exit(f"CHYBA: cloudflare.{pole} v data/web.json „{hodnota}“ nejde použít – jen malá písmena bez diakritiky, "
                     f"číslice a pomlčky (nejvýš 50 znaků), např. „{priklad}“.")
    web_nazev = (cf.get("web") or "").strip() or "rodokmen"
    domena = (cf.get("domena") or "").strip().lower()   # vlastní adresa místo workers.dev; doména musí být na témž účtu
    if domena and not re.fullmatch(r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,}", domena):
        sys.exit(f"CHYBA: cloudflare.domena v data/web.json „{domena}“ nejde použít – jen adresa bez https:// a lomítek, "
                 "např. „rodokmen.novakovi.cz“.")
    worker = (open(tpl, encoding="utf-8").read().replace("{{HASH}}", digest)
              .replace("{{OTEVRENY}}", "false" if digest else "true"))
    write(os.path.join(WEB, "cloudflare", "worker.js"), worker)
    wrangler = {
        "name": web_nazev,
        "main": "cloudflare/worker.js",
        "compatibility_date": "2026-12-01",
        "workers_dev": not domena,   # adresa https://<web>.<subdoména>.workers.dev
        "preview_urls": False,    # bez zvláštních adres pro jednotlivé verze
        "assets": {"directory": "./dist", "binding": "ASSETS", "run_worker_first": True,
                   "not_found_handling": "404-page"},
    }
    if domena:
        wrangler["routes"] = [{"pattern": domena, "custom_domain": True}]
    write(os.path.join(WEB, "wrangler.jsonc"),
          "// Vyrábí tools/export_web.py – ručně neupravovat. Nasazení: npm run nasadit-cloudflare.\n"
          + json.dumps(wrangler, ensure_ascii=False, indent=2) + "\n")


def obrazek_avatar(hodnota):
    """Obrázek v kolečku u názvu webu: jméno souboru ve vyrezy/ bez .jpg. Prázdné = žádný."""
    klic = str(hodnota or "").strip().removesuffix(".jpg")
    if klic and not (re.fullmatch(r"[\w-]+", klic) and os.path.exists(os.path.join(VYREZY, klic + ".jpg"))):
        print(f"POZOR: avatar „{klic}“ v data/web.json: obrázek vyrezy/{klic}.jpg není, na webu zůstane vějíř.")
        return ""
    return klic


def rodokmeny_pro_web(cfg):
    """Přepínač v názvu webu (web.json → rodokmeny). Seznam smí být ve všech projektech stejný: vlastní web se pozná
    podle cloudflare.domena nebo názvu. Rodokmen bez adresy se zatím neukáže; kde by zbyl jen jeden, přepínač není."""
    domena = ((cfg.get("cloudflare") or {}).get("domena") or "").strip().lower()
    out = []
    for r in cfg.get("rodokmeny") or []:
        nazev, adresa = (r.get("nazev") or "").strip(), (r.get("adresa") or "").strip()
        m = re.fullmatch(r"https?://([^/\s\"'<>?#@]+)(/[^\s\"'<>]*)?", adresa, re.I)
        tady = nazev == (cfg.get("nazev") or "").strip() or bool(m and domena and m.group(1).lower() == domena)
        if adresa and not m:
            sys.exit(f"CHYBA: rodokmeny v data/web.json: adresa „{adresa}“ nejde použít – celá adresa webu, např. „https://dvorakovi.example.cz“.")
        if not nazev:
            sys.exit("CHYBA: rodokmeny v data/web.json: každý rodokmen potřebuje nazev.")
        if not adresa and not tady:
            print(f"Přepínač rodokmenů: „{nazev}“ zatím nemá adresu, na webu není.")
            continue
        out.append({"nazev": nazev, "popis": (r.get("popis") or "").strip(), "adresa": "/" if tady else adresa, "tady": tady,
                    "avatar": obrazek_avatar(r.get("avatar"))})
    return out if any(not r["tady"] for r in out) else []


def main():
    ns = load_people()
    P, LINES, SIDE, ISSUES = ns["P"], ns["LINES"], ns["SIDE"], ns["ISSUES"]
    if 1 not in P:
        sys.exit("V data/osoby.py chybí výchozí osoba (číslo 1).")
    SAME = ns["SAME"]                       # alias Kekulé → kanonické Kekulé (předek v rodokmenu vícekrát)
    cfg = jload("web.json", {})
    login = cfg.get("prihlaseni") or {}
    if "--nasazeni" in sys.argv and not norm_answer(str(login.get("odpoved", ""))) and not login.get("otevreny"):
        if str(login.get("odpoved", "")).strip():
            sys.exit("CHYBA: odpověď na přihlašovací otázku musí obsahovat písmena nebo číslice z latinky "
                     "(azbuka a samotné symboly nejdou, diakritika nevadí). Zvolte s uživatelem jinou odpověď.")
        sys.exit("CHYBA: v data/web.json není odpověď na přihlašovací otázku – web by byl otevřený komukoli.\n"
                 "Nastavte prihlaseni.odpoved, nebo (jen když to opravdu chcete) prihlaseni.otevreny: true.")
    docs_cfg = jload("dokumenty.json", [])
    recs = {r["key"]: r for r in record_rows()}

    zaklady = {}
    for k in sorted(P):
        p = P[k]
        if placeholder(p) or k in SAME:
            continue
        yv = (p.get("y") or "").strip()
        ys = [] if yv.startswith(("?", "†")) else re.findall(r"\d{4}", yv)   # rok úmrtí do adresy nedávat
        zaklady[k] = slugify(p["n"] + (" " + ys[0] if ys else ""))
    slugs = adresy_osob(zaklady, drivejsi_adresy())
    for a, c in list(SAME.items()):
        if c not in slugs:   # hlavní osoba je zástupná (bez jména) nebo chybí – alias nemá kam ukazovat
            print(f"POZOR: SAME {a} -> {c} – osoba {c} je zástupná nebo chybí, alias vynechávám (oprav data/osoby.py)")
            del SAME[a]
            continue
        slugs[a] = slugs[c]
    aliases_of = {}
    for a, c in SAME.items():
        aliases_of.setdefault(c, []).append(a)

    def line_of(k):
        g = gen(k)
        return k >> (g - 3) if g >= 3 else None

    # Žijící na webu: "zijici_na_webu": true = i po nasazení (jen web za heslem, na výslovné přání majitele);
    # "zijici_lokalne": true = jen při sestavení u sebe, při nasazení (--nasazeni) bez nich
    na_webu = bool(cfg.get("zijici_na_webu"))
    if na_webu and not (cfg.get("prihlaseni") or {}).get("odpoved"):
        print("POZOR: zijici_na_webu platí jen pro web s přihlášením (web.json → prihlaseni) – žijící se vynechávají.")
        na_webu = False
    zijici = na_webu or (bool(cfg.get("zijici_lokalne")) and "--nasazeni" not in sys.argv)
    if cfg.get("zijici_lokalne") and not zijici:
        print("Nasazení: žijící osoby se na web nedávají (zijici_lokalne platí jen pro web u vás v počítači).")
    letos, skryte_dok, skryte_zap = datetime.date.today().year, set(), set()
    zivi = {k for k in slugs if k not in SAME and zije(P[k], k, letos)}
    skryti = set() if zijici else zivi
    if not zijici:
        for k in sorted(zivi):
            if "žijící" not in (P[k].get("note") or "").lower() and not P[k].get("living"):
                print(f"Osoba {k} ({P[k]['n']}) nemá úmrtí a mohla by žít: na webu má jen jméno a rok. "
                      "Zemřela-li, doplň „†“ (i „† datum neznámé“), jinak poznámku „Žijící“.")
        skryte_zap, skryte_dok = skryte_klice(P, SIDE, SAME, zivi, recs, docs_cfg, letos)
        recs = {r: x for r, x in recs.items() if r not in skryte_zap}
        docs_cfg = [d for d in docs_cfg if d["img"] not in skryte_dok]

    stories, vypraveni_md = {}, os.path.join(DATA, "vypraveni.md")   # čtivý text nahoře na stránce osoby (tools/vypraveni.py)
    if os.path.exists(vypraveni_md):
        if TOOLS not in sys.path:   # python -I složku nástroje sám nepřidá
            sys.path.insert(0, TOOLS)
        import vypraveni
        stories, hlasky = vypraveni.pro_web(open(vypraveni_md, encoding="utf-8-sig").read(), P, SAME, zijici)
        stories = {k: t for k, t in stories.items() if k not in skryti}
        for h in hlasky:
            print("POZOR:", h)

    people = {}
    for k, p in sorted(P.items()):
        if k not in slugs or k in SAME:
            continue
        path, c = [], k
        while c >= 1:
            path.append(slugs.get(c))
            c //= 2
        people[slugs[k]] = dict(
            k=k, slug=slugs[k], name=p["n"], y=p.get("y", ""), years=years(p.get("y"), k % 2 == 1 and (k > 1 or p.get("sex") == "F")), st=p.get("st", "unk"),
            status=STATUS.get(p.get("st"), ""), gen=gen(k), sex="M" if k == 1 and p.get("sex", "M") == "M" or k > 1 and k % 2 == 0 else "F",
            rel=relation(k), line=line_of(k), facts=p.get("f", []), life=p.get("zivot", {}), story=stories.get(k, ""), note=p.get("note", ""), records=[r for r in p.get("r", []) if r in recs],
            father=slugs.get(2 * k), mother=slugs.get(2 * k + 1),
            fatherUnknown=(2 * k in P and placeholder(P[2 * k])), motherUnknown=(2 * k + 1 in P and placeholder(P[2 * k + 1])),
            child=slugs.get(k // 2) if k > 1 else None, spouse=slugs.get(k ^ 1) if k > 1 else None,
            family=None, ownFamily=None, path=path,
            side=[pribuzny_na_web(s, recs, not zijici, letos) for s in SIDE if s["k"] == k],
            docs=[dict(img=d["img"], caption=d.get("popis", "")) for d in docs_cfg if k in d.get("osoby", [])],
            portrait=next((dict(img=d["img"], caption=d.get("popis", "")) for d in docs_cfg if k in d.get("portret", [])), None),
            children=[slugs[c] for c in [k // 2] + [a // 2 for a in aliases_of.get(k, [])] if k > 1 and c in slugs],
            also=[dict(k=a, rel=relation(a), line=line_of(a), child=slugs.get(a // 2)) for a in aliases_of.get(k, [])],
        )
        if aliases_of.get(k):
            for a in aliases_of[k]:
                people[slugs[k]]["records"] = list(dict.fromkeys(people[slugs[k]]["records"] + [r for r in P.get(a, {}).get("r", []) if r in recs]))
            people[slugs[k]]["facts"] = [f for f in people[slugs[k]]["facts"] if not f.startswith("TÁŽ OSOBA")]
        if k in zivi:
            people[slugs[k]]["living"] = True
            if not zijici:
                jen_zaklad(people[slugs[k]])

    families = {}
    for k in sorted(P):
        f, m = 2 * k, 2 * k + 1
        if k not in slugs or k in SAME or (f not in slugs and m not in slugs):
            continue
        fs, ms = slugs.get(f), slugs.get(m)
        fid = "-a-".join(x for x in (fs, ms) if x) if fs and ms else (fs or ms) + "-rodina"
        surname = ((P[m]["n"].split() or [""])[-1] if m in P else "").strip("()?")   # i zástupná matka bez jména
        mfacts = [x for x in P.get(f, {}).get("f", []) + P.get(m, {}).get("f", []) if x.startswith("×")]
        marriage = [x for x in mfacts if surname and surname[:5] in x] or mfacts
        if {f, m} & skryti:
            marriage = []
        frec = P.get(f, {}).get("r", []) + P.get(m, {}).get("r", [])
        child_rec = [r for r in P[k].get("r", []) if r in recs and recs[r]["kind"] == "N"]
        rlist = [r for r in dict.fromkeys(frec) if r in recs and recs[r]["kind"] == "O"] + child_rec
        if fid in families:   # stejný pár potkán dvakrát (předek v rodokmenu vícekrát) – jedna rodina, víc dětí
            fam = families[fid]
            fam["children"].append(slugs[k])
            fam["records"] = list(dict.fromkeys(fam["records"] + rlist))
            fam["side"] += people[slugs[k]]["side"]
        else:
            families[fid] = dict(id=fid, father=fs, mother=ms, fatherUnknown=f in P and placeholder(P[f]),
                                 child=slugs[k], children=[slugs[k]], marriage=marriage, records=rlist,
                                 line=line_of(f) if f in P else line_of(m), gen=gen(f), side=list(people[slugs[k]]["side"]))
        people[slugs[k]]["family"] = fid
        for x in (fs, ms):
            if x:
                people[x]["ownFamily"] = fid

    refs = {}
    for s, p in people.items():
        for r in p["records"] + [r for e in p["side"] for r in e["records"]]:
            refs.setdefault(r, []).append(s)
    hl = jload("zvyrazneni.json", {})
    prep = jload("prepisy.json", {})
    records = []
    for key, r in recs.items():
        r = dict(r)
        r["boxes"] = hl.get(key, {}).get("boxes", [])
        tr = prep.get(key, {})
        r["orig"], r["cs"] = tr.get("orig", ""), tr.get("cs", "")
        r["kindName"] = KINDS.get(r["kind"], r["kind"])
        r["people"] = list(dict.fromkeys(refs.get(key, [])))
        records.append(r)

    lines = {}
    sub_i = 0
    for k, (name, desc) in sorted(LINES.items()):
        sub = k not in LINE_COLORS   # rod ve větvi (k > 15): předek k a jeho otcovská linie s manželkami
        if sub:
            if k < 16:
                continue
            def po_meci(m, k=k):   # m = k·2^j (otcové) nebo k·2^j + 1 (jejich manželky)
                return any(m in (k << j, (k << j) + 1) for j in range(0, 24))
            members = [(p["k"], p) for p in people.values() if po_meci(p["k"])]
            hl_k = k
            while hl_k > 15:
                hl_k //= 2
            color = SUB_COLORS[sub_i % len(SUB_COLORS)]
            sub_i += 1
        else:
            members = [(p["k"], p) for p in people.values() if p["line"] == k]
            members += [(a["k"], p) for p in people.values() for a in p["also"] if a["line"] == k]
        members.sort(key=lambda x: x[0])
        ls = slugify(name)
        if ls in lines:   # dva rody stejného jména (např. Novákové z obou stran) – jinak by jeden tiše zmizel
            print(f"POZOR: rody {lines[ls]['k']} a {k} mají stejný název „{name}“ – rozliš je v LINES (data/osoby.py)")
            ls = f"{ls}-{k}"
        lines[ls] = dict(k=k, slug=ls, name=name, desc=desc, color=(color if sub else LINE_COLORS[k]), sub=sub,
                         main=(hl_k if sub else k),
                                    root=slugs.get(k), people=[p["slug"] for _, p in members],
                                    gens={p["slug"]: gen(kk) for kk, p in members})
    lines = {s: l for s, l in lines.items() if l["root"]}
    for p in people.values():
        p["lineSlug"] = next((l["slug"] for l in lines.values() if l["k"] == p["line"] and not l["sub"]), None)
    # „rod“ osoby pro stránky, které lidi barví a třídí podle rodu (Jména, Místa, Domy, Doby, časová osa):
    # nejužší rod ve větvi, do kterého osoba patří (po meči nebo jako manželka), jinak jeden z osmi hlavních rodů.
    sub_ks = sorted((l["k"] for l in lines.values() if l["sub"]), reverse=True)
    def rod_of(kk, main):
        return next((f for f in sub_ks if any(kk in (f << j, (f << j) + 1) for j in range(0, 24))), main)
    for p in people.values():
        p["rod"] = rod_of(p["k"], p["line"])
        for a in p["also"]:
            a["rod"] = rod_of(a["k"], a.get("line"))

    # Na mapu jen místa, kde předek žil nebo se narodil: bez míst sňatku (fakta „×“ – obec svatby,
    # původ nevěsty má nevěsta ve svých údajích) a bez míst pohřbu („pohřben v …“).
    def life_text(p):
        fs = [f for f in p["facts"] if not f.lstrip().startswith(("×", "pohřb"))]
        return re.sub(r"pohřben[ao]?[^,;\n]*", "", vlastni_text(fs, p["sex"] == "M"))
    places = []
    for name, e in jload("mista.json", {}).items():
        if "lat" not in e:
            continue
        rx = re.compile(e.get("re") or re.escape(name))
        hits = [p for p in people.values() if zil_v(life_text(p), rx, cfg.get("mapa_fary") is True)]
        byline = {}
        for p in sorted(hits, key=lambda p: p["k"]):
            byline.setdefault(p["rod"] or 0, []).append(p["slug"])
        if e.get("hypoteza"):
            byline = {e.get("rod", 0): []}
        if not byline:
            continue
        yrs = [int(y) for p in hits for y in re.findall(r"\b1[4-9]\d\d\b", p["y"] or "")]
        places.append(dict(name=name, slug=slugify(name), re=e.get("re") or re.escape(name), lat=e["lat"], lon=e["lon"],
                           lines=[dict(k=k, people=v) for k, v in sorted(byline.items())],
                           years=[min(yrs), max(yrs)] if yrs else None, hypothesis=bool(e.get("hypoteza"))))
    events = place_events(people, places, jload("mista.json", {}), zijici, cfg.get("mapa_fary") is True)
    geo = [(m, re.compile(m["re"])) for m in places if not m["hypothesis"]]
    for p in people.values():
        p["pins"] = [] if p["k"] in skryti else mapka_osoby(p["facts"], p["sex"] == "M", geo)
    houses = house_data(jload("domy.json", {}), jload("dnes_domy.json", {}), slugs, places)

    known = [p for p in people.values() if p["k"] > 1]
    stats = dict(ancestors=len(known), documented=sum(p["st"] == "doc" for p in known), records=len(records),
                 generations=max(p["gen"] for p in people.values()) + 1)
    hypotheses = [dict(line=h.get("rod"), title=h.get("nadpis", "Hypotéza"), text=h.get("text", ""),
                       items=[dict(name=x[0], text=x[1]) for x in h.get("polozky", [])
                              if isinstance(x, (tuple, list)) and len(x) == 2],
                       records=[r for r in h.get("zaznamy", []) if r in recs])
                  for h in ns["HYPOTEZY"] if isinstance(h, dict)]   # jiný zápis hlásí kontrola.py

    has_story = os.path.exists(os.path.join(DATA, "pribeh.md"))
    public_cfg = {k: v for k, v in cfg.items() if k != "prihlaseni"}
    public_cfg["maPribeh"] = has_story
    public_cfg["rodokmeny"] = rodokmeny_pro_web(cfg)
    # avatar: vlastní obrázek z web.json → portrét výchozí osoby (dokumenty.json) → vějíř
    vlastni = next((r for r in public_cfg["rodokmeny"] if r["tady"]), {})
    public_cfg["avatar"] = (obrazek_avatar(cfg.get("avatar")) or vlastni.get("avatar")
                            or next((d["img"] for d in docs_cfg if 1 in d.get("portret", [])), ""))
    if vlastni:
        vlastni["avatar"] = vlastni["avatar"] or public_cfg["avatar"]
    avatary = sorted({a for a in [public_cfg["avatar"], *(r["avatar"] for r in public_cfg["rodokmeny"])] if a})
    # další příběhy (web.json → dalsi_pribehy: [{soubor, slug, menu, tlacitko, rod}]), soubory v data/
    public_cfg["dalsi_pribehy"] = [d for d in cfg.get("dalsi_pribehy", [])
                                   if os.path.exists(os.path.join(DATA, d["soubor"]))]
    # Projektové rozšíření: příběhy rodin z data/rodiny.md na stránkách rodů. Oddíl „## …“ patří rodům podle
    # komentáře <!-- rod: 8 --> (nebo „rod: 10, 11“) těsně před ním; první oddíl rodu = hlavní příběh, další = přiženěné rodiny.
    rod_secs = {}
    rodiny_path = os.path.join(DATA, "rodiny.md")
    if os.path.exists(rodiny_path):
        raw = open(rodiny_path, encoding="utf-8-sig").read()
        for m in re.finditer(r"<!--\s*rod:\s*([\d,\s]+?)\s*-->\s*\n(## .*?)(?=\n<!--\s*rod:|\Z)", raw, re.S):
            body = strip_comments(m.group(2)).strip() + "\n"
            for k in (int(x) for x in m.group(1).split(",") if x.strip()):
                rod_secs.setdefault(k, []).append(body)
    for l in lines.values():
        secs = rod_secs.get(l["k"], [])
        l["rodiny"] = [s.splitlines()[0][3:].strip() for s in secs[1:]]
        l["maPribeh"] = bool(secs)
    public_cfg["zijici"] = zijici
    public_cfg["zijici_na_webu"] = na_webu
    # Žádosti (data/zadosti.md, tools/zadosti.py) – stránka /zadosti/ jen při web.json "zadosti_na_webu": true.
    requests, requests_updated = [], ""
    if cfg.get("zadosti_na_webu"):
        import importlib.util
        spec = importlib.util.spec_from_file_location("zadosti", os.path.join(TOOLS, "zadosti.py"))
        zad = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(zad)
        osoby_web = {}
        for k, sl in slugs.items():
            pp = people.get(sl)
            if not pp:
                continue
            if not zijici and pp.get("living"):
                osoby_web[k] = ("", "žijící osoba")   # žijící bez jména, jako jinde na webu
            else:
                osoby_web[k] = (sl, pp["name"] + (f" ({pp['years']})" if pp.get("years") else ""))
        requests, requests_updated = zad.pro_web(os.path.join(DATA, "zadosti.md"), osoby_web)
    # Kronika (data/kronika.md) – stránka /kronika/ a položka v menu, jen když soubor má obsah.
    kronika_path = os.path.join(DATA, "kronika.md")
    kronika_text = open(kronika_path, encoding="utf-8-sig").read() if os.path.exists(kronika_path) else ""
    public_cfg["maKroniku"] = bool(re.sub(r"^# .*\n", "", strip_comments(kronika_text), count=1).strip())
    import importlib.util as _ilu
    _spec = _ilu.spec_from_file_location("kronika", os.path.join(TOOLS, "kronika.py"))
    kron = _ilu.module_from_spec(_spec)
    _spec.loader.exec_module(kron)
    public_cfg["kronikaOsa"] = kron.je_osa(kronika_text)   # nový formát: časová osa napříč rody
    if public_cfg["kronikaOsa"]:
        for lvl, z in kron.kontrola(kronika_path, {r["key"] for r in records} if records and "key" in records[0] else None):
            print(f"POZOR (kronika): {z}" if lvl == "chyba" else f"kronika – {lvl}: {z}")
            if lvl == "chyba" and "--nasazeni" in sys.argv:
                sys.exit("Kronika má chybu (viz výš), web se nenasadí. Oprav data/kronika.md.")
    # Co je nového (data/novinky.md, tools/novinky.py) – úvod a stránka /novinky/
    if TOOLS not in sys.path:
        sys.path.insert(0, TOOLS)
    import novinky
    news, news_hlasky = novinky.pro_web(os.path.join(DATA, "novinky.md"), {r["key"]: bool(r.get("img")) for r in records})
    for h in news_hlasky:
        print("POZOR:", h)
    public_cfg.pop("zijici_lokalne", None)
    import zdroje_pribehu
    pribehy_md, story_sources = {}, {}   # text příběhu pro web a jeho zdroje: "" = hlavní příběh, jinak slug
    for klic, soubor in ([("", "pribeh.md")] if has_story else []) + [(d["slug"], d["soubor"]) for d in public_cfg["dalsi_pribehy"]]:
        with open(os.path.join(DATA, soubor), encoding="utf-8-sig") as f:
            pribehy_md[klic], zdroje = zdroje_pribehu.rozeber(strip_comments(f.read()))
        for z in zdroje:
            if z.get("zapis") and z["zapis"] not in recs and z["zapis"] not in skryte_zap:
                print(f"POZOR: {soubor} uvádí neznámý zápis „{z['zapis']}“")
        story_sources[klic] = [z for z in zdroje if z.get("text") or z["zapis"] in recs]
    import co_najit   # stránka Co ještě najít: jen to, u čeho je podle čeho hledat; o ostatních jen počet
    hledat = [x for x in co_najit.seznam(P, SAME, jload("zaznamy.json", []), jload("svazky.json", {}), jload("dokumenty.json", []),
                                         obce=jload("mista.json", {}))
              if x["k"] in slugs and not {x["k"], x["partner"]} & skryti]
    to_find = dict(zbytek=sum(x["uroven"] == 3 for x in hledat), polozky=[
        dict(slug=slugs[x["k"]], partner=slugs.get(x["partner"]), druh=co_najit.DRUHY[x["druh"]][1], roky=co_najit.roky_text(x), misto=x["misto"],
             asi=x["misto_asi"], uroven=x["uroven"], urad=x["urad"], kniha=x["kniha"] and dict(nazev=x["kniha"]["nazev"], url=x["kniha"]["url"]))
        for x in hledat if x["uroven"] < 3])
    import vazby   # tamtéž: nejisté vazby, na kterých stojí nejvíc předků
    v = vazby.vazby(P, SAME)
    to_find["vazby"] = dict(celkem=v["celkem"], dolozeno=v["dolozeno"], polozky=[
        dict(slug=slugs[x["k"]], pocet=x["pocet"]) for x in v["seznam"] if x["pocet"] > 1 and x["k"] in slugs and x["k"] not in skryti])
    site = dict(config=public_cfg, places=places, root=slugs[1], aliases={a: slugs[a] for a in SAME}, people=people,
                families=families, rodiny=jload("rodiny.json", {}), records=records, lines=lines, events=events, houses=houses,
                issues=[dict(title=i, text="") if isinstance(i, str) else dict(title=i[0], text=i[1]) for i in ISSUES
                        if isinstance(i, str) or (isinstance(i, (tuple, list)) and len(i) == 2)],   # jiné hlásí kontrola.py
                stats=stats, hypotheses=hypotheses, requests=requests, requestsUpdated=requests_updated, news=news,
                storySources=story_sources, toFind=to_find,
                docs=[dict(img=d["img"], caption=d.get("popis", ""), people=[slugs[k] for k in d.get("osoby", []) if k in slugs])
                      for d in docs_cfg if os.path.exists(os.path.join(VYREZY, d["img"] + ".jpg"))])

    write(os.path.join(WEB, "src", "data", "site.json"), json.dumps(site, ensure_ascii=False, indent=1))
    gen_dir = os.path.join(WEB, "src", "generated")
    for src, dst in (("archivni_dotazy.md", "dotazy.md"), ("research_log.md", "denik.md"), ("zajimavosti.md", "zajimavosti.md"), ("kronika.md", "kronika.md"),
                     ("dalsi_pribuzni.md", "dalsi_pribuzni.md")):   # bez souboru prázdný obsah
        path = os.path.join(DATA, src)
        text = open(path, encoding="utf-8-sig").read() if os.path.exists(path) else ""
        text = strip_comments(re.sub(r"^# .*\n", "", text, count=1))
        if src == "zajimavosti.md":   # „Zápisy: klic1, klic2“ → čitelné názvy s odkazem na zápis
            text = zapisy_odkazy(text, {r["key"]: r.get("title") or r["key"] for r in records})
            nadpisy, vsechny = set(re.findall(r"(?m)^## (.+?)\s*$", text)), {z["klic"] for z in jload("zaznamy.json", [])}
            for nadpis, z in jload("zajimavosti_doklady.json", {}).items():   # „Odkud to víme“ (web/src/lib/doklady.js)
                if nadpis not in nadpisy:
                    print(f"POZOR: zajimavosti_doklady.json: zajímavost „{nadpis}“ v zajimavosti.md není (přejmenovaná?).")
                for d in z.get("doklady", []):
                    if not d.get("odkaz") and d.get("zapis") not in vsechny:
                        print(f"POZOR: zajimavosti_doklady.json: „{nadpis}“ odkazuje na neznámý zápis {d.get('zapis')}.")
        write(os.path.join(gen_dir, dst), text)
    if public_cfg["kronikaOsa"]:   # časová osa: události jako karty vlevo/vpravo od osy, doby jako milníky
        doby_path = os.path.join(WEB, "src", "lib", "doby.json")
        epochy = json.load(open(doby_path, encoding="utf-8")).get("epochy", []) if os.path.exists(doby_path) else []
        nazvy = {r.get("key"): (r.get("title") or r.get("nazev") or r.get("key")) for r in records}
        write(os.path.join(gen_dir, "kronika.md"), kron.pro_web(kronika_path, {l["name"]: l["color"] for l in lines.values()}, epochy, nazvy,
                                                               {r.get("key"): r.get("kind") for r in records}))
    # obrázky k příběhům (hlavička příběhu „obrazek: x.svg“): data/ilustrace/ → public/img/ilustrace/
    ilustrace = os.path.join(DATA, "ilustrace")
    if os.path.isdir(ilustrace):
        shutil.copytree(ilustrace, os.path.join(WEB, "public", "img", "ilustrace"), dirs_exist_ok=True)
    import naslepo

    def misto_pro_fotku(m):   # prohlížeč nechá místo předem, jinak se stránka při načtení fotky posune a odkaz na kapitolu mine cíl
        cesta = os.path.join(ilustrace, m.group(2))
        roz = naslepo.rozmer(cesta) if m.group(2).lower().endswith((".jpg", ".jpeg")) and os.path.exists(cesta) and "style=" not in m.group(0) else None
        return m.group(0) if not roz else f'{m.group(1)} style="aspect-ratio:{roz[0]}/{roz[1]};width:min(100%,{roz[0]}px,{32 * roz[0] / roz[1]:.1f}rem)"'
    pribehy_md = {k: re.sub(r'(<img [^>]*?src="/img/ilustrace/([^"/]+)")(?=[^>]*>)', misto_pro_fotku, t) for k, t in pribehy_md.items()}
    write(os.path.join(gen_dir, "pribeh.md"), pribehy_md[""] if has_story else "---\ntitle: Příběh\nlead: ''\n---\n")
    extra_dir = os.path.join(gen_dir, "pribehy")
    os.makedirs(extra_dir, exist_ok=True)
    for f in os.listdir(extra_dir):
        os.remove(os.path.join(extra_dir, f))
    for d in public_cfg["dalsi_pribehy"]:
        write(os.path.join(extra_dir, d["slug"] + ".md"), pribehy_md[d["slug"]])
    rody_dir = os.path.join(gen_dir, "rody")   # příběhy rodin pro stránky rodů (viz rod_secs výše)
    os.makedirs(rody_dir, exist_ok=True)
    for f in os.listdir(rody_dir):
        os.remove(os.path.join(rody_dir, f))
    for l in lines.values():
        secs = rod_secs.get(l["k"], [])
        if secs:
            write(os.path.join(rody_dir, f"{l['slug']}.md"), "\n".join(secs))
    old_rodiny = os.path.join(gen_dir, "rodiny.md")   # dřívější samostatná záložka Rodiny (zrušena)
    if os.path.exists(old_rodiny):
        os.remove(old_rodiny)

    hrefs = os.path.join(gen_dir, "fan_hrefs.json")
    json.dump({k: f"/osoba/{s}/" for k, s in slugs.items()}, open(hrefs, "w", encoding="utf-8", newline="\n"))
    subprocess.run([sys.executable, "-I", "-X", "utf8", os.path.join(TOOLS, "fan_chart.py"),
                    os.path.join(gen_dir, "fan.svg"), "--web", hrefs], check=True, capture_output=True)

    # Domy předků (volitelná stránka): web/src/data/domy.json, bez domů prázdný seznam
    subprocess.run([sys.executable, "-I", "-X", "utf8", os.path.join(TOOLS, "export_domy.py")], check=True)

    gated = login_files(cfg)

    for key in skryte_zap | skryte_dok:   # obrázky, které tu zůstaly z místního náhledu se žijícími
        for sub in ("img", "zdroje"):
            stary = os.path.join(WEB, "public", sub, key + ".jpg")
            if os.path.exists(stary):
                os.remove(stary)
    copied = 0
    # rámečky už nakreslené do public/zdroje (klíč → rámečky): překreslit jen snímky, jejichž rámečky se změnily.
    # Dřív se po každé změně data/zvyrazneni.json (každý ramecek.py) překreslovaly všechny plné snímky s rámečky
    # (stovky velkých skenů přes ImageMagick, export trval minuty). Evidence je mimo public/, na web nejde.
    nakresleno_json = os.path.join(WEB, ".ramecky_zdroju.json")
    try:
        nakresleno = json.load(open(nakresleno_json, encoding="utf-8"))
    except (OSError, ValueError):
        nakresleno = None
    if not isinstance(nakresleno, dict):
        nakresleno = None   # evidence chybí, je poškozená nebo cizí: první běh, rozhoduje čas změny zvyrazneni.json
    prvni_evidence = nakresleno is None
    nakresleno = nakresleno or {}
    zv = os.path.join(DATA, "zvyrazneni.json")
    hl_mtime = os.path.getmtime(zv) if os.path.exists(zv) else 0
    try:
        for sub, src_dir in (("img", VYREZY), ("zdroje", ZDROJE)):
            dst_dir = os.path.join(WEB, "public", sub)
            os.makedirs(dst_dir, exist_ok=True)
            for key in list(recs) + [d["img"] for d in docs_cfg] + ([cfg["uvod"]["foto"]] if cfg.get("uvod", {}).get("foto") else []) + avatary:
                src = os.path.join(src_dir, key + ".jpg")
                dst = os.path.join(dst_dir, key + ".jpg")
                if not os.path.exists(src):
                    continue
                boxes = hl.get(key, {}).get("boxes", []) if sub == "zdroje" else []
                stale = not os.path.exists(dst) or os.path.getmtime(src) > os.path.getmtime(dst)
                if sub == "zdroje" and not stale:
                    # bez evidence nevíme, co je nakresleno: jako dřív rozhoduje, zda se zvyrazneni.json změnilo po snímku
                    stale = (bool(boxes) and hl_mtime > os.path.getmtime(dst)) if prvni_evidence \
                        else nakresleno.get(key, []) != boxes
                if stale:
                    if not (sub == "zdroje" and boxes and draw_boxes(src, dst, boxes, os.path.join(VYREZY, key + ".jpg"))):
                        shutil.copy2(src, dst)
                    copied += 1
                if sub == "zdroje":
                    nakresleno[key] = boxes   # až po úspěšném nakreslení nebo zkopírování
    finally:   # i po pádu uložit, co už je hotové; zápis přes dočasný soubor, aby nezůstala půlka
        tmp = nakresleno_json + ".tmp"
        write(tmp, json.dumps(nakresleno, ensure_ascii=False, sort_keys=True))
        os.replace(tmp, nakresleno_json)
    print(f"{len(people)} osob, {len(families)} rodin, {len(records)} zápisů, {len(lines)} rodů, {len(places)} míst; "
          f"zkopírováno {copied} obrázků; přihlášení {'zapnuté' if gated else 'VYPNUTÉ (web je otevřený)'}")

    # odkazy v textech, které nikam nevedou (adresa osoby se změní třeba doplněním roku narození: jan-novak → jan-novak-1798)
    targets = dict(osoba=people, zdroj=recs, rod=lines, rodina=families,
                   misto={slugify(a["cp"]): 1 for a in cfg.get("adresy", [])})   # stránky Místa (/misto/<id>/)
    for a in cfg.get("adresy", []):   # obrázky v příběhu domu: zaznam = klíč zápisu, obr = obrázek z dokumenty.json
        for x in a.get("pribeh", []):
            for key in [x["zaznam"]] if isinstance(x.get("zaznam"), str) else x.get("zaznam", []):
                if key not in recs:
                    print(f"POZOR: {a['cp']} ({x.get('rok')}): neznámý zápis „{key}“ v příběhu domu (web.json)")
            if x.get("obr") and x["obr"] not in {d["img"] for d in docs_cfg}:
                print(f"POZOR: {a['cp']} ({x.get('rok')}): obrázek „{x['obr']}“ není v data/dokumenty.json")
    texts = {f: open(os.path.join(gen_dir, f), encoding="utf-8").read() for f in ("pribeh.md", "zajimavosti.md", "dalsi_pribuzni.md")}
    for d in public_cfg["dalsi_pribehy"]:
        texts[d["soubor"]] = open(os.path.join(extra_dir, d["slug"] + ".md"), encoding="utf-8").read()
    texts["vypraveni.md"] = "\n".join(stories.values())
    texts["rodiny.md"] = "\n".join(s for secs in rod_secs.values() for s in secs)
    texts["novinky.md"] = "\n".join(n["text"] for n in news)
    texts["web.json"] = json.dumps(cfg, ensure_ascii=False)
    texts["osoby.py (hypotézy)"] = json.dumps(hypotheses, ensure_ascii=False)
    broken = [(f, m.group(0)) for f, t in texts.items()
              for m in re.finditer(r"/(osoba|zdroj|rod|rodina|misto)/([^/\s)\"'#?<>\]]+)", t) if m.group(2) not in targets[m.group(1)]]
    # příběhy: /pribehy/<slug>/, hlavní na adrese svého rodu (web/src/lib/stories.js)
    hlavni_rod = (cfg.get("pribeh") or {}).get("rod") or 8
    pribehy_ok = {d["slug"] for d in public_cfg["dalsi_pribehy"]}
    if has_story:
        pribehy_ok.add(next((l["slug"] for l in lines.values() if l["k"] == hlavni_rod), "rod"))
    broken += [(f, m.group(0)) for f, t in texts.items() for m in re.finditer(r"(?<![\w/.-])/(pribehy?)/([^/\s)\"'#?<>\]\\]+)", t)
               if m.group(1) == "pribeh" or m.group(2) not in pribehy_ok]
    for f, link in dict.fromkeys(broken):
        print(f"POZOR: nefunkční odkaz {link}/ v {f} – oprav ho (adresy stránek jsou ve web/src/data/site.json)")


if __name__ == "__main__":
    main()
