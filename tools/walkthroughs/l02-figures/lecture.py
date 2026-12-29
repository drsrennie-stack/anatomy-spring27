"""Draws the lecture-note figures for the cell: structure only, not identified in lab.
Run: python3 lecture.py, then node ../shot.js"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from figkit import *
from tones import bw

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


# 1 one phospholipid; and how they line up in water -----------------------------
b = ""
x = 330
b += P(f"M{x-34} 330 C{x-44} 430 {x-34} 520 {x-38} 690", w=12, st=TAIL) + P(f"M{x+34} 330 C{x+44} 430 {x+34} 470 {x+36} 510 L{x+92} 680", w=12, st=TAIL)
b += P(f"M{x-58} 262 H{x+58} V318 H{x-58}Z", YL) + C(x, 170, 74, PK) + TX(x, 178, "P", 46) + L(x, 244, x, 262, w=6)
b += t(480, 178, "Phosphate head", 27, "start") + L(410, 170, 468, 170, w=3)
b += t(480, 298, "Glycerol", 27, "start") + L(394, 290, 468, 290, w=3)
b += t(480, 510, "Two fatty acid tails", 27, "start") + L(384, 500, 468, 500, w=3)
b += curly(236, 96, 246, -1) + t(210, 168, "hydro-|philic", 26, "end") + curly(236, 340, 696, -1) + t(210, 510, "hydro-|phobic", 26, "end")
b += L(800, 90, 800, 720, "#C9C9CC", 2)
b += t(1130, 150, "Water outside the cell", 27) + sheet(900, 1360, 230, (), 1.05, 226) + t(1130, 566, "Water inside the cell", 27)
b += curly(1392, 206, 480, 1) + t(1416, 336, "two|layers", 25, "start")
svg("lipid", 1500, 760, b)

# 2 mitochondrion and Golgi faces ----------------------------------------------------------------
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

# black and white copies for the packet ----
bw("lipid", {PK: "#C4C4C6", TAIL: K, YL: "hatch"})
bw("inside", {"#EBC7A5": "fine", "#F8E8D8": "#ffffff", YL: "#8E8E90", "#F3DDD6": "#ffffff"}, halo=True)
