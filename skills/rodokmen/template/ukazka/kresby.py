"""Kresby k příběhům ukázky, každá v jiném rozvržení. Spuštění z kořene projektu: python3 data/kresby.py (díly: tools/kresba.py)"""
import sys

sys.path.insert(0, "tools")
from kresba import *  # noqa: E402,F403


def hoblik_shora(x, y, uhel):
    return (f'<g transform="translate({x},{y}) rotate({uhel})" stroke-width="4"><path d="M-150,-36H120C150,-36 156,36 120,36H-150Z" fill="{WOOD}"/><path d="M-20,-24H34V24H-20Z" fill="{INK}"/>'
            f'<path d="M-6,-20H50V20H-6Z" fill="{IRON}"/><circle cx="104" r="17" fill="{DARKWOOD}"/><path d="M-126,-13H-66V13H-126Z" fill="{DARKWOOD}"/></g>')


def hoblina(x, y, s=1):
    return dil(x, y, s, f'<path d="M-30,0C-34,-34 14,-40 18,-10C20,12 -12,14 -10,-6C-8,-16 6,-14 4,-6" fill="none" stroke="{INK}" stroke-width="13"/><path d="M-30,0C-34,-34 14,-40 18,-10C20,12 -12,14 -10,-6C-8,-16 6,-14 4,-6" fill="none" stroke="#efd3a0" stroke-width="8"/>')


def pila(x, y, uhel):
    zuby = "".join(f"L{-150 + i * 20},40l10,-14" for i in range(16))
    return f'<g transform="translate({x},{y}) rotate({uhel})" stroke-width="3.4"><path d="M-150,26{zuby}L170,-30L-150,-12Z" fill="#b9c1c4"/><path d="M160,-40H230C250,-30 250,34 224,44H164Z" fill="{DARKWOOD}"/><path d="M184,-14H212V20H188Z" fill="{WOOD}"/></g>'


def dzban(x, y, s=1, barva="#b0673c", pruh=PAPER):
    return velky(x, y, s, f'<path d="M62,-176C140,-176 132,-66 72,-58" fill="none" stroke="{INK}" stroke-width="24"/><path d="M62,-176C140,-176 132,-66 72,-58" fill="none" stroke="{barva}" stroke-width="17"/>'
                 f'<path d="M-52,-218H52C46,-184 92,-150 88,-88C84,-34 60,-12 48,0H-48C-60,-12 -84,-34 -88,-88C-92,-150 -46,-184 -52,-218Z" fill="{barva}"/>'
                 f'<path d="M-86,-104q14,-16 29,0t29,0t29,0t29,0t29,0t26,0" fill="none" stroke="{pruh}" stroke-width="6"/><ellipse cy="-218" rx="52" ry="11" fill="#5d3520"/>')


def hrnec(x, y, s=1, barva="#c98a4a"):
    return velky(x, y, s, f'<path d="M-80,-120H80C96,-60 70,-10 50,0H-50C-70,-10 -96,-60 -80,-120Z" fill="{barva}"/><path d="M-92,-120H92V-104H-92Z" fill="{barva}"/><path d="M-84,-60H84" stroke="{PAPER}" stroke-width="6"/>')


uloz("novakovi.svg", scena("Kovadlina s kladivem, za ní večerní kovárna", hory(206, "#8d7a86"), kopec(228, "#8a7a52"), dum(690, 286, 1.3, sklo=GOLD), strom(850, 282, 1.2, "#5f6f4a"),
     kopec(284, "#75683f", 8), zare(566, 280, 70), postava(566, 316, 1.15, DARKWOOD), stul(316, "#4f3a2e"), velka_kovadlina(240, 340), nebe="podvecer"))
uloz("kucerovi.svg", scena("Mlýn v řezu: kolo ve vodě, mlecí kameny a pytle mouky", kopec(236, "#a5bf8a"), smrk(840, 268, 1.7), smrk(790, 262, 1.2), f'<rect x="-10" y="326" width="930" height="50" fill="{POLE}"/>',
     rez_domu(250, 326, 470, 190, (.5, "#d9c39c", f'<path d="M-8,0V-190M8,0V-190" stroke-width="3"/><path d="M-84,0V-52H84V0Z" fill="{WOOD}"/><ellipse cy="-56" rx="78" ry="16" fill="{STONE}"/><path d="M-70,-62V-86H70V-62Z" fill="{STONE}"/><path d="M-34,-86L-52,-136H52L34,-86Z" fill="{DARKWOOD}"/>'),
              (.5, "#e7d6b4", pytel(-66, 0, .36), pytel(4, 0, .36), postava(76, 0, 1.7, WHITE, False))),
     kolo(150, 232, 96), f'<path d="M-10,300q16,-9 32,0t32,0t32,0t32,0t32,0t32,0t32,0V370H-10Z" fill="{BLUE}"/>', nebe="den", kompozice="rez"))
uloz("simkovi.svg", scena("Truhlářský ponk shora: hoblík, pila a hobliny", deska("#d3a468"), f'<path d="M-10,214L910,150V232L-10,300Z" fill="#efd3a0" stroke-width="4"/><path d="M40,250L860,188M120,268L700,226" fill="none" opacity=".4"/>',
     hoblik_shora(300, 232, -4), pila(560, 84, 6), *(hoblina(*b) for b in ((520, 250, 1), (590, 300, 1.2), (486, 322, .9), (690, 268, .8), (90, 90, 1.1), (180, 130, .8))),
     f'<g transform="translate(800,300) rotate(-28)" stroke-width="4"><path d="M-12,-20H12V110H-12Z" fill="{WOOD}"/><path d="M-50,-52H50V-16H-50Z" fill="{IRON}"/></g>', nebe="stena", kompozice="shora"))
uloz("hrubi.svg", scena("Domy soukeníků, mezi nimi se na šňůrách suší sukno", mrak(450, 48), ulice(300, (170, 126, WHITE, RED), (150, 108, "#e8d3a2", DARKWOOD)), f'<g transform="translate(610,0)">{ulice(300, (150, 112, "#d5dccb", DARKWOOD), (180, 128, WHITE, RED))}</g>',
     f'<rect x="-10" y="298" width="930" height="80" fill="{LOUKA}"/><path d="M320,170V320M580,170V320" stroke-width="6"/><path d="M320,176Q450,192 580,176" fill="none"/>',
     *(f'<path d="M{x},181H{x + 66}V286q-33,-8 -66,0Z" fill="{b}"/>' for x, b in ((340, RED), (417, BLUE), (494, "#6f8a4f"))), ovce(160, 340, 1.4), ovce(226, 346, 1.3), postava(690, 346, 1.4, BLUE), nebe="den", kompozice="pruceli"))
oblouky = "".join(f"M{x},370V300a46,46 0 0 1 92,0V370Z" for x in range(-40, 900, 124))
uloz("dvorakovi.svg", scena("Dlouhý vlak jede po viaduktu nad tkalcovským městem", mrak(200, 60), mrak(640, 44, 1.2), hory(214, "#a4b5b2"), kopec(236, "#b9c48a"), *(dum(x, 330, .62, s) for x, s in ((90, RED), (330, "#a4583f"), (580, RED), (826, "#a4583f"))), kostel(214, 330, .8), strom(700, 330, 1),
     f'<path d="M-10,222H910V370H-10Z{oblouky}" fill="{STONE}" fill-rule="evenodd"/><path d="M-10,222H910V236H-10Z" fill="{IRON}"/>', vlak(770, 222, 1.25, 7), nebe="den", kompozice="krajina"))
uloz("vondrackovi.svg", scena("Police plné džbánů a hrnců", "".join(f'<path d="M{x},-10V370" stroke-width="1.6" opacity=".4"/>' for x in range(90, 900, 120)), f'<path d="M-10,166H910V184H-10ZM-10,340H910V370H-10Z" fill="{DARKWOOD}"/>',
     *(dzban(x, 166, .62, b) for x, b in ((90, "#b0673c"), (420, "#5f7f8a"), (760, "#b0673c"))), *(hrnec(x, 166, s, b) for x, s, b in ((250, .84, "#c98a4a"), (590, .9, "#8a5a34"))),
     *(hrnec(x, 340, s, b) for x, s, b in ((130, .95, "#5f7f8a"), (460, .8, "#b0673c"), (850, .8, "#c98a4a"))), *(dzban(x, 340, .6, b) for x, b in ((290, "#c98a4a"), (640, "#8a5a34"))), nebe="stena", kompozice="detail"))
uloz("pokorni.svg", scena("Vůz se snopy se vrací z pole proti zapadajícímu slunci", slunce(560, 210, 120, "#f6d27a"), kopec(236, "#c98052"), silueta(kopec(290, vlna=14), vuz(600, 292, 1.7), krava(410, 296, 1.35), postava(286, 296, 1.5), postava(776, 300, 1.4, zena=True), strom(90, 300, 2), klas(860, 340, 1.1), klas(886, 344, .9), barva="#3a2430"),
     nebe="podvecer", kompozice="silueta"))
uloz("kralovi.svg", scena("Rodina rolníků stojí po pás ve zralém obilí", mrak(150, 60), slunce(760, 70, 34), kopec(220, "#a9c07a"), chalupa(110, 262, .9), postava(330, 352, 3.1, BLUE), postava(470, 352, 2.9, RED, zena=True).replace(f'fill="{RED}"/></g>', 'fill="#6f8a4f"/></g>'), postava(590, 352, 2.2, "#6f8a4f", False), postava(680, 352, 1.8, GOLD, zena=True),
     kopec(292, "#dcbc62", 6), *(klas(x, 404, 1) for x in range(10, 900, 40)), nebe="den", kompozice="lide"))
