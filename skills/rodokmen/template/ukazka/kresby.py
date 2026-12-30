"""Kresby k příběhům ukázky. Spuštění z kořene projektu: python3 data/kresby.py (díly: tools/kresba.py)"""
import sys

sys.path.insert(0, "tools")
from kresba import *  # noqa: E402,F403

uloz("novakovi.svg", scena("Kovadlina před kovárnou a vlak v pozadí", slunce(470, 74), mrak(640, 62), mrak(80, 58, .8), kopec(196), vlak(770, 214, .62),
     kopec(236, POLE), dum(400, 292, 1.15), strom(560, 286, 1.1), plot(620, 300, 9), cesta(420, 292, 330), kovadlina(160, 326, 1.25)))
uloz("pokorni.svg", scena("Statek, kráva na louce a vůz se snopy", slunce(110, 70), mrak(300, 60), kopec(186), kostel(730, 212, .62), kopec(232, POLE), dum(250, 284, 1.2), strom(410, 280, 1.2),
     vuz(560, 316, 1.1), krava(770, 322, .95)))
uloz("dvorakovi.svg", scena("Vlak u města a tkalcovská chalupa", slunce(130, 66), mrak(420, 56), hory(214), kopec(214), tovarna(770, 246, .85), kopec(246, POLE), chalupa(150, 296, 1.15), smrk(270, 292, 1.1),
     koleje(326), vlak(690, 326, 1, 3)))
uloz("simkovi.svg", scena("Dům truhláře za plotem", slunce(760, 72), mrak(170, 60, 1.1), kopec(200), kopec(244, POLE), strom(170, 290, 1.4), dum(420, 296, 1.35, GOLD), plot(540, 304, 13), postava(640, 336, 1.1), cesta(440, 296, 420)))
uloz("kralovi.svg", scena("Zralé klasy a chalupa na kraji pole", slunce(620, 70), mrak(360, 58), kopec(206), chalupa(690, 262, 1.05), strom(810, 262, 1.1), kopec(262, "#d9bd6a"), klas(110, 346, 1.3), klas(180, 352, 1.5), klas(250, 344, 1.2)))
uloz("hrubi.svg", scena("Ovce na pastvě pod městečkem", slunce(110, 72), mrak(560, 58), kopec(196), kostel(700, 232, .8), dum(560, 238, .7), dum(812, 240, .66, GOLD), kopec(246, POLE), strom(120, 296, 1.2),
     ovce(260, 322, 1.4), ovce(350, 306, 1.2), ovce(440, 330, 1.5)))
uloz("kucerovi.svg", scena("Mlýn u řeky", slunce(110, 66), mrak(700, 58), kopec(194), kopec(240, POLE), mlyn(370, 282, 1.05), strom(760, 270, 1.3), voda(296)))
uloz("vondrackovi.svg", scena("Chalupa hrnčíře pod kopcem", slunce(790, 70), mrak(120, 60), hory(230), kopec(222), kopec(256, POLE), chalupa(330, 306, 1.3, RED), strom(520, 300, 1.2), cesta(380, 306, 520), vuz(700, 330, 1)))
