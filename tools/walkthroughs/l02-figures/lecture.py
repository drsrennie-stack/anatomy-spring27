"""Draws the lecture-note figures for the cell (material students know for lecture and do not identify in lab).
Run: python3 lecture.py, then node ../shot.js"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from figkit import *

PK, TAIL, BL, GR, YL, CY, NU = "#D98F7F", "#8A6A1F", "#B7C4D3", "#9FB59F", "#E3B95A", "#FBF3EE", "#E6D9EA"


def t(x, y, s, z=24, a="middle", w=700):
    return "".join(TX(x, y + i * z * 1.2, p, z, a=a, w=w) for i, p in enumerate(s.split("|")))


def lipid(x, y, d=1, s=1, bent=False):
    """One phospholipid, head at (x, y), tails pointing down (d=1) or up (d=-1)."""
    v = lambda *a: " ".join(f"{p*s:.1f} {q*s*d:.1f}" for p, q in zip(a[::2], a[1::2]))
    right = f"M{x+7*s} {y} q{v(6,28,0,50)} l{v(16,40)}" if bent else f"M{x+7*s} {y} q{v(6,28,0,50)} l{v(2,46)}"
    return P(f"M{x-7*s} {y} q{v(-6,28,0,50)} l{v(-2,46)} {right}", w=3, st=TAIL) + C(x, y, 17 * s, PK, w=2.5)


def sheet(x0, x1, y, gaps=(), s=.7, h=150):
    """A strip of bilayer; y is the top row of heads."""
    n = int((x1 - x0) / (42 * s))
    b = ""
    for i in range(n + 1):
        x = x0 + i * (x1 - x0) / n
        if not any(a - 6 < x < z + 6 for a, z in gaps):
            b += lipid(x, y, 1, s) + lipid(x, y + h, -1, s)
    return b


def arrow(x1, y1, x2, y2, st=O, w=5, dash=""):
    a = math.atan2(y2 - y1, x2 - x1)
    c, n = math.cos(a), math.sin(a)
    return (L(x1, y1, x2 - 14 * c, y2 - 14 * n, st, w, f'stroke-dasharray="{dash}"' if dash else "")
            + P(f"M{x2:.1f} {y2:.1f}L{x2-22*c+11*n:.1f} {y2-22*n-11*c:.1f}L{x2-22*c-11*n:.1f} {y2-22*n+11*c:.1f}Z", st, st, 1))


def pore(x, y, h=150, w=34, fill=BL):
    """Channel protein with an open middle."""
    return "".join(P(f"M{x+k*8} {y-34} Q{x+k*(w+8)} {y-44} {x+k*(w+4)} {y} L{x+k*(w+4)} {y+h} Q{x+k*(w+8)} {y+h+44} {x+k*8} {y+h+34}Z", fill) for k in (-1, 1))


def rod(x, y, h=150, w=30, fill=BL, cup=False):
    """Protein that spans the membrane; cup = a notch on the outside for a ligand."""
    top = f"L{x-w} {y-44} L{x} {y-16} L{x+w} {y-44}" if cup else f"Q{x-w} {y-46} {x} {y-46} Q{x+w} {y-46} {x+w} {y-10}"
    return P(f"M{x-w} {y+h+10} {top if cup else f'L{x-w} {y-10} ' + top} L{x+w} {y+h+10} Q{x+w} {y+h+44} {x} {y+h+44} Q{x-w} {y+h+44} {x-w} {y+h+10}Z", fill)


def ligand(x, y, s=1):
    return P(f"M{x-24*s} {y-14*s} L{x+24*s} {y-14*s} L{x} {y+16*s}Z", O, K, 2.5)


def curly(x, y0, y1, k=1):
    return P(f"M{x} {y0} h{12*k} V{y1} h{-12*k}", w=3)


# 1 one phospholipid; saturated and unsaturated tails -----------------------------
b = ""
x = 330
b += P(f"M{x-34} 330 C{x-44} 430 {x-34} 520 {x-38} 690", w=12, st=TAIL) + P(f"M{x+34} 330 C{x+44} 430 {x+34} 470 {x+36} 510 L{x+92} 680", w=12, st=TAIL)
b += P(f"M{x-58} 262 H{x+58} V318 H{x-58}Z", YL) + C(x, 170, 74, PK) + TX(x, 178, "P", 46) + L(x, 244, x, 262, w=6)
b += t(480, 178, "Phosphate head", 27, "start") + L(410, 170, 468, 170, w=3)
b += t(480, 298, "Glycerol", 27, "start") + L(394, 290, 468, 290, w=3)
b += t(480, 510, "Two fatty acid tails", 27, "start") + L(384, 500, 468, 500, w=3)
b += curly(236, 96, 246, -1) + t(210, 168, "hydro-|philic", 26, "end") + curly(236, 340, 696, -1) + t(210, 510, "hydro-|phobic", 26, "end")
b += L(800, 90, 800, 720, "#C9C9CC", 2)
b += t(1130, 110, "Straight tails pack close", 27)
for i in range(9):
    b += lipid(960 + i * 42, 170, 1, 1.05)
b += t(1130, 395, "Bent tails keep neighbors apart", 27)
for i in range(6):
    b += lipid(935 + i * 78, 460, 1, 1.05, bent=True)
for k in (1, 3):
    q = 935 + k * 78 + 48
    b += E(q, 505, 11, 28, "#F2D98A") + P(f"M{q} 533 q7 14 0 28", w=3)
q = 935 + 3 * 78 + 48
b += L(q, 566, q, 640, w=3) + t(q, 668, "cholesterol", 25)
svg("lipid", 1500, 760, b)

# 2 what crosses --------------------------------------------------------------------
y = 270
b = sheet(60, 1440, y, [(640, 720), (900, 990)])
b += t(70, 60, "Outside the cell", 24, "start") + t(70, 700, "Inside the cell", 24, "start")
for x, s in ((190, "Oxygen,|carbon dioxide"), (430, "Steroid|hormone"), (680, "Sodium ion"), (945, "Glucose"), (1250, "Bacterium")):
    b += t(x, 110, s, 26)
for q in (170, 210):
    b += "".join(C(q + a, 190, 9, "#fff" if q == 170 else "#CDD6DF", w=2.5) for a in (-8, 8))
b += arrow(190, 212, 190, 560) + arrow(430, 212, 430, 560)
b += "".join(f'<polygon points="{" ".join(f"{430+dx+15*math.cos(math.radians(a)):.1f},{188+15*math.sin(math.radians(a)):.1f}" for a in range(30, 390, 60))}" fill="{YL}" stroke="{K}" stroke-width="2.5"/>' for dx in (-26, 0, 26))
b += pore(680, y) + C(680, 172, 21, PK) + TX(680, 180, "+", 28) + arrow(680, 200, 680, 560)
b += P(f"M902 {y-34} Q890 {y-44} 896 {y+60} Q892 {y+150} 910 {y+190} Q945 {y+206} 980 {y+190} Q998 {y+150} 994 {y+60} Q1000 {y-44} 988 {y-34} L962 {y+30} L928 {y+30}Z", BL)
b += f'<polygon points="{" ".join(f"{945+22*math.cos(math.radians(a)):.1f},{y-6+22*math.sin(math.radians(a)):.1f}" for a in range(0, 360, 60))}" fill="{YL}" stroke="{K}" stroke-width="2.5"/>' + arrow(945, y + 212, 945, 560)
b += f'<rect x="1165" y="166" width="170" height="56" rx="28" fill="{GR}" stroke="{K}" stroke-width="3"/>' + L(1225, 505, 1275, 555, O, 9) + L(1275, 505, 1225, 555, O, 9)
for x, s in ((190, "passes through"), (430, "passes through"), (680, "uses a channel"), (945, "uses a carrier"), (1250, "cannot cross;|needs a vesicle")):
    b += t(x, 610, s, 25, w=600)
svg("crossing", 1500, 730, b)

# 3 six jobs of integral proteins ------------------------------------------------------
b = ""
names = ("Channel", "Carrier", "Receptor", "Cell adhesion", "Identity marker", "Enzyme")
for k, name in enumerate(names):
    X, Y = 30 + (k % 3) * 490, 20 + (k // 3) * 420
    b += f'<rect x="{X}" y="{Y}" width="460" height="400" fill="#fff" stroke="#C9C9CC" stroke-width="2"/>' + TX(X + 230, Y + 40, name, 28)
    m, y = X + 230, Y + 170
    if k == 3:  # two cells joined
        for q in (Y + 78, Y + 282):
            b += "".join(lipid(X + 34 + i * 23.1, q, 1, .5) + lipid(X + 34 + i * 23.1, q + 100, -1, .5) for i in range(18) if i not in (8, 9))
        b += P(f"M{m-12} {Y+66} L{m-12} {Y+232} L{m+12} {Y+232} L{m+12} {Y+66}Z", BL) + P(f"M{m-12} {Y+232} L{m-12} {Y+384} L{m+12} {Y+384} L{m+12} {Y+232}Z", GR)
        b += t(X + 60, Y + 216, "cell 1", 21, "start", 600) + t(X + 60, Y + 258, "cell 2", 21, "start", 600)
        continue
    b += sheet(X + 34, X + 426, y, [(m - 42, m + 42)], .6, 126)
    if k == 0:
        b += pore(m, y, 126) + arrow(m, y - 72, m, y + 200) + C(m, y - 84, 12, PK)
    if k == 1:
        b += P(f"M{m-44} {y-30} Q{m-52} {y+60} {m-34} {y+158} Q{m} {y+174} {m+34} {y+158} Q{m+52} {y+60} {m+44} {y-30} L{m+18} {y+40} L{m-18} {y+40}Z", BL) + C(m, y + 14, 15, YL) + arrow(m, y + 172, m, y + 212) + arrow(m, y - 76, m, y - 8)
    if k == 2:
        b += rod(m, y, 126, cup=True) + ligand(m, y - 36, 1.1) + arrow(m, y + 174, m, y + 214)
        b += t(m + 60, y - 50, "signal", 21, "start", 600) + t(m + 60, y + 196, "message", 21, "start", 600)
    if k == 4:
        b += rod(m, y, 126) + P(f"M{m-34} {y-92} H{m+34} V{y-46} H{m-34}Z", YL) + TX(m, y - 60, "ID", 27)
    if k == 5:
        b += rod(m, y, 126) + C(m - 84, y - 62, 13, YL) + C(m - 62, y - 62, 13, YL) + arrow(m - 40, y - 66, m + 42, y - 66) + C(m + 68, y - 62, 13, YL) + C(m + 106, y - 62, 13, YL)
svg("integral", 1500, 850, b)

# 4 peripheral proteins ------------------------------------------------------------------
y = 190
b = sheet(50, 1450, y, [(300, 360), (770, 830)])
b += t(60, 60, "Outside the cell", 24, "start") + t(60, 700, "Inside the cell", 24, "start")
b += rod(330, y) + rod(800, y, cup=True) + ligand(800, y - 36, 1.1)
# spectrin mesh
for i in range(7):
    b += P(f"M{70+i*72} 470 l36 -34 l36 34 l-36 34Z", w=6, st="#6E8A6E")
b += E(330, 400, 52, 24, GR) + L(190, 508, 190, 566, w=3) + t(190, 598, "1. Support|spectrin mesh", 25)
b += L(384, 400, 450, 400, w=3) + t(460, 394, "2. Anchor|ankyrin", 25, "start")
b += E(800, 412, 56, 28, GR) + TX(800, 421, "G", 26) + arrow(862, 416, 950, 450) + t(800, 560, "3. Signal relay|G protein", 25) + L(800, 442, 800, 530, w=3)
b += E(1230, y - 34, 66, 30, GR) + t(1230, 60, "4. Enzyme|acetylcholinesterase", 25) + C(1100, y - 40, 11, YL) + C(1119, y - 40, 11, YL) + arrow(1134, y - 40, 1160, y - 40, w=4) + arrow(1300, y - 40, 1326, y - 40, w=4) + C(1345, y - 40, 11, YL) + C(1384, y - 40, 11, YL)
svg("peripheral", 1500, 730, b)

# 5 signaling -----------------------------------------------------------------------------
y = 250
b = sheet(50, 1450, y, [(390, 450), (900, 960)])
b += t(1440, 60, "Outside the cell", 24, "end") + t(1440, 760, "Inside the cell", 24, "end")
b += ligand(210, 110, 1.3) + arrow(256, 122, 384, 196) + t(210, 60, "1. Signal", 28)
b += rod(420, y, cup=True) + ligand(420, y - 36, 1.1) + t(480, 170, "2. Receptor", 28, "start")
b += E(560, 480, 60, 30, GR) + TX(560, 490, "G", 27) + arrow(446, 452, 500, 472) + t(560, 560, "3. Relay", 28)
b += arrow(624, 472, 890, 440, dash="12 9") + P("M902 400 L902 250 Q902 214 930 214 Q958 214 958 250 L958 400 Q958 452 930 452 Q902 452 902 400Z", BL) + t(990, 170, "enzyme turned on", 23, "start", 600)
for i, (dx, dy) in enumerate(((-60, 520), (-20, 560), (30, 525), (70, 565), (5, 605), (-50, 610), (60, 615))):
    b += C(930 + dx, dy, 13, YL, w=2.5)
b += t(930, 672, "4. Second messengers", 28) + arrow(1024, 566, 1130, 566)
b += f'<rect x="1146" y="500" width="300" height="136" rx="12" fill="{CY}" stroke="{K}" stroke-width="3"/>' + t(1296, 546, "5. Response", 28) + t(1296, 582, "open a channel, release a|product, or turn on a gene", 20, w=600)
svg("signal", 1500, 790, b)

# 6 how far a signal travels -----------------------------------------------------------------
def cell(x, y, r=46, fill=CY): return C(x, y, r, fill) + C(x, y, r * .36, NU, w=2.5)
def dots(ps): return "".join(C(x, y, 7, O, O, 1) for x, y in ps)
b = ""
for k, (name, how) in enumerate((("Direct contact", "cells touch"), ("Autocrine", "acts on itself"), ("Paracrine", "acts on neighbors"), ("Synaptic", "crosses a tiny gap"), ("Endocrine", "travels in blood"))):
    X = 16 + k * 296
    m = X + 142
    b += f'<rect x="{X}" y="16" width="284" height="420" fill="#fff" stroke="#C9C9CC" stroke-width="2"/>' + TX(m, 58, name, 27) + TX(m, 412, how, 23, w=600)
    if k == 0:
        b += cell(m - 58, 220, 58) + cell(m + 58, 220, 58) + "".join(f'<rect x="{m-15}" y="{v}" width="30" height="9" fill="{BL}" stroke="{K}" stroke-width="2"/>' for v in (200, 216, 232)) + arrow(m - 40, 158, m + 44, 158)
    if k == 1:
        b += cell(m, 260, 62) + P(f"M{m+30} 200 C{m+70} 110 {m-70} 110 {m-32} 184", w=5, st=O) + P(f"M{m-30} 204 L{m-46} 182 L{m-22} 180Z", O, O, 1) + dots([(m + 18, 118), (m - 2, 108), (m - 20, 118)])
    if k == 2:
        b += cell(m - 72, 220, 50) + cell(m + 84, 140, 38) + cell(m + 90, 232, 38) + cell(m + 76, 324, 38) + dots([(m - 6, 196), (m + 14, 176), (m + 6, 222), (m + 30, 232), (m, 252), (m + 22, 280), (m + 36, 200)])
    if k == 3:
        b += P(f"M{m-126} 212 H{m-50} Q{m-14} 164 {m-14} 164 V276 Q{m-14} 276 {m-50} 228 H{m-126}Z", CY) + P(f"M{m+22} 140 H{m+118} V300 H{m+22} Q{m+36} 220 {m+22} 140Z", PK) + dots([(m + 6, 190), (m + 4, 220), (m + 8, 250), (m - 30, 212), (m - 30, 232)])
        b += t(m - 84, 150, "nerve|cell", 20, w=600) + t(m + 72, 336, "muscle", 20, w=600)
    if k == 4:
        b += cell(m - 82, 130, 42) + P(f"M{X+6} 214 H{X+278} M{X+6} 278 H{X+278}", w=5, st=O) + f'<rect x="{X+4}" y="217" width="276" height="58" fill="#F6E3DF"/>' + dots([(m - 74, 190), (m - 60, 240), (m - 20, 252), (m + 24, 238), (m + 66, 254), (m + 82, 296)]) + cell(m + 84, 344, 34) + arrow(m - 30, 200, m + 44, 200) + t(X + 16, 304, "blood vessel", 20, "start", 600)
svg("distance", 1500, 452, b)

# 7 mitochondrion and Golgi faces ----------------------------------------------------------------
b = E(330, 270, 260, 150, "#EBC7A5", w=5)
inner = "M110 270 C110 180 170 150 200 152 L206 300 Q216 320 226 300 L232 144 L282 138 L288 330 Q298 350 308 330 L314 134 L364 136 L370 300 Q380 320 390 300 L396 144 L440 152 C510 170 552 220 552 270 C552 330 500 380 440 390 L434 262 Q424 244 414 262 L408 400 L348 406 L342 370 Q332 354 322 370 L316 406 L262 402 L256 350 Q246 332 236 350 L230 396 C160 380 110 330 110 270Z"
b += P(inner, "#F8E8D8", O, 5)
for sx, sy, lx, ly, s, a in ((120, 180, 90, 90, "outer membrane", "middle"), (590, 262, 640, 200, "", "start"), (382, 306, 420, 480, "cristae (folds of the inner membrane)", "middle"), (490, 280, 640, 330, "", "start"), (570, 262, 640, 220, "", "start")):
    if s:
        b += L(sx, sy, lx, ly + (12 if ly < 200 else -28), w=3) + C(sx, sy, 6, K) + t(lx + (40 if ly < 200 else 0), ly, s, 25, a)
b += L(571, 262, 640, 200, w=3) + C(571, 262, 6, K) + t(650, 196, "intermembrane|space", 25, "start") + L(480, 300, 640, 352, w=3) + C(480, 300, 6, K) + t(650, 360, "matrix", 25, "start")
b += L(850, 60, 850, 520, "#C9C9CC", 2)
for i in range(5):
    w = 150 - abs(i - 2) * 18
    d = f"M{1150-w} {200+i*36} Q1150 {200+i*36+40} {1150+w} {200+i*36}"
    b += P(d, w=26) + P(d, w=19, st=YL)
b += C(1070, 150, 16, "#F3DDD6") + C(1150, 140, 16, "#F3DDD6") + C(1230, 150, 16, "#F3DDD6") + arrow(1150, 166, 1150, 206, w=4)
b += C(1070, 440, 16, "#F3DDD6") + C(1150, 456, 16, "#F3DDD6") + C(1230, 440, 16, "#F3DDD6") + arrow(1150, 396, 1150, 434, w=4)
b += t(1150, 90, "cis face: receives, facing the ER", 25) + t(1150, 516, "trans face: ships, facing the membrane", 25)
svg("inside", 1500, 560, b)

# 8 endocytosis --------------------------------------------------------------------------------------
b = ""
def edge(d): return P(d, w=16) + P(d, w=10, st=PK)
for k, name in enumerate(("Phagocytosis", "Pinocytosis", "Receptor-mediated endocytosis")):
    X = 20 + k * 494
    m = X + 235
    b += f'<rect x="{X}" y="16" width="472" height="480" fill="#fff" stroke="#C9C9CC" stroke-width="2"/>' + TX(m, 60, name, 28)
    if k == 0:
        b += edge(f"M{X+14} 250 H{m-130} C{m-110} 250 {m-120} 120 {m-84} 112 C{m-54} 108 {m-70} 200 {m-66} 236 C{m-60} 290 {m+60} 290 {m+66} 236 C{m+70} 200 {m+54} 108 {m+84} 112 C{m+120} 120 {m+110} 250 {m+130} 250 H{X+458}")
        b += f'<rect x="{m-46}" y="164" width="92" height="50" rx="25" fill="{GR}" stroke="{K}" stroke-width="3"/>' + arrow(m, 296, m, 336) + C(m, 390, 50, "#fff", PK, 8) + f'<rect x="{m-32}" y="372" width="64" height="36" rx="18" fill="{GR}" stroke="{K}" stroke-width="3"/>' + t(m, 476, "large solids, such as bacteria", 23, w=600)
    if k == 1:
        b += edge(f"M{X+14} 190 H{m-40} C{m-12} 190 {m-34} 236 {m-26} 252 Q{m} 280 {m+26} 252 C{m+34} 236 {m+12} 190 {m+40} 190 H{X+458}")
        b += "".join(C(m + a, c, 5, "#7F9BB5", "#7F9BB5", 1) for a, c in ((-90, 130), (-50, 150), (-20, 120), (10, 150), (40, 118), (80, 146), (0, 220), (-8, 244), (10, 246), (-120, 156), (120, 120))) + arrow(m, 280, m, 330) + C(m, 368, 26, "#fff", PK, 7) + "".join(C(m + a, 368 + c, 5, "#7F9BB5", "#7F9BB5", 1) for a, c in ((-8, -6), (8, -2), (-2, 9))) + t(m, 476, "small droplets of fluid", 23, w=600)
    if k == 2:
        b += edge(f"M{X+14} 190 H{m-90} C{m-60} 190 {m-76} 240 {m-56} 262 Q{m} 306 {m+56} 262 C{m+76} 240 {m+60} 190 {m+90} 190 H{X+458}")
        for a, c, rot in ((-46, 236, 50), (0, 262, 0), (46, 236, -50)):
            b += f'<g transform="translate({m+a},{c}) rotate({rot})">' + P("M0 18 V0 M0 0 L-13 -14 M0 0 L13 -14", w=6, st="#5E7590") + C(0, -20, 11, YL, w=2.5) + "</g>"
        b += C(m - 60, 130, 11, YL, w=2.5) + C(m + 50, 124, 11, YL, w=2.5) + arrow(m, 306, m, 340) + C(m, 390, 40, "#fff", PK, 7) + "".join(C(m + a, 390 + c, 10, YL, w=2.5) for a, c in ((-14, -8), (14, -8), (0, 14)))
        b += t(m + 92, 256, "receptor", 21, "start", 600) + t(m, 476, "one chosen molecule, such as LDL", 23, w=600)
svg("endocytosis", 1500, 512, b)
