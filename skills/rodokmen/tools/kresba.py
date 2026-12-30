#!/usr/bin/env python3
"""Kresby k příběhům: jeden styl (teplé barvy, tmavý obrys, formát 900 × 360) a hotové díly, ze kterých se scéna složí.

  python3 -I tools/kresba.py dily [soubor.svg]   přehled všech dílů s názvy (výchozí pracovni/kresba_dily.svg)

Kresby projektu piš do data/kresby.py a spouštěj z kořene projektu, uloží se do data/ilustrace/:
  import sys; sys.path.insert(0, "tools")
  from kresba import *
  uloz("mlyn.svg", scena("Mlýn u řeky", slunce(110, 70) + kopec(200) + kopec(250, POLE)
       + mlyn(380, 262) + strom(700, 262, 1.4) + voda(290)))
Díly se kreslí v pořadí zápisu (první je vzadu). x, y = střed dole, tedy místo, kde věc stojí; s = velikost.
Chybí-li díl, nakresli ho v data/kresby.py jako funkci, která vrátí SVG. Obrys a tloušťku čáry dědí ze scény.
"""
import math, os, re, sys

INK, RED, GOLD, BLUE, WHITE, PAPER = "#33261b", "#b2352b", "#e3ab2f", "#24578c", "#f2efe8", "#f5ecda"
WOOD, DARKWOOD, STONE, IRON = "#a9713f", "#7b5233", "#cdbfa6", "#59636b"
LOUKA, POLE, LES, HORY, CESTA, NOC, STRNISTE = "#a9b86c", "#8fa35a", "#6f8a4f", "#93a8a0", "#e3d0a3", "#24405f", "#b5a06a"
SIRKA, VYSKA = 900, 360


def scena(popis, *dily, nebe=PAPER):
    """Celý obrázek. popis = krátká věta, kterou přečte čtečka."""
    popis = popis.replace("&", "&amp;").replace("<", "&lt;")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIRKA} {VYSKA}" role="img"><title>{popis}</title>'
            f'<defs><clipPath id="r"><rect width="{SIRKA}" height="{VYSKA}" rx="14"/></clipPath></defs>'
            f'<g clip-path="url(#r)" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round">'
            f'<rect width="{SIRKA}" height="{VYSKA}" fill="{nebe}" stroke="none"/>{"".join(dily)}</g></svg>')


def uloz(nazev, svg):
    if not re.fullmatch(r"[a-z0-9-]+\.svg", nazev):
        raise SystemExit(f"{nazev}: název souboru jen malá písmena bez diakritiky, číslice a pomlčky, přípona .svg")
    os.makedirs(os.path.join("data", "ilustrace"), exist_ok=True)
    cesta = os.path.join("data", "ilustrace", nazev)
    with open(cesta, "w", encoding="utf-8", newline="\n") as f:
        f.write(svg + "\n")
    print("Uloženo", cesta)


def dil(x, y, s, telo, zrcadlo=False):
    """Posune a zvětší díl nakreslený kolem bodu 0,0 (střed dole); čára zůstane stejně silná."""
    return f'<g transform="translate({x},{y}) scale({-s if zrcadlo else s},{s})" stroke-width="{2.6 / s:.2f}">{telo}</g>'


# ---- krajina a obloha ----
def slunce(x, y, r=32, barva=GOLD):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{barva}" stroke="none" opacity=".88"/>'


def mrak(x, y, s=1, barva="#fff"):
    return dil(x, y, s, f'<path d="M-35,12C-57,12 -57,-14 -35,-12C-31,-36 5,-38 11,-18C35,-26 49,8 25,12Z" fill="{barva}"/>')


def dest(x, y):
    return f'<path d="M{x},{y}l-10,24M{x + 26},{y + 8}l-10,24M{x + 52},{y}l-10,24" stroke="{BLUE}" fill="none"/>'


def hvezdy(*body):
    return "".join(f'<circle cx="{x}" cy="{y}" r="2.4" fill="#fff" stroke="none"/>' for x, y in body)


def kopec(y, barva=LOUKA, vlna=26):
    """Pás země přes celou šířku; y = kde zhruba začíná."""
    return f'<path d="M-10,{y + vlna // 2}C160,{y - vlna} 340,{y + vlna} 520,{y}S780,{y - vlna} 910,{y + 6}V370H-10Z" fill="{barva}"/>'


def hory(y, barva=HORY):
    return f'<path d="M-10,{y}C60,{y - 90} 130,{y - 100} 200,{y - 50}C260,{y - 120} 340,{y - 90} 400,{y - 34}C520,{y - 90} 640,{y - 20} 760,{y - 60}S880,{y - 20} 910,{y}V370H-10Z" fill="{barva}"/>'


def voda(y, barva=BLUE):
    """Řeka nebo rybník přes celou šířku dole."""
    vlnky = "".join(f"M{x},{y + d}q12,-9 24,0t24,0" for x, d in ((70, 34), (250, 50), (430, 32), (610, 48), (770, 30)))
    return f'<path d="M-10,{y + 6}C160,{y - 14} 340,{y + 16} 520,{y}S780,{y - 8} 910,{y + 6}V370H-10Z" fill="{barva}"/><path d="{vlnky}" fill="none" stroke="{WHITE}" stroke-width="2.2"/>'


def cesta(x1, y1, x2=None, barva=CESTA):
    """Cesta od dolního okraje (x2) k bodu x1, y1, směrem dál se zužuje."""
    x2 = x1 - 200 if x2 is None else x2
    m = (y1 + 370) / 2
    return (f'<path d="M{x1 - 7},{y1}C{x1 - 10},{m} {x2 + 40},{m - 10} {x2 - 60},370H{x2 + 60}'
            f'C{x2 + 130},{m + 6} {x1 + 24},{m + 14} {x1 + 7},{y1}Z" fill="{barva}" stroke-width="2"/>')


def strom(x, y, s=1, barva=LES):
    return dil(x, y, s, f'<path d="M-6,0L-4,-44H5L7,0Z" fill="{DARKWOOD}"/><path d="M0,-38C-38,-32 -44,-70 -22,-80C-24,-110 20,-116 24,-88C48,-80 42,-36 0,-38Z" fill="{barva}"/>')


def smrk(x, y, s=1, barva="#5f7f4a"):
    return dil(x, y, s, f'<path d="M-4,0V-14H4V0Z" fill="{DARKWOOD}"/><path d="M0,-92L-14,-62H-7L-22,-36H-12L-28,-12H28L12,-36H22L7,-62H14Z" fill="{barva}"/>')


def klas(x, y, s=1):
    zrna = "".join(f'<path d="M0,{-70 - i * 16}q-20,-4 -18,-22q16,4 18,22ZM0,{-70 - i * 16}q20,-4 18,-22q-16,4 -18,22Z" fill="{GOLD}"/>' for i in range(4))
    return dil(x, y, s, f'<path d="M0,0V-140" fill="none" stroke="{DARKWOOD}" stroke-width="4"/>{zrna}<path d="M0,-134q-9,-14 0,-28q9,14 0,28Z" fill="{GOLD}"/>')


def plot(x, y, n=7):
    laty = "".join(f'<path d="M{x + i * 19},{y}V{y - 22}l5,-6l5,6V{y}Z" fill="#c9a37a" stroke-width="1.8"/>' for i in range(n))
    return laty + f'<path d="M{x - 4},{y - 13}H{x + n * 19 - 4}" stroke-width="3"/>'


# ---- stavby ----
def okno(x, y, w=20, h=26, sklo=BLUE):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{sklo}"/>'
            f'<path d="M{x + w / 2},{y}V{y + h}M{x},{y + h / 2}H{x + w}" stroke="{WHITE}" stroke-width="2"/>')


def dum(x, y, s=1, strecha=RED, zed=WHITE, sklo=BLUE):
    """Zděný dům s komínem."""
    return dil(x, y, s, f'<path d="M34,-112V-136H52V-104Z" fill="#a4583f"/><path d="M-80,0V-72H80V0Z" fill="{zed}"/><path d="M-94,-70L-58,-122H58L94,-70Z" fill="{strecha}"/>'
               f'{okno(-62, -50, sklo=sklo)}{okno(-26, -50, sklo=sklo)}{okno(46, -50, sklo=sklo)}<path d="M8,0V-46H34V0Z" fill="{DARKWOOD}"/>')


def chalupa(x, y, s=1, strecha=DARKWOOD, sklo=PAPER):
    """Roubená chalupa pod doškem."""
    tramy = "".join(f"M-70,{-14 - i * 14}H70" for i in range(3))
    return dil(x, y, s, f'<path d="M-70,0V-58H70V0Z" fill="{WOOD}"/><path d="{tramy}" stroke-width="1.6"/><path d="M-86,-56L-54,-116H54L86,-56Z" fill="{strecha}"/>'
               f'{okno(-52, -42, 24, 20, sklo)}<path d="M12,0V-44H38V0Z" fill="{INK}"/>')


def kostel(x, y, s=1, strecha=RED):
    return dil(x, y, s, f'<path d="M-20,0V-62H70V0Z" fill="{WHITE}"/><path d="M-20,-62L-4,-94H58L80,-60Z" fill="{strecha}"/><path d="M8,-14V-38a8,8 0 0 1 16,0V-14ZM38,-14V-38a8,8 0 0 1 16,0V-14Z" fill="{BLUE}"/>'
               f'<path d="M-62,0V-104H-20V0Z" fill="{WHITE}"/><path d="M-68,-102C-62,-124 -54,-128 -41,-150C-28,-128 -20,-124 -14,-102Z" fill="{strecha}"/><path d="M-41,-150V-174M-49,-166H-33" stroke-width="3"/>'
               f'<path d="M-48,-66V-80a7,7 0 0 1 14,0V-66Z" fill="{BLUE}"/><path d="M-50,0V-22a9,9 0 0 1 18,0V0Z" fill="{DARKWOOD}"/>')


def zamek(x, y, s=1, strecha=RED, sklo=BLUE):
    okna = "".join(okno(a, b, 16, 22, sklo) for a in (-130, -98, -66, 50, 82, 114) for b in (-88, -42))
    return dil(x, y, s, f'<path d="M-146,0V-102H146V0Z" fill="{WHITE}"/><path d="M-160,-100L-132,-142H132L160,-100Z" fill="{strecha}"/><path d="M-34,0V-124H34V0Z" fill="{STONE}"/>'
               f'<path d="M-44,-122L0,-164L44,-122Z" fill="{strecha}"/><path d="M-12,-164V-184H12V-164M-16,-184L0,-202L16,-184Z" fill="{GOLD}"/>{okna}{okno(-22, -96, 16, 24, sklo)}{okno(6, -96, 16, 24, sklo)}<path d="M-16,0V-34a16,16 0 0 1 32,0V0Z" fill="{INK}"/>')


def kolo(x, y, r=48):
    """Mlýnské kolo nebo kolo vozu; x, y = střed."""
    p = "".join(f"M{x},{y}L{x + r * math.cos(a):.1f},{y + r * math.sin(a):.1f}" for a in (i * math.pi / 4 for i in range(8)))
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="{r * .2 + 5:.1f}"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{DARKWOOD}" stroke-width="{r * .2:.1f}"/>'
            f'<path d="{p}" stroke="{DARKWOOD}" stroke-width="{max(2.4, r * .1):.1f}"/><circle cx="{x}" cy="{y}" r="{r * .15:.1f}" fill="{INK}"/>')


def mlyn(x, y, s=1, kol=2, strecha=RED):
    """Mlýn s koly po pravé straně."""
    kola = "".join(kolo(158 + i * 104, -8, 46) for i in range(kol))
    return dil(x, y, s, f'<path d="M104,-90H{170 + (kol - 1) * 104}V-78H104Z" fill="{DARKWOOD}"/>{kola}<path d="M-110,0V-98H106V0Z" fill="{WHITE}"/><path d="M-128,-96L-84,-166H80L124,-96Z" fill="{strecha}"/>'
               f'{okno(-84, -72)}{okno(-40, -72)}{okno(60, -72)}<path d="M4,0V-60H42V0Z" fill="{INK}"/>')


def tovarna(x, y, s=1):
    return dil(x, y, s, f'<path d="M52,-60L58,-160H78L84,-60Z" fill="#a4583f"/><path d="M68,-166C60,-190 96,-186 98,-206C128,-214 142,-186 118,-180C104,-176 84,-182 74,-166Z" fill="#a69a8c"/>'
               f'<path d="M-96,0V-66L-56,-92V-66L-16,-92V-66L24,-92V-66H96V0Z" fill="#a4583f"/>{okno(-80, -46, 28, 24)}{okno(-36, -46, 28, 24)}<path d="M30,0V-44H66V0Z" fill="{INK}"/>')


# ---- doprava ----
def vlak(x, y, s=1, vagonu=2):
    def vuz(a):
        return f'<path d="M{a - 78},-14V-62H{a}V-14Z" fill="{RED}"/><path d="M{a - 52},-14V-54H{a - 26}V-14Z" fill="{DARKWOOD}"/><path d="M{a},-20H{a + 12}" stroke-width="4"/><g fill="{INK}"><circle cx="{a - 60}" cy="-8" r="8"/><circle cx="{a - 18}" cy="-8" r="8"/></g>'
    vagony = "".join(vuz(-62 - i * 90) for i in range(vagonu))
    return dil(x, y, s, f'{vagony}<path d="M-50,-14V-84H-8V-52H54V-14Z" fill="{BLUE}"/><path d="M-56,-84H-2V-92H-56Z" fill="{INK}"/>{okno(-40, -74, 22, 20, PAPER)}<path d="M28,-52L24,-86H50L46,-52Z" fill="{INK}"/>'
               f'<path d="M36,-92C28,-116 62,-112 58,-134C92,-146 104,-112 80,-108C64,-104 50,-108 42,-92Z" fill="#a69a8c"/><path d="M54,-14L70,-2H50Z" fill="{RED}"/><g fill="{INK}"><circle cx="-34" cy="-11" r="12"/><circle cx="4" cy="-8" r="9"/><circle cx="34" cy="-8" r="9"/></g>')


def koleje(y):
    return f'<path d="M-10,{y}H910" stroke-width="4"/>'


def parnik(x, y, s=1):
    komin = "".join(f'<path d="M{a},-74L{a + 4},-124H{a + 28}L{a + 26},-74Z" fill="{RED}"/><path d="M{a + 4},-114L{a + 4},-124H{a + 28}L{a + 27},-114Z" fill="{INK}"/>' for a in (-40, 14))
    okenka = "".join(f'<circle cx="{-88 + i * 22}" cy="-46" r="4.5" fill="{BLUE}"/>' for i in range(9))
    return dil(x, y, s, f'{komin}<path d="M-104,-34V-58H104V-34Z" fill="{WHITE}"/><path d="M-76,-58V-76H76V-58Z" fill="{WHITE}"/>{okenka}<path d="M-150,-36H160L136,20H-122C-138,10 -146,-14 -150,-36Z" fill="{INK}"/><path d="M-140,-12H150" stroke="{RED}" stroke-width="6"/>'
               f'<path d="M-108,-58V-140M112,-58V-140M-108,-140L-26,-124M112,-140L42,-124" fill="none"/><path d="M112,-140L138,-133L112,-125Z" fill="{GOLD}"/>')


def vuz(x, y, s=1):
    """Selský vůz se snopy."""
    return dil(x, y, s, f'<path d="M-60,-56C-54,-88 -20,-92 0,-80C24,-94 56,-84 62,-56Z" fill="{GOLD}"/><path d="M-70,-30L-78,-58H78L70,-30Z" fill="{WOOD}"/><path d="M70,-34L118,-30" stroke-width="5"/>{kolo(-42, -20, 18)}{kolo(42, -20, 18)}')


# ---- lidé, zvířata a věci ----
def postava(x, y, s=1, saty=BLUE, klobouk=True, zena=False):
    """Malá postava bez rysů: nikdy ne podoba skutečného člověka."""
    if zena:
        return dil(x, y, s, f'<path d="M-24,0L-10,-52H10L24,0Z" fill="{saty}"/><path d="M-10,-48H10V-28H-10Z" fill="{WHITE}"/><circle cy="-62" r="11" fill="#e8c39e"/><path d="M-13,-58C-15,-80 15,-80 13,-58L8,-68H-8Z" fill="{RED}"/>')
    kl = f'<path d="M-17,-70H17V-66H-17ZM-9,-70V-82H9V-70Z" fill="{INK}"/>' if klobouk else f'<path d="M-11,-64C-11,-78 11,-78 11,-64Z" fill="{DARKWOOD}"/>'
    return dil(x, y, s, f'<path d="M-10,0V-24H-1V0ZM1,0V-24H10V0Z" fill="{INK}"/><path d="M-14,-20L-12,-52H12L14,-20Z" fill="{saty}"/><path d="M-12,-48L-21,-26M12,-48L21,-26" stroke-width="5"/><circle cy="-62" r="10" fill="#e8c39e"/>{kl}')


def krava(x, y, s=1, barva="#a5673f", zrcadlo=False):
    return dil(x, y, s, f'<path d="M-44,0V-30H-34V0ZM-22,0V-30H-12V0ZM24,0V-30H34V0ZM42,0V-30H52V0Z" fill="{barva}"/><path d="M-54,-28C-58,-66 -44,-70 -20,-68H44C60,-68 62,-40 56,-26C20,-18 -30,-18 -54,-28Z" fill="{barva}"/>'
               f'<path d="M58,-60C70,-52 68,-32 72,-20" fill="none" stroke-width="3"/><path d="M-50,-66L-62,-76L-88,-62L-92,-46L-76,-42L-52,-48Z" fill="{barva}"/><path d="M-66,-76C-74,-82 -76,-90 -72,-96M-56,-74C-54,-84 -48,-90 -42,-92" fill="none" stroke-width="4"/><circle cx="-72" cy="-60" r="2.5" fill="{INK}"/>', zrcadlo)


def ovce(x, y, s=1):
    return dil(x, y, s, f'<path d="M-12,0V-14M-2,0V-14M10,0V-14M18,0V-14" stroke-width="4"/><path d="M-20,-14C-32,-22 -22,-40 -10,-36C-2,-46 14,-44 16,-36C32,-38 34,-16 20,-14Z" fill="{WHITE}"/><ellipse cx="-24" cy="-30" rx="9" ry="7" fill="{INK}"/>')


def kniha(x, y, s=1):
    """Otevřená kniha (matrika, gruntovní kniha, kronika)."""
    radky = "".join(f"M-94,{-78 + i * 15}q12,-6 24,0t24,0t24,-2M20,{-80 + i * 15}q12,-6 24,0t24,0t24,2" for i in range(4))
    return dil(x, y, s, f'<path d="M-118,-6L-110,-108C-70,-120 -30,-114 0,-96C30,-114 70,-120 110,-108L118,-6C74,-18 30,-12 0,6C-30,-12 -74,-18 -118,-6Z" fill="{DARKWOOD}"/>'
               f'<path d="M0,-90C-30,-108 -68,-112 -102,-102L-108,-18C-70,-26 -30,-20 0,-4C30,-20 70,-26 108,-18L102,-102C68,-112 30,-108 0,-90ZM0,-90V-4" fill="{PAPER}"/><path d="{radky}" fill="none" stroke-width="1.6"/>')


def kovadlina(x, y, s=1):
    return dil(x, y, s, f'<path d="M-34,0L-28,-50H28L34,0Z" fill="{WOOD}"/><path d="M-30,-16H30" stroke-width="4"/><path d="M-46,-100H54V-84C36,-82 26,-76 22,-68L30,-58V-50H-26V-58L-16,-68C-20,-78 -30,-82 -46,-84C-66,-82 -84,-86 -96,-94C-80,-100 -64,-100 -46,-100Z" fill="{IRON}"/>'
               f'<path d="M-20,-108L-34,-124M4,-108V-128M28,-108L42,-124" stroke="{GOLD}" stroke-width="4"/>')


def kufr(x, y, s=1):
    return dil(x, y, s, f'<path d="M-9,-36V-46H9V-36" fill="none" stroke-width="4"/><path d="M-28,0V-36H28V0Z" fill="{WOOD}"/><path d="M-16,0V-36M16,0V-36" stroke-width="4" stroke="{DARKWOOD}"/>')


DILY = {   # přehled: název, výška podlahy v okně 225 × 180
    "slunce": lambda: slunce(112, 80), "mrak": lambda: mrak(115, 90, 1.3), "dest": lambda: mrak(115, 60, 1, "#a3a8a8") + dest(95, 86),
    "strom": lambda: strom(112, 140), "smrk": lambda: smrk(112, 140, 1.2), "klas": lambda: klas(112, 145, .8), "plot": lambda: plot(48, 130),
    "dum": lambda: dum(112, 140, .9), "chalupa": lambda: chalupa(112, 140), "kostel": lambda: kostel(108, 145, .75), "zamek": lambda: zamek(112, 145, .62),
    "mlyn": lambda: mlyn(74, 130, .44), "kolo": lambda: kolo(112, 90), "tovarna": lambda: tovarna(105, 145, .65), "vlak": lambda: vlak(158, 135, .7, 1),
    "parnik": lambda: parnik(112, 130, .6), "vuz": lambda: vuz(105, 135), "postava": lambda: postava(80, 140) + postava(145, 140, zena=True, saty=GOLD),
    "krava": lambda: krava(118, 135), "ovce": lambda: ovce(112, 125, 1.4), "kniha": lambda: kniha(112, 145, .8), "kovadlina": lambda: kovadlina(120, 145, .85), "kufr": lambda: kufr(112, 130, 1.4),
}


def prehled():
    sl = 6
    okna = "".join(f'<g transform="translate({i % sl * 225},{i // sl * 180})">{f()}<text x="112" y="170" text-anchor="middle" font-family="sans-serif" font-size="14" stroke="none" fill="{INK}">{n}</text></g>'
                   for i, (n, f) in enumerate(DILY.items()))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {sl * 225} {-(-len(DILY) // sl) * 180}"><rect width="100%" height="100%" fill="{PAPER}"/>'
            f'<g stroke="{INK}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round">{okna}</g></svg>')


if __name__ == "__main__":
    if sys.argv[1:2] != ["dily"]:
        sys.exit(__doc__)
    cil = sys.argv[2] if len(sys.argv) > 2 else os.path.join("pracovni", "kresba_dily.svg")
    os.makedirs(os.path.dirname(cil) or ".", exist_ok=True)
    with open(cil, "w", encoding="utf-8", newline="\n") as f:
        f.write(prehled() + "\n")
    print("Uloženo", cil)
