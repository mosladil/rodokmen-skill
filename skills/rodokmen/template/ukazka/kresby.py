"""Kresby k příběhům ukázky. Spuštění z kořene projektu: python3 data/kresby.py (díly: tools/kresba.py)"""
import sys

sys.path.insert(0, "tools")
from kresba import *  # noqa: E402,F403


def hoblik(x, y, s=1):
    return velky(x, y, s, f'<path d="M-150,0V-62H-96L-70,-84H60L150,-52V0Z" fill="{WOOD}"/><path d="M-20,-84L22,-176L46,-166L14,-84Z" fill="{IRON}"/>'
                 f'<path d="M-112,-62C-134,-112 -112,-144 -84,-138C-66,-134 -78,-104 -66,-84" fill="{DARKWOOD}"/><circle cx="104" cy="-84" r="20" fill="{DARKWOOD}"/>'
                 f'<path d="M20,-90C54,-128 92,-116 84,-92C78,-76 56,-86 66,-98" fill="none" stroke="{GOLD}" stroke-width="7"/>')


def dzban(x, y, s=1):
    return velky(x, y, s, f'<path d="M62,-176C140,-176 132,-66 72,-58" fill="none" stroke="{INK}" stroke-width="24"/><path d="M62,-176C140,-176 132,-66 72,-58" fill="none" stroke="#b0673c" stroke-width="17"/>'
                 f'<path d="M-52,-218H52C46,-184 92,-150 88,-88C84,-34 60,-12 48,0H-48C-60,-12 -84,-34 -88,-88C-92,-150 -46,-184 -52,-218Z" fill="#b0673c"/>'
                 f'<path d="M-86,-104q14,-16 29,0t29,0t29,0t29,0t29,0t26,0" fill="none" stroke="{PAPER}" stroke-width="6"/><ellipse cy="-218" rx="52" ry="11" fill="#7d4526"/>')


uloz("novakovi.svg", scena("Kovadlina s kladivem, za ní večerní kovárna", hory(206, "#8d7a86"), kopec(228, "#8a7a52"), dum(690, 286, 1.3, sklo=GOLD), strom(850, 282, 1.2, "#5f6f4a"),
     kopec(284, "#75683f", 8), zare(566, 280, 70), postava(566, 316, 1.15, DARKWOOD), stul(316, "#4f3a2e"), velka_kovadlina(240, 340), nebe="#e9b58a"))
uloz("pokorni.svg", scena("Klobouk sedláka na kládě, za ním vůz se snopy a robota", slunce(500, 64, 28), kopec(200, "#d8c274"), kostel(840, 226, .7), kopec(240, "#cdb05c"), krava(560, 300, 1.05),
     vuz(710, 304, 1.1), postava(836, 306, 1.05, RED), stul(308, "#8a6238"), velky_klobouk(240, 334, 1.1, "#4a3626", GOLD, 84), nebe="#f5e7b8"))
uloz("dvorakovi.svg", scena("Kufr na nástupišti, za ním vlak a tkalcovské město", mrak(520, 54), hory(200, "#a4b5b2"), kopec(222, "#b9c48a"), tovarna(800, 246, .8), kopec(250, "#9db06c"), koleje(290), vlak(760, 290, .95, 3),
     stul(312, "#9a8f84"), kufr(240, 338, 3.3), nebe="#cfe0e4"))
uloz("simkovi.svg", scena("Hoblík na ponku, za oknem truhlářský dům", za_oknem(500, 34, 320, 206, slunce(560, 80, 24), kopec(180), strom(560, 226, 1), dum(700, 232, .9), kopec(226, POLE, 8), nebe="#cfe3ea"),
     stul(284, WOOD), hoblik(240, 334, 1.15), nebe="#d9b98c"))
uloz("kralovi.svg", scena("Zralé klasy zblízka, za nimi pole a chalupa", slunce(480, 66, 30), kopec(204, "#a9c07a"), chalupa(720, 254, 1.1), strom(850, 256, 1.2), kopec(258, "#dcbc62"), krava(560, 292, .9, zrcadlo=True), postava(634, 296, 1.05),
     kopec(316, "#c9a24a", 8), klas(150, 356, 2.2), klas(240, 360, 2.6), klas(330, 356, 2.1), nebe="#d8ebea"))
uloz("hrubi.svg", scena("Ovce zblízka, za ní soukenické městečko", mrak(480, 58), kopec(196, "#9fbf7c"), kostel(700, 236, .9), dum(570, 240, .72), dum(822, 242, .7, GOLD), kopec(246, "#8fb06a"), ovce(560, 300, 1.1), ovce(650, 306, 1.2), postava(740, 308, 1.1, RED),
     kopec(318, "#7a9a56", 8), velka_ovce(240, 344), nebe="#e6ecc8"))
uloz("kucerovi.svg", scena("Mlýnské kolo ve vodě, za ním mlýn", mrak(760, 56), kopec(190, "#a5bf8a"), smrk(530, 236, 1.2), mlyn(690, 270, .95), kopec(264, POLE, 8), velke_kolo(240, 190), voda(292), nebe="#c5dfe2"))
uloz("vondrackovi.svg", scena("Hliněný džbán, za ním poutní kopec a trh s hrnci", slunce(840, 60, 26), hory(210, "#b3a08e"), kopec(196, "#a8b06e", 60), kostel(660, 196, .8), kopec(256, "#b99a68"), vuz(560, 306, 1), postava(664, 304, 1.05, BLUE),
     postava(706, 306, 1.05, RED, zena=True), postava(790, 304, 1), stul(312, "#8a5a3c"), dzban(240, 340, 1.12), nebe="#f2d3b8"))
