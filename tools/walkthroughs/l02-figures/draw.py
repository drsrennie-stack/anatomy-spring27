"""Draws the L02 cell figures. Run: python3 draw.py, then node ../shot.js. Photo close-ups of the lab model: closeups.py"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from figkit import *
from figkit import G_
from tones import bw

CY, MB, NU, PK = "#FBF3EE", "#C98A78", "#E6D9EA", "#D98F7F"


def mito(x, y, s=1, rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">' + E(0, 0, 52, 26, "#EBC7A5") + P("M-38 -8 L-26 12 L-16 -14 L-4 14 L6 -14 L18 13 L28 -11 L38 6", w=3, st=O) + "</g>"


def rer(x, y, s=1):
    b = ""
    for i in range(3):
        d = f"M-70 {i*26} Q-35 {i*26-16} 0 {i*26} T70 {i*26}"
        b += P(d, w=16) + P(d, w=11, st="#F3DDD6")
        b += "".join(C(-58 + k * 23, i * 26 - 9 - 8 * math.sin(math.pi * (12 + k * 23) / 70), 3.6, K, K, 1) for k in range(6))
    return G_(x, y, s, b)


def golgi(x, y, s=1, rot=0):
    b = ""
    for i in range(4):
        w = 62 - abs(i - 1.3) * 9
        d = f"M{-w} {i*17} Q0 {i*17+20} {w} {i*17}"
        b += P(d, w=13) + P(d, w=8, st="#E3B95A")
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


# 1 three regions --------------------------------------------------------
b = E(760, 450, 520, 390, MB, w=4) + E(760, 450, 504, 374, CY, w=3)
b += E(720, 470, 180, 165, NU, w=4) + E(720, 470, 168, 153, "#F2EAF4", w=2)
b += P("M600 430 q30 -40 60 0 t60 -10 M640 540 q30 30 60 0 t70 10 M770 400 q40 20 60 70 M600 500 q20 20 30 50", w=3, st="#7A5B86") + C(760, 470, 34, "#A98BB3")
b += rer(990, 380, .8) + mito(470, 330, 1, -30) + mito(890, 700, 1, 12) + mito(560, 700, .9, 30) + golgi(1010, 570, .9, -20) + C(480, 560, 22, "#E3B95A") + C(700, 170, 20, "#E3B95A") + C(860, 200, 16, "#CDD6DF")
b += L(110, 210, 288, 300, w=3) + C(288, 300, 7, K) + L(110, 450, 400, 450, w=3) + C(400, 450, 7, K) + L(110, 690, 600, 560, w=3) + C(600, 560, 7, K)
svg("regions", 1400, 900, b)

# 2 plasma membrane -------------------------------------------------------
b = ""
prot = [(620, 780), (960, 1070)]
top, bot = 330, 560
for i in range(31):
    x = 150 + i * 42
    if any(a - 22 < x < z + 22 for a, z in prot):
        continue
    for y, d in ((top, 1), (bot, -1)):
        b += P(f"M{x-7} {y} q-6 {d*28} 0 {d*50} t-2 {d*46} M{x+7} {y} q6 {d*28} 0 {d*50} t2 {d*46}", w=3, st="#8A6A1F") + C(x, y, 18, PK)
# integral protein with a channel, and one without
b += P("M622 300 Q610 270 650 262 Q684 258 686 300 L686 590 Q684 632 650 628 Q612 622 622 590 Q606 445 622 300Z", "#B7C4D3") + P("M778 300 Q790 270 750 262 Q716 258 714 300 L714 590 Q716 632 750 628 Q788 622 778 590 Q794 445 778 300Z", "#B7C4D3")
b += P("M700 190 L700 700", w=4, st=O, x='stroke-dasharray="12 10"') + P("M688 690 L712 690 L700 716Z", O, O)
b += P("M962 330 Q960 250 1015 246 Q1070 250 1068 330 L1068 560 Q1070 640 1015 640 Q960 640 962 560Z", "#B7C4D3")
# carbohydrate chain on the outer face
for x, y in ((1015, 226), (1015, 196), (992, 170), (970, 146), (1038, 170), (1060, 146)):
    b += f'<polygon points="{" ".join(f"{x+15*math.cos(math.radians(a)):.1f},{y+15*math.sin(math.radians(a)):.1f}" for a in range(0, 360, 60))}" fill="#E3B95A" stroke="{K}" stroke-width="2.5"/>'
# peripheral protein on the inner face
b += E(1255, 616, 78, 38, "#9FB59F")
# cholesterol
for x in (339, 1213):
    b += E(x + 0, 402, 13, 30, "#F2D98A", rot=0) + P(f"M{x} 432 q8 14 0 26", w=3)
b += TX(150, 150, "Outside the cell", 28, a="start") + TX(150, 770, "Inside the cell", 28, a="start")
b += P("M112 312 L96 312 L96 578 L112 578", w=3) + L(339, 372, 339, 240, w=3) + L(840, 700, 760, 600, w=3) + L(1255, 654, 1255, 730, w=3) + L(1078, 146, 1190, 146, w=3)
svg("membrane", 1500, 830, b)

# 3 surface specializations ------------------------------------------------
def cellbox(x, w, top_):
    return P(f"M{x} 420 L{x} 780 L{x+w} 780 L{x+w} 420", CY) + E(x + w / 2, 650, 52, 62, NU) + C(x + w / 2 + 8, 655, 14, "#A98BB3") + top_


mv = "M90 420 " + " ".join(f"L{90+i*34} 330 Q{90+i*34+10} 312 {90+i*34+20} 330 L{90+i*34+20} 420 L{90+(i+1)*34} 420" for i in range(10)) + " "
b = cellbox(90, 340, "") + P(mv + "Z", CY)
ci = "".join(P(f"M{620+i*42} 420 C{612+i*42} 340 {650+i*42} 290 {672+i*42} 220", w=11) + P(f"M{620+i*42} 420 C{612+i*42} 340 {650+i*42} 290 {672+i*42} 220", w=6, st="#F3DDD6") for i in range(7))
b += ci + cellbox(590, 320, "") + L(590, 420, 910, 420, w=3)
b += P("M1260 330 C1340 400 1180 470 1262 550 C1340 620 1190 700 1262 790", w=9) + P("M1236 250 L1236 330 Q1260 350 1284 330 L1284 250Z", "#EBC7A5") + E(1260, 200, 52, 72, NU) + P("M1212 178 Q1226 128 1260 128 Q1294 128 1308 178", "#CDD6DF")
b += TX(260, 830, "cell of the small intestine", 24) + TX(750, 830, "cell of the airway", 24) + TX(1260, 840, "sperm cell", 24)
svg("surface", 1450, 870, b)

# 4 nucleoplasm, chromatin, chromosome -------------------------------------
r = random.Random(4)
b = C(430, 430, 330, "#E6D9EA", w=4) + C(430, 430, 306, "#F7F2F8", w=3)
for a in range(15, 360, 45):
    c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))
    b += L(430 + 300 * c, 430 + 300 * s_, 430 + 336 * c, 430 + 336 * s_, "#F7F2F8", 26)
for i in range(9):
    x, y = 430 + r.uniform(-170, 130), 430 + r.uniform(-200, 180)
    d = f"M{x:.0f} {y:.0f}" + "".join(f" q{r.uniform(-50,60):.0f} {r.uniform(-60,60):.0f} {r.uniform(20,60):.0f} {r.uniform(-30,30):.0f}" for _ in range(3))
    b += P(d, w=5, st="#7A5B86")
b += C(330, 560, 62, "#A98BB3") + TX(330, 567, "nucleolus", 22, "#1B1B1D")
b += P("M800 430 L970 430", w=6, st=O) + P("M968 412 L1000 430 L968 448Z", O, O) + TX(900, 380, "coils up tight", 24) + TX(900, 486, "before the cell divides", 22, w=400)
for sx in (-1, 1):
    b += P(f"M{1180+sx*70} 210 Q{1180+sx*24} 330 {1180+sx*20} 430 Q{1180+sx*24} 530 {1180+sx*70} 650", w=64) + P(f"M{1180+sx*70} 210 Q{1180+sx*24} 330 {1180+sx*20} 430 Q{1180+sx*24} 530 {1180+sx*70} 650", w=57, st="#A98BB3")
b += C(1180, 430, 26, "#7A5B86")
b += L(560, 250, 690, 90, w=3) + C(560, 250, 7, K) + L(140, 90, 379, 247, w=3) + C(379, 247, 7, K)
svg("dna", 1450, 870, b)

# 5 cytoskeleton -----------------------------------------------------------
b = ""
for i in range(34):  # two twisted strands of beads
    x = 420 + i * 24
    b += C(x, 150 + 12 * math.sin(i * .7), 12, PK, w=2.2) + C(x, 150 - 12 * math.sin(i * .7), 12, "#F3DDD6", w=2.2)
for k in range(4):  # rope
    d = "M410 " + str(420 + (k - 1.5) * 13) + "".join(f" q28 {(-1)**(j+k)*24} 56 0" for j in range(15))
    b += P(d, w=13) + P(d, w=8, st=["#E3B95A", "#F2D98A", "#D9B45A", "#F6E3A8"][k])
for row in range(5):  # hollow tube
    for i in range(29):
        b += C(424 + i * 28.5 + (7 if row % 2 else 0), 676 + (row - 2) * 26, 14.5, "#B7C4D3" if (i + row) % 2 else "#DCE4EC", w=2.2)
b += E(1256, 676, 30, 68, "#B7C4D3") + E(1256, 676, 16, 46, "#fff")
for y, t in ((150, "thinnest"), (420, "in between"), (676, "widest, hollow")):
    b += TX(130, y + 8, t, 26, a="start")
svg("cyto", 1350, 830, b)

# 6 endomembrane path --------------------------------------------------------
def ves(x, y, r_=24): return C(x, y, r_, "#F3DDD6") + "".join(C(x + a, y + c, 5, O, O, 1) for a, c in ((-8, -6), (7, -8), (0, 7), (-9, 8), (10, 5)))
b = P("M0 90 Q230 120 250 400 Q250 640 0 720", "#F2EAF4", w=4) + TX(90, 420, "nucleus", 26)
b += rer(370, 330, 1.35) + "".join(C(x, y, 5, O, O, 1) for x, y in ((330, 332), (360, 322), (400, 362), (340, 368), (380, 398)))
b += ves(560, 420) + f'<g transform="translate(790,440) rotate(-90) scale(1.5)">{golgi(0,-26)}</g>' + ves(990, 420)
b += P("M1290 40 L1290 330 Q1290 356 1264 360 Q1214 372 1214 420 Q1214 468 1264 480 Q1290 484 1290 510 L1290 800", w=16) + P("M1290 40 L1290 330 Q1290 356 1264 360 Q1214 372 1214 420 Q1214 468 1264 480 Q1290 484 1290 510 L1290 800", w=10, st=PK)
b += "".join(C(x, y, 6, O, O, 1) for x, y in ((1250, 410), (1270, 436), (1310, 400), (1340, 430), (1370, 396), (1388, 440), (1330, 462)))
for a, c in ((492, 526), (596, 664), (882, 954), (1026, 1180)):
    b += L(a, 420, c - 12, 420, O, 5) + P(f"M{c-14} 408 L{c+6} 420 L{c-14} 432Z", O, O, 1)
b += TX(1400, 120, "outside", 24) + TX(1400, 148, "the cell", 24) + TX(700, 110, "Follow one protein from left to right", 28)
svg("path", 1470, 830, b)

# black and white copies for the packet: each part gets its own tone or pattern ----
W_, MID, DK, LT = "#ffffff", "#8E8E90", "#4A4A4C", "#D2D2D4"
RIB = [(f'r="3.6" fill="{K}" stroke="{K}" stroke-width="1"', f'r="4.6" fill="#fff" stroke="{K}" stroke-width="2.4"')]  # ribosomes open, cargo solid
ORGS = {"#F3DDD6": W_, "#EBC7A5": W_, "#E3B95A": MID, "#CDD6DF": "fine"}
bw("regions", {**ORGS, CY: W_, MB: DK, NU: MID, "#F2EAF4": "#E6E6E8", "#7A5B86": K, "#A98BB3": K})
bw("membrane", {PK: MID, "#8A6A1F": K, "#B7C4D3": "hatch", "#9FB59F": "fine", "#E3B95A": W_, "#F2D98A": K})
bw("surface", {CY: W_, NU: LT, "#A98BB3": K, "#F3DDD6": W_, "#EBC7A5": "hatch", "#CDD6DF": DK})
bw("dna", {NU: MID, "#F7F2F8": W_, "#7A5B86": K, "#A98BB3": "#B4B4B6"})
bw("cyto", {PK: DK, "#F3DDD6": W_, "#E3B95A": MID, "#F2D98A": W_, "#D9B45A": DK, "#F6E3A8": LT, "#B7C4D3": MID, "#DCE4EC": W_})
bw("path", {**ORGS, "#F2EAF4": "dots", PK: "#6E6E70"}, RIB, halo=True)
