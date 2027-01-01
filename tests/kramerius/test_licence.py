"""Test licencí a povelů tools/kramerius.py – offline, vyhledávání Krameria se podvrhne.

Z kořene repozitáře:
  python3 -I tests/kramerius/test_licence.py skills/rodokmen/tools
Pole ověřena na kramerius5.nkp.cz 17. 12. 2026: dostupnost public/private, dnnt-labels [dnnto] = DNNT online,
[covid] = přístup jen v době pandemie (dnes jen terminál NK), [] = terminál.
"""
import contextlib, io, os, sys, tempfile

TOOLS = os.path.abspath(sys.argv[1])
sys.path.insert(0, TOOLS)
os.environ["RODOKMEN_PROJEKT"] = tempfile.mkdtemp()
import kramerius  # noqa: E402

vysledky = []


def check(nazev, ok, detail=""):
    vysledky.append(bool(ok))
    print(f"[{'OK ' if ok else 'CHYBA'}] {nazev}{'' if ok else '  ' + str(detail)[:600]}", flush=True)


DOCS = {
    "uuid:volna": {"PID": "uuid:volna", "dostupnost": "public", "root_title": "Adresář 1915", "datum_str": "1915",
                   "details": ["120\xa0\n   ##NormalPage"]},
    "uuid:dnnt": {"PID": "uuid:dnnt", "dostupnost": "private", "dnnt-labels": ["dnnto"], "root_title": "Obzor",
                  "datum_str": "1.5.1930", "details": ["12 ##NormalPage"]},
    "uuid:covid": {"PID": "uuid:covid", "dostupnost": "private", "dnnt-labels": ["covid"], "root_title": "Týdeník",
                   "datum_str": "3.3.1920", "details": ["4 ##NormalPage"]},
}
VOLANI = []
check("období v rok i datum_begin", all(kramerius.roky(f"text_ocr:Novák AND {p}:[1900 TO 1910]") ==
      "text_ocr:Novák AND (rok:[1900 TO 1910] OR datum_begin:[1900 TO 1910])" for p in ("rok", "datum_begin")))
check("jeden rok a dotaz bez období", kramerius.roky("rok:1905") == "(rok:1905 OR datum_begin:1905)" and kramerius.roky("text_ocr:rok") == "text_ocr:rok")


def fake_dotaz(p):
    VOLANI.append(dict(p))
    q = p["q"]
    if p.get("facet") == "true":
        return {"response": {"numFound": 7}, "facet_counts": {"facet_fields": {"root_pid": ["uuid:r1", 5, "uuid:r2", 2]}}}
    if q.startswith('PID:"uuid:r'):
        return {"response": {"docs": [{"root_title": "Titul " + q[-3:-1]}]}}
    for pid, d in DOCS.items():
        if q.startswith('PID:"%s"' % pid):
            return {"response": {"numFound": 1, "docs": [d]},
                    "highlighting": {pid: {"text_ocr": ["Novák <em>Jan</em>"]}}}
    docs = list(DOCS.values())
    return {"response": {"numFound": len(docs), "docs": docs},
            "highlighting": {d["PID"]: {"text_ocr": ["… <em>Novák</em> …"]} for d in docs}}


kramerius.dotaz = fake_dotaz


def spust(argv):
    buf = io.StringIO()
    kod = 0
    with contextlib.redirect_stdout(buf):
        try:
            kramerius.main(argv)
        except SystemExit as e:
            kod = e.code
    return buf.getvalue(), kod


check("licence volné", kramerius.licence(DOCS["uuid:volna"]) == "VOLNÉ")
check("licence DNNT (dnnto)", kramerius.licence(DOCS["uuid:dnnt"]) == "DNNT")
check("licence covid = terminál", kramerius.licence(DOCS["uuid:covid"]) == "TERMINÁL")
check("licence bez štítků = terminál", kramerius.licence({"dostupnost": "private"}) == "TERMINÁL")
check("licence z item API (policy)", kramerius.licence({"policy": "public"}) == "VOLNÉ")

out, kod = spust(['text_ocr:Novák', '5'])
check("hledání: licence u každého výsledku",
      "| VOLNÉ |" in out and "| DNNT |" in out and "| TERMINÁL |" in out and "s. 120 |" in out, out)
check("hledání: úryvek se zvýrazněním «»", "«Novák»" in out, out)
check("hledání: jen stránky (fedora.model:page)", VOLANI[-1]["q"].endswith("AND fedora.model:page"), VOLANI[-1])

out, kod = spust(["stranka", "uuid:dnnt", "Jan"])
check("stranka: dotaz na jednu stránku", VOLANI[-1]["q"].startswith('PID:"uuid:dnnt" AND text_ocr:(Jan)'), VOLANI[-1])
check("stranka: odkaz ke čtení a úryvky", "https://ndk.cz/uuid/uuid:dnnt" in out and "· Novák «Jan»" in out, out)

out, kod = spust(["tituly", "text_ocr:Novák"])
check("tituly: fazeta root_pid s názvy", "     5  Titul r1  uuid:r1" in out and "stran celkem: 7" in out, out)

stazeno = []
kramerius.urllib.request.urlopen = lambda *a, **k: stazeno.append(a) or io.BytesIO(b"\xff\xd8JPEG\xff\xd9")
cil = os.path.join(os.environ["RODOKMEN_PROJEKT"], "s.jpg")
out, kod = spust(["snimek", "uuid:dnnt", cil])
check("snimek: DNNT zkusí stáhnout (licenci řeší uživatel)", os.path.exists(cil) and stazeno, (out, kod))
os.remove(cil); stazeno.clear()


def odmitne(*a, **k):
    stazeno.append(a)
    raise kramerius.urllib.error.HTTPError(a[0], 403, "Forbidden", {}, None)


kramerius.urllib.request.urlopen = odmitne
out, kod = spust(["snimek", "uuid:covid", cil])
check("snimek: server nevydá (403) – odkaz do prohlížeče, nic neuloží",
      kod and "HTTP 403" in str(kod) and "ndk.cz/uuid/uuid:covid" in str(kod) and not os.path.exists(cil), kod)
kramerius.urllib.request.urlopen = lambda *a, **k: stazeno.append(a) or io.BytesIO(b"\xff\xd8JPEG\xff\xd9")
stazeno.clear()
out, kod = spust(["snimek", "uuid:volna", cil])
check("snimek: volné dílo stáhne IMG_FULL", os.path.exists(cil) and stazeno and "IMG_FULL" in stazeno[0][0], (out, kod))

print(f"\n{sum(vysledky)}/{len(vysledky)} v pořádku")
sys.exit(0 if all(vysledky) else 1)
