"""Photos of the lab cell model with numbered arrows, for the L02 packet and walkthrough. Run: python3 closeups.py"""
import os
import sys
import cv2

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from photokit import *

ROOT = os.path.join(HERE, "../../../")
Pic.OUT = ROOT + "img/walk/l02/"
im = cv2.imread(ROOT + "img/m1-cell-model.jpg")
OLD = [(257, 146, 658, 146), (325, 227, 590, 227), (407, 300, 538, 300), (391, 387, 523, 387), (149, 479, 515, 473), (422, 561, 731, 561), (428, 634, 795, 629), (297, 773, 515, 768),
       (1389, 238, 906, 242), (1488, 310, 1004, 314), (1445, 387, 1044, 387), (1418, 617, 944, 617), (1470, 692, 997, 692)]
cell = paint_out(im, line_mask(im, OLD, 7))

p = Pic("nuc", cell, (640, 470, 1240, 800), "Close-up of the nucleus on the lab cell model with three numbered arrows", up=3)
p.arrow(12, (680, 545), (806, 560), k=.7), p.arrow(13, (1205, 745), (976, 713), k=.7), p.arrow(14, (1205, 560), (955, 600), k=.7)
p.save()
# packet pictures hold every number for the stop; the screen splits the first one in two
A = {18: ((340, 640), (724, 575)), 19: ((340, 215), (640, 240)), 20: ((1500, 160), (925, 238)), 21: ((1500, 270), (1012, 316)),
     22: ((340, 325), (548, 300)), 23: ((340, 105), (655, 160)), 24: ((340, 440), (524, 395))}
alt = "Lab cell model with numbered arrows at the organelles"
p = Pic("mem", cell, (250, 0, 1590, 945), alt)
for n, (a, b) in A.items():
    p.arrow(n, a, b, k=1.3)
p.save()
PACKET = dict(Pic.MARKS)
for key, ns in (("mem-a", (18, 19, 20, 21)), ("mem-b", (22, 23, 24))):
    p = Pic(key, cell, (250, 0, 1590, 840), alt)
    for n in ns:
        p.arrow(n, *A[n], k=1.2)
    p.save()
p = Pic("nonmem", cell, (250, 150, 1590, 790), "Lab cell model with numbered arrows at the ribosomes, centrosome and cytosol")
p.arrow(25, (340, 660), (706, 660), k=1.2), p.arrow(26, (1500, 330), (1050, 395), k=1.2), p.arrow(27, (340, 420), (512, 470), k=1.2)
p.save()
SCREEN = {n: m for n, m in Pic.MARKS.items() if m["img"] in ("mem-a", "mem-b")}
images = {k: v for k, v in Pic.IMAGES.items()}
with open(os.path.join(HERE, "../l02_closeups.py"), "w") as f:
    f.write('"""Made by l02-figures/closeups.py. Model photos, packet number positions and on-screen close-ups."""\n')
    f.write("IMAGES = " + pprint.pformat({k: v for k, v in images.items() if k not in ("mem-a", "mem-b")}, width=160) + "\n")
    f.write("MARKS = " + pprint.pformat({**{n: m for n, m in Pic.MARKS.items() if n not in SCREEN}, **{n: PACKET[n] for n in SCREEN}}, width=160) + "\n")
    f.write("WALK_IMAGES = " + pprint.pformat({k: images[k] for k in ("mem-a", "mem-b")}, width=160) + "\nWALK_MARKS = " + pprint.pformat(SCREEN, width=160) + "\n")
