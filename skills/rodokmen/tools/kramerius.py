#!/usr/bin/env python3
"""Hledání v Krameriu NK ČR (Národní digitální knihovna, API v5) – úryvky z plného textu a licence každé stránky.

Použití (z kořene projektu; brzdu tools/slusne.py si nástroj načte sám):
  kramerius.py '<dotaz Solr>' [n] [--verejna]   -> stránky s nálezem: datum | titul | s. strana | LICENCE | uuid + úryvky
        dotaz = Solr nad OCR, např. 'text_ocr:"Jan Novák" AND rok:[1900 TO 1910]'
                (slovo, "fráze", Novák*, AND/OR; root_title:"Název titulu"); --verejna = jen veřejná díla
  kramerius.py stranka <uuid stránky> '<výraz>' -> víc úryvků z jedné stránky (i neveřejné); výraz = slovo, OR výrazů
  kramerius.py tituly '<dotaz Solr>' [n]        -> ve kterých titulech (novinách, adresářích…) je nejvíc stránek s nálezem
  kramerius.py licence <uuid>                    -> licence stránky a odkaz ke čtení na ndk.cz
  kramerius.py snimek <uuid> <vystup.jpg>        -> stáhne obrázek stránky (u neveřejného díla jen, když ho server vydá)

Licence (pole dostupnost a dnnt-labels) – jen informace u výsledku, použití snímku řeší uživatel:
  VOLNÉ    = veřejné dílo, server snímek vydá každému.
  DNNT     = dílo nedostupné na trhu (štítek dnnto/dnntt): server snímek bez přihlášení nevydá (403); čtenář NK
             ho otevře po přihlášení na ndk.cz („Přihlásit knihovním účtem / eduID“) – podmínky NDK viz ndk.cz.
  TERMINÁL = jen na počítačích v Národní knihovně; případně žádost o kopii.
Úryvky z vyhledávání (krátké okno kolem slova) vrací Kramerius u všech licencí i bez přihlášení.
Dotazy se ukládají do mezipaměti pracovni/kramerius/ (opakovaný dotaz bez sítě); brzda 1 dotaz za 2 s.
"""
import hashlib, json, os, re, sys, urllib.error, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slusne  # noqa: E402,F401 – brzda proti zablokování archivem (společný limit dotazů, tools/slusne.py)
for _s in (sys.stdout, sys.stderr):   # UTF-8 výstup i na Windows bez -X utf8
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

SERVER = "https://kramerius5.nkp.cz"
API = SERVER + "/search/api/v5.0/search"
CTENI = "https://ndk.cz/uuid/"
ROOT = os.environ.get("RODOKMEN_PROJEKT") or os.getcwd()
CACHE = os.path.join(ROOT, "pracovni", "kramerius")
POLE = "PID,root_title,root_pid,datum_str,details,dostupnost,dnnt-labels"


def licence(doc):
    """VOLNÉ / DNNT / TERMINÁL podle polí dostupnost (policy) a dnnt-labels dokumentu Krameria."""
    if doc.get("dostupnost") == "public" or doc.get("policy") == "public":
        return "VOLNÉ"
    stitky = doc.get("dnnt-labels") or []
    if "dnnto" in stitky or "dnntt" in stitky:
        return "DNNT"
    return "TERMINÁL"


def dotaz(params):
    """Dotaz na vyhledávání Krameria; výsledek z mezipaměti, je-li."""
    os.makedirs(CACHE, exist_ok=True)
    key = hashlib.sha1(json.dumps(params, sort_keys=True).encode()).hexdigest()[:16]
    fn = os.path.join(CACHE, key + ".json")
    if os.path.exists(fn):
        with open(fn, encoding="utf-8") as f:
            return json.load(f)
    d = json.load(urllib.request.urlopen(API + "?" + urllib.parse.urlencode(params), timeout=90))
    with open(fn, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False)
    return d


def roky(q):
    """Období v dotazu hledá v poli rok i datum_begin: datum_begin nemá většina čísel novin, rok zase dvouleté ročníky („1904-1905“)."""
    return re.sub(r"\b(?:rok|datum_begin):(\[[^\]]*\]|\d{4}\b)", r"(rok:\1 OR datum_begin:\1)", q)


def cist(s):
    s = re.sub(r"\s+", " ", s.replace("﻿", "")).strip()
    return s.replace("<em>", "«").replace("</em>", "»")


def strana(det):
    det = det[0] if isinstance(det, list) and det else str(det or "")
    return re.split(r"[\s\xa0#]", det.strip())[0]


def hledej(q, n=30, frag=200, snip=3, verejna=False):
    """Stránky s nálezem: (celkem, [(datum, titul, strana, licence, uuid, [úryvky])])."""
    p = {"q": roky(q) + " AND fedora.model:page" + (" AND dostupnost:public" if verejna else ""), "fl": POLE, "rows": n, "wt": "json", "hl": "true",
         "hl.fl": "text_ocr", "hl.fragsize": frag, "hl.snippets": snip}
    d = dotaz(p)
    hl = d.get("highlighting", {})
    out = []
    for x in d["response"]["docs"]:
        out.append((x.get("datum_str", ""), str(x.get("root_title", ""))[:60], strana(x.get("details")),
                    licence(x), x["PID"], [cist(h) for h in hl.get(x["PID"], {}).get("text_ocr", [])]))
    return d["response"]["numFound"], out


def tituly(q, n=15):
    """Tituly s nejvíc stránkami s nálezem (fazeta root_pid – root_title je v indexu dělený na slova)."""
    p = {"q": roky(q) + " AND fedora.model:page", "rows": 0, "wt": "json", "facet": "true",
         "facet.field": "root_pid", "facet.limit": n, "facet.mincount": 1}
    d = dotaz(p)
    f = d["facet_counts"]["facet_fields"]["root_pid"]
    out = []
    for pid, pocet in zip(f[0::2], f[1::2]):
        r = dotaz({"q": 'PID:"%s"' % pid, "fl": "root_title", "rows": 1, "wt": "json"})
        doc = (r["response"]["docs"] or [{}])[0]
        out.append((pocet, str(doc.get("root_title", "?"))[:80], pid))
    return d["response"]["numFound"], out


def stranka_info(pid):
    r = dotaz({"q": 'PID:"%s"' % pid, "fl": POLE, "rows": 1, "wt": "json"})
    docs = r["response"]["docs"]
    if not docs:
        sys.exit("stránka %s v Krameriu není" % pid)
    return docs[0]


def main(a):
    if not a or a[0] in ("-h", "--help"):
        sys.exit(__doc__)
    c = a[0]
    if c == "stranka":
        pid, vyraz = a[1], a[2]
        tot, out = hledej('PID:"%s" AND text_ocr:(%s)' % (pid, vyraz), 1, frag=300, snip=10)
        if not tot:
            print("na stránce bez nálezu:", vyraz)
        for dat, tit, s, lic, p, frs in out:
            print("%s | %s | s. %s | %s | %s%s" % (dat, tit, s, lic, CTENI, p))
            for f in frs:
                print("  ·", f)
    elif c == "tituly":
        tot, out = tituly("(" + a[1] + ")", int(a[2]) if len(a) > 2 else 15)
        print("stran celkem:", tot)
        for pocet, tit, pid in out:
            print("%6d  %s  %s" % (pocet, tit, pid))
    elif c == "licence":
        doc = stranka_info(a[1])
        print("%s | %s | s. %s | %s | %s%s" % (doc.get("datum_str", ""), doc.get("root_title", ""),
                                             strana(doc.get("details")), licence(doc), CTENI, a[1]))
    elif c == "snimek":
        pid, vystup = a[1], a[2]
        lic = licence(stranka_info(pid))
        if lic != "VOLNÉ":
            print("Stránka je %s – licenci a použití snímku řeší uživatel; zkouším stáhnout." % lic, file=sys.stderr)
        try:
            data = urllib.request.urlopen(SERVER + "/search/img?" + urllib.parse.urlencode(
                {"pid": pid, "stream": "IMG_FULL"}), timeout=120).read()
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):   # brzda slusne.py 403 u neveřejného díla nepočítá jako blokaci
                sys.exit("Server snímek bez přihlášení nevydal (HTTP %d). Otevři stránku v prohlížeči "
                         "(přihlášený čtenář NK): %s%s" % (e.code, CTENI, pid))
            raise
        with open(vystup, "wb") as f:
            f.write(data)
        print("uloženo:", vystup, len(data), "B")
    else:
        volby = a[1:]
        if [x for x in volby if x != "--verejna" and not x.isdigit()]:   # překlep ve volbě nesmí tiše hledat jinak
            sys.exit(__doc__)
        # dotaz v závorce: „A OR B“ by se jinak s filtrem stránek spojil jen u B
        tot, out = hledej("(" + c + ")", int(next((x for x in volby if x.isdigit()), 30)), verejna="--verejna" in volby)
        print("nalezeno stran:", tot, "" if tot <= len(out) else "(vypsáno %d)" % len(out))
        for dat, tit, s, lic, p, frs in out:
            print("- %s | %s | s. %s | %s | %s" % (dat, tit, s, lic, p))
            if frs:
                print("    " + " … ".join(frs)[:400])


if __name__ == "__main__":
    main(sys.argv[1:])
