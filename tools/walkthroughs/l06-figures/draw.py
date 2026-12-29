"""Hand-drawn L06 bone figures. The wobble is on purpose: imperfect drawings make students comfortable drawing their own.
No answers are printed inside the pictures. Run: python3 draw.py, then node ../shot.js"""
import math
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figkit import *
from figkit import G_

BONE, CART, MEM, RED, YEL, GR = "#F6F0E4", "#CFE0EA", "#E9C9BE", "#B5382B", "#F0C75E", "#8A8A90"
random.seed(6)


# Black-and-white packet versions (name-bw.jpg), matching the Tissues (L03) inkkit.py style; the screen keeps color.
BW_DEFS = ('<pattern id="dots" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#fff"/><circle cx="6" cy="6" r="1.8" fill="#1B1B1D"/></pattern>'
           '<pattern id="hatch" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="9" height="9" fill="#fff"/><line x1="0" y1="0" x2="0" y2="9" stroke="#1B1B1D" stroke-width="2.2"/></pattern>'
           '<pattern id="cross" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="9" height="9" fill="#fff"/><line x1="0" y1="0" x2="0" y2="9" stroke="#1B1B1D" stroke-width="2"/><line x1="0" y1="0" x2="9" y2="0" stroke="#1B1B1D" stroke-width="2"/></pattern>')
FILL_BW = {BONE: "#fff", CART: "url(#dots)", MEM: "#E6E6E6", "#9FC1D4": "url(#hatch)", YEL: "url(#hatch)", "#F2C9C0": "url(#hatch)",
           "#B8B3A6": "url(#cross)", "#DDD8CC": "#fff", "#C9584B": "url(#cross)", "#D9A89C": "url(#cross)", "#E3D2AF": "url(#hatch)",
           "#EBC7A5": "url(#hatch)", "#F3DDD6": "#E6E6E6", "#EBB9AE": "url(#dots)", "#A894BC": "#3A3A3C", "#8E7AA6": "#3A3A3C",
           "#B9A8C9": "#E6E6E6", "#5B7F2B": "#1B1B1D", "#F9EDE8": "#E6E6E6", "#EFD9D3": "#E6E6E6", "#7FA9C0": "url(#dots)",
           "#E58A7E": "#fff", RED: "#1B1B1D", O: "#1B1B1D"}
STROKE_BW = {BONE: "#fff", RED: "#1B1B1D", O: "#1B1B1D", G: "#1B1B1D", "#E58A7E": "#fff", "#D9CDB6": "#6A6A6F", "#C9A46A": "#1B1B1D", "#D9C193": "#1B1B1D",
             "#A3264F": "#1B1B1D", "#7FA9C0": "#4A4A4F", "#5B7F2B": "#1B1B1D", YEL: "#1B1B1D", "#C9584B": "#1B1B1D"}
OK = {"#fff", "#FFF", "#000", "#1B1B1D", "#E6E6E6", "#3A3A3C", "#4A4A4F", "#6A6A6F", GR}


def bw(body):
    body = re.sub(r'fill="([^"]+)"', lambda m: f'fill="{FILL_BW.get(m.group(1), m.group(1))}"', body)
    body = re.sub(r'stroke="([^"]+)"', lambda m: f'stroke="{STROKE_BW.get(m.group(1), m.group(1))}"', body)
    left = set(re.findall(r'(?:fill|stroke)="(#[0-9A-Fa-f]{3,6})"', body)) - OK
    if left:
        print("colors not mapped to black and white:", left)
    return body


def hand(name, w, h, body, text=""):
    f = ('<filter id="hand" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.014" numOctaves="2" seed="4"/>'
         '<feDisplacementMap in="SourceGraphic" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter>')
    svg(name, w, h, f'<defs>{f}</defs><g filter="url(#hand)">{body}</g>{text}')                              # color, for the screen
    svg(name + "-bw", w, h, f'<defs>{f}{BW_DEFS}</defs><g filter="url(#hand)">{bw(body)}</g>{text}')      # black and white, for the packet


def AR(x1, y1, x2, y2, w=4, st=K):
    a = math.atan2(y2 - y1, x2 - x1)
    h = 15
    return (P(f"M{x1} {y1}L{x2} {y2}", w=w, st=st)
            + P(f"M{x2 - h * math.cos(a - .5):.1f} {y2 - h * math.sin(a - .5):.1f}L{x2} {y2}L{x2 - h * math.cos(a + .5):.1f} {y2 - h * math.sin(a + .5):.1f}", w=w, st=st))


def chon(x, y, r=17, n=1):
    """A chondrocyte in its lacuna; n cells share the space after dividing."""
    pts = {1: [(0, 0)], 2: [(-.55, 0), (.55, 0)], 4: [(-.55, -.55), (.55, -.55), (-.55, .55), (.55, .55)]}[n]
    R = r * {1: 1, 2: 1.45, 4: 1.75}[n]
    s = {1: .62, 2: .5, 4: .46}[n]
    return E(x, y, R, R if n != 2 else r, "#fff") + "".join(E(x + a * R * .85, y + b * R * .85, r * s * 1.15, r * s, "#B9A8C9", w=2) + C(x + a * R * .85, y + b * R * .85, r * .22, K, K, 1) for a, b in pts)


# ---- how cartilage grows -------------------------------------------------------------------------------------
def slab(x):
    return P(f"M{x} 190 H{x+430} V470 H{x} Z", CART)


def peri(x, y):
    b = P(f"M{x} {y} H{x+430} V{y+44} H{x} Z", MEM)
    return b + "".join(P(f"M{x+12+i*70} {y+14+(i%2)*14} q25 -9 52 0", w=2.5) for i in range(6))


b = slab(60) + P("M60 190 H490 V262 H60 Z", "#9FC1D4") + peri(60, 146)
b += "".join(E(100 + i * 62, 226, 17, 9, "#fff") + C(100 + i * 62, 226, 4, K) for i in range(7))
b += "".join(chon(105 + i * 85, 320 + (i % 2) * 30) + chon(130 + i * 80, 425 - (i % 2) * 18) for i in range(5))
b += "".join(AR(x, 128, x, 72, 6, O) for x in (150, 275, 400))
b += slab(710) + peri(710, 146)
b += chon(790, 260, 22) + AR(824, 268, 862, 280) + chon(910, 292, 22, 2) + AR(958, 306, 992, 322) + chon(1048, 350, 24, 4)
b += chon(775, 410) + chon(860, 430) + chon(1100, 240) + chon(1000, 230)
b += AR(925, 372, 925, 440, 6, O) + AR(940, 212 + 30, 940, 200, 6, O)
b += AR(698, 330, 640, 330, 6, O) + AR(1152, 330, 1212, 330, 6, O) + AR(925, 482, 925, 540, 6, O)
hand("cartgrow", 1260, 580, b)

# ---- five bone shapes ----------------------------------------------------------------------------------------
b = P("M92 70 C70 44 98 22 122 40 C144 14 190 30 176 66 C170 84 158 90 156 112 L152 420 C152 446 178 450 180 476 C180 506 150 508 138 494 C126 510 88 506 88 476 C90 450 114 446 114 420 L112 112 C108 92 100 86 92 70 Z", BONE)
b += P("M118 130 L120 410", st=GR, w=2)
b += P("M330 236 C346 206 420 204 440 226 C462 250 456 312 436 332 C408 350 344 346 328 322 C314 300 316 262 330 236 Z", BONE) + P("M352 250 q36 -14 66 0 M346 318 q40 12 76 -2", st=GR, w=2)
b += P("M560 96 C590 74 602 100 620 100 C638 100 650 74 680 96 L672 190 C660 206 650 208 650 224 L660 390 C658 420 644 430 634 440 L628 500 H612 L606 440 C596 430 582 420 580 390 L590 224 C590 208 580 206 568 190 Z", BONE)
b += P("M588 196 H652", w=2.5) + "".join(P(f"M{582} {240+i*42} h10 M{648} {240+i*42} h10", st=GR, w=2.5) for i in range(4))
b += P("M826 222 C826 190 954 190 954 222 C962 262 950 292 926 296 C950 312 972 318 1006 306 C1020 312 1016 334 1000 338 C966 346 944 352 928 368 C920 384 908 392 902 440 C900 456 880 456 878 440 C872 392 860 384 852 368 C836 352 814 346 780 338 C764 334 760 312 774 306 C808 318 830 312 854 296 C830 292 818 262 826 222 Z", BONE)
b += P("M890 300 C924 300 920 348 890 350 C860 348 856 300 890 300 Z", "#fff") + E(890, 246, 46, 26, "none", GR, 2)
b += P("M1108 60 L1112 220 M1172 60 L1168 220", w=3) + "".join(P(f"M{1118+i*11} 60 L{1120+i*10} 214", st=GR, w=2) for i in range(5))
b += P("M1088 250 C1100 208 1180 208 1192 250 C1198 296 1160 336 1140 350 C1120 336 1082 296 1088 250 Z", BONE)
b += P("M1122 352 L1124 480 M1158 352 L1156 480", w=3) + "".join(P(f"M{1130+i*9} 360 L{1131+i*8} 480", st=GR, w=2) for i in range(3))
hand("shapes", 1260, 540, b)


# ---- bone cells ----------------------------------------------------------------------------------------------
def nuc(x, y, r=14):
    return C(x, y, r, "#A894BC", K, 2.5) + C(x - r * .2, y, r * .28, K, K, 1)


b = P("M60 330 H1200 V430 H60 Z", BONE) + "".join(P(f"M80 {352+i*22} H1180", st="#D9CDB6", w=2) for i in range(3))
b += P("M80 250 C110 210 200 210 232 250 C200 288 110 288 80 250 Z", "#F3DDD6") + nuc(156, 250)
b += AR(262, 250, 330, 250, 5)
b += P("M370 196 H480 V304 H370 Z", "#EBC7A5") + nuc(400, 232) + "".join(P(f"M428 {216+i*18} q12 -7 22 0 t22 0", w=2.5, st=O) for i in range(4))
b += "".join(C(376 + i * 20, 318 + (i % 2) * 6, 4, O, O, 1) for i in range(6))
b += AR(510, 250, 590, 330, 5)
rays = "".join(P(f"M{700+46*math.cos(a):.0f} {362+22*math.sin(a):.0f} L{700+100*math.cos(a):.0f} {362+48*math.sin(a):.0f}", w=2.5) for a in [i * math.pi / 5 for i in range(10)])
b += E(700, 362, 62, 34, "#fff") + rays + E(700, 362, 46, 23, "#CFE0EA") + nuc(700, 362, 11)
b += P("M930 330 C950 366 1110 366 1130 330 Z", "#fff") + P("M930 330 C950 366 1110 366 1130 330", w=3)
teeth = " ".join(f"L{940+i*11} {344 if i % 2 else 326}" for i in range(1, 17))
b += P(f"M930 326 C890 200 960 140 1030 140 C1104 140 1172 200 1130 326 {' '.join(f'L{1130-i*11.7:.0f} {346 if i % 2 else 328}' for i in range(1, 17))} Z", "#EBB9AE")
b += "".join(nuc(x, y, 15) for x, y in ((980, 210), (1030, 186), (1080, 212), (1000, 258), (1056, 262)))
b += P("M860 60 V430", st=GR, w=2.5, x='stroke-dasharray="10 10"')
hand("cells", 1260, 470, b)


# ---- two routes that make bone -------------------------------------------------------------------------------
def mes(x, y):
    return P(f"M{x-16} {y} L{x} {y-7} L{x+16} {y} L{x} {y+7} Z", "#F3DDD6", w=2) + C(x, y, 3, K, K, 1)


def strip(x):
    return P(f"M{x} 96 C{x+80} 76 {x+190} 76 {x+270} 96 V190 C{x+190} 170 {x+80} 170 {x} 190 Z", "#fff")


b = strip(60) + "".join(mes(92 + i * 36 + (j % 2) * 14, 112 + j * 24) for i in range(6) for j in range(3))
b += AR(356, 136, 420, 136, 5)
b += strip(450) + "".join(mes(480 + i * 42, 104 + (i % 2) * 60) for i in range(6)) + "".join(P(f"M{x} {y} c10 -22 40 -18 42 2 c0 20 -36 20 -42 -2 Z", "#E3D2AF") for x, y in ((500, 136), (578, 128), (652, 140)))
b += AR(746, 136, 810, 136, 5)
b += P("M850 96 C930 76 1070 76 1150 96 V190 C1070 170 930 170 850 190 Z", BONE) + P("M852 118 C930 98 1070 98 1148 118 M852 168 C930 148 1070 148 1148 168", w=2.5)
b += "".join(E(880 + i * 34, 132 + (i % 2) * 8 - 6 * math.sin(i / 7 * math.pi), 9, 7, "#fff", w=2) for i in range(8))


def model(x, fill):
    return P(f"M{x} 330 C{x-16} 300 {x+18} 284 {x+36} 300 C{x+54} 284 {x+88} 300 {x+72} 330 C{x+58} 350 {x+56} 360 {x+56} 380 V490 C{x+56} 510 {x+58} 520 {x+72} 540 C{x+88} 570 {x+54} 586 {x+36} 570 C{x+18} 586 {x-16} 570 {x} 540 C{x+14} 520 {x+16} 510 {x+16} 490 V380 C{x+16} 360 {x+14} 350 {x} 330 Z", fill)


b += model(150, CART) + "".join(chon(x, y, 8) for x, y in ((172, 322), (200, 330), (186, 370), (180, 420), (194, 460), (178, 520), (202, 545), (168, 552)))
b += AR(290, 435, 360, 435, 5)
b += model(420, CART) + P("M436 400 V470 M476 400 V470", w=8, st="#C9A46A") + P("M444 404 C450 390 462 390 468 404 V466 C462 480 450 480 444 466 Z", "#E3D2AF") + P("M400 436 H456", st=RED, w=5)
b += AR(560, 435, 630, 435, 5)
b += model(690, BONE) + P("M690 338 H762 L754 352 H698 Z", CART) + P("M698 520 H754 L762 534 H690 Z", CART) + P("M714 384 V488 C716 500 736 500 738 488 V384 C736 372 716 372 714 384 Z", "#EFD9D3") + P("M698 303 q14 -8 28 -3 q16 -6 28 4", st="#7FA9C0", w=7) + P("M698 567 q14 8 28 3 q16 6 28 -4", st="#7FA9C0", w=7)
b += AR(830, 435, 900, 435, 5)
b += model(960, BONE) + P("M966 346 q30 -8 60 0 M966 526 q30 8 60 0", w=2.5) + P("M984 384 V488 C986 500 1006 500 1008 488 V384 C1006 372 986 372 984 384 Z", YEL) + P("M968 303 q14 -8 28 -3 q16 -6 28 4", st="#7FA9C0", w=7) + P("M968 567 q14 8 28 3 q16 6 28 -4", st="#7FA9C0", w=7)
b += P("M40 246 H1220", st=GR, w=2.5, x='stroke-dasharray="10 10"')
hand("routes", 1260, 610, b)

# ---- longer and wider ----------------------------------------------------------------------------------------
b = P("M160 130 C130 74 192 40 226 72 C262 40 322 74 292 130 L282 176 H170 Z", BONE)
b += P("M170 176 H282 V198 H170 Z", CART) + "".join(C(182 + i * 18, 187, 4, "#fff", K, 1.5) for i in range(6))
b += P("M170 198 H282 C268 226 262 240 262 270 V400 C262 430 268 444 282 470 H170 C184 444 190 430 190 400 V270 C190 240 184 226 170 198 Z", BONE)
b += P("M170 470 H282 V492 H170 Z", CART) + "".join(C(182 + i * 18, 481, 4, "#fff", K, 1.5) for i in range(6))
b += P("M170 492 H282 L292 538 C322 594 262 628 226 596 C192 628 130 594 160 538 Z", BONE)
b += AR(330, 150, 330, 70, 7, O) + AR(330, 520, 330, 600, 7, O)
for x, R, r in ((620, 78, 40), (960, 150, 78)):
    b += C(x, 330, R + 14, MEM) + C(x, 330, R, BONE) + C(x, 330, r, "#fff")
b += C(960, 330, 118, "none", GR, 2.5) + C(960, 330, 134, "none", GR, 2.5)
b += AR(724, 330, 780, 330, 5) + "".join(AR(960 + 172 * math.cos(a), 330 + 172 * math.sin(a), 960 + 232 * math.cos(a), 330 + 232 * math.sin(a), 7, O) for a in (-math.pi / 2, -math.pi / 4, 0, math.pi / 4, math.pi / 2))
hand("growlong", 1260, 660, b)

# ---- growth plate zones --------------------------------------------------------------------------------------
X0, X1 = 330, 830
b = P(f"M{X0} 30 H{X1} V120 H{X0} Z", BONE) + "".join(E(X0 + 40 + i * 54, 74 + (i % 2) * 18, 18, 11, "#fff", w=2) for i in range(9))
b += P(f"M{X0} 120 H{X1} V640 H{X0} Z", CART) + P(f"M{X0} 535 H{X1} V640 H{X0} Z", "#B8B3A6") + P(f"M{X0} 640 H{X1} V790 H{X0} Z", BONE)
for i in range(11):
    b += E(X0 + 32 + i * 43 + random.randint(-7, 7), 150 + (i % 3) * 20, 9, 8, "#fff", w=2) + C(X0 + 32 + i * 43, 150 + (i % 3) * 20, 3, K, K, 1)
for c in range(8):
    x = X0 + 42 + c * 60
    b += "".join(E(x, 226 + r * 21, 20, 8, "#fff", w=2) + E(x, 226 + r * 21, 6, 4, "#8E7AA6", K, 1) for r in range(7))
    b += "".join(E(x, 392 + r * 42, 21, 16 + r * 2, "#fff", w=2) + C(x, 392 + r * 42, 5, "#8E7AA6", K, 1) for r in range(3)) + E(x, 511, 22, 19, "#fff", w=2) + C(x, 511, 5, "#8E7AA6", K, 1)
    b += "".join(E(x, 562 + r * 42, 20, 16, "#DDD8CC", GR, w=2) for r in range(2))
    b += P(f"M{x-20} 642 V{760-(c%3)*18} Q{x} {786-(c%3)*18} {x+20} {760-(c%3)*18} V642", "#F2C9C0", w=2.5) + "".join(E(x - 24, 662 + q * 24, 4, 7, "#EBC7A5", K, 1.5) for q in range(3))
b += "".join(P(f"M{X0-14} {y} H{X1+14}", st=GR, w=2.5, x='stroke-dasharray="9 8"') for y in (206, 366, 535, 640))
hand("plate", 1160, 820, b, TX(300, 82, "Epiphysis side", 26, a="end") + TX(300, 756, "Diaphysis side", 26, a="end"))


# ---- her Learning Guide drawings, without the printed names --------------------------------------------------
def guide(i, name, w, h, scale):
    """Reuse the hand-drawn figures from the Module 2 bone notes (saved in guide-figures.html)."""
    s = re.findall(r"<svg.*?</svg>", open(os.path.join(HERE, "guide-figures.html")).read(), re.S)[i]
    s = re.sub(r"<text.*?</text>", "", s, flags=re.S)
    x, y, vw, vh = map(float, re.search(r'viewBox="([^"]+)"', s).group(1).split())
    s = re.sub(r"<svg [^>]*>", f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{x} {y} {vw} {vw * h / w}">', s, count=1)
    open(name + ".svg.html", "w").write(f'<!doctype html><meta charset="utf-8"><body style="margin:0">{s}</body>')


guide(0, "salter", 1260, 420, 2)
guide(1, "breaks", 1260, 380, 2)


# ---- more breaks ---------------------------------------------------------------------------------------------
def shaft(x, y0, y1, w=44):
    return P(f"M{x} {y0} V{y1} M{x+w} {y0} V{y1}", w=3.5)


FX = dict(st="#000", w=7)
b = ""
for x in (150, 750):  # skin outline of a limb around one bone: closed, then open
    b += P(f"M{x} 40 C{x-10} 180 {x-10} 340 {x} 480 L{x+260} 480 C{x+270} 340 {x+270} 180 {x+260} 40 Z", "#F9EDE8", w=0.1)
b += P("M150 40 C140 180 140 340 150 480 M410 40 C420 180 420 340 410 480", w=4)
b += P("M258 40 V250 L302 236 V40 Z", BONE) + P("M258 262 L302 250 V480 H258 Z", BONE) + P("M250 256 L272 252 L288 246 L310 243", **FX)
b += P("M750 40 C740 180 740 340 750 480 M1010 40 C1018 120 1020 170 1014 206 L1004 222 M1008 296 L1018 316 C1020 380 1016 430 1010 480", w=4)
b += P("M846 40 L972 236 L1052 250 L1016 210 L890 40 Z", BONE) + P("M850 300 L894 284 V480 H850 Z", BONE) + P("M970 236 L1000 248 L1054 250", **FX) + P("M842 304 L866 292 L880 294 L902 280", **FX)
b += "".join(P(f"M{x} {y} q6 14 0 20 q-10 -4 0 -20 Z", RED, RED, 2) for x, y in ((1024, 272), (1044, 300), (1026, 330)))
hand("openclosed", 1160, 520, b)

b = ""
for i, y in enumerate((60, 190, 320)):  # vertebral bodies; the middle one is crushed
    if i == 1:
        b += P("M66 206 C70 196 196 214 204 236 C206 262 200 282 196 292 C150 284 110 286 70 296 C64 270 64 232 66 206 Z", BONE) + P("M80 238 l26 10 l24 -8 l26 14 l28 -6", **FX)
    else:
        b += P(f"M70 {y} H200 C192 {y+36} 192 {y+68} 200 {y+104} H70 C78 {y+68} 78 {y+36} 70 {y} Z", BONE)
b += AR(136, 6, 136, 44, 5) + AR(136, 478, 136, 440, 5)
b += P("M290 300 C300 130 500 130 510 300 L486 304 C478 166 322 166 314 304 Z", BONE) + P("M362 164 L436 164 L424 216 L374 216 Z", "#fff", "#fff", 8) + P("M368 204 L430 204 L424 226 L374 226 Z", BONE) + P("M362 164 L370 200 M436 164 L428 200", **FX) + AR(400, 76, 400, 180, 5)
b += P("M600 40 C584 60 596 90 612 104 V380 C598 400 598 430 620 440 H664 C686 430 686 400 672 380 V104 C688 90 700 60 684 40 Z", BONE) + "".join(P(f"M614 {y} l14 -6 l12 8", st="#000", w=4) for y in (200, 226, 252))
b += P("M786 40 V330 C770 360 770 392 784 410 H850 C866 392 862 356 844 330 V40 Z", BONE) + P("M876 40 V350 C870 372 874 396 884 404 H908 C916 390 914 366 906 350 V40 Z", BONE) + P("M774 338 L796 328 L816 336 L852 322", **FX)
b += "".join(E(794 + i * 34, 438 + (i % 2) * 8, 17, 14, BONE, w=2.5) for i in range(4))
b += P("M1006 40 V336 C992 360 990 396 1000 416 H1078 C1090 390 1080 356 1066 336 V40 Z", BONE) + P("M1100 40 V330 C1092 370 1096 420 1112 450 C1130 420 1130 370 1126 330 V40 Z", BONE) + P("M1090 336 L1108 322 L1136 326", **FX) + P("M1000 432 H1086 C1100 446 1100 470 1090 482 H1004 C990 468 990 446 1000 432 Z", BONE)
hand("breaks2", 1200, 500, b)

# ---- healing -------------------------------------------------------------------------------------------------
b = ""
for k in range(4):
    x = 100 + k * 300
    b += P(f"M{x} 40 V205 L{x+18} 198 L{x+38} 208 L{x+60} 196 L{x+80} 204 V40 Z", BONE) + P(f"M{x} 262 L{x+22} 254 L{x+44} 264 L{x+64} 252 L{x+80} 260 V430 H{x} Z", BONE)
    b += P(f"M{x+26} 40 V200 M{x+54} 40 V198 M{x+26} 262 V430 M{x+54} 262 V430", st="#D9CDB6", w=2.5)
    if k == 0:
        b += P(f"M{x-30} 232 C{x-44} 186 {x+20} 196 {x+40} 200 C{x+70} 188 {x+130} 190 {x+112} 234 C{x+126} 280 {x+60} 268 {x+40} 266 C{x+6} 278 {x-46} 276 {x-30} 232 Z", "#C9584B") + P(f"M{x-24} 190 q-26 -20 -20 -60 M{x+104} 280 q26 24 18 64", st=RED, w=5)
    if k == 1:
        b += P(f"M{x-4} 170 C{x-60} 200 {x-60} 266 {x-4} 296 L{x+84} 296 C{x+140} 266 {x+140} 200 {x+84} 170 Z", CART) + "".join(chon(x + a, c, 9) for a, c in ((-20, 220), (-14, 254), (14, 238), (44, 222), (62, 256), (96, 224), (98, 256), (34, 268), (20, 200), (70, 196)))
    if k == 2:
        b += P(f"M{x-4} 170 C{x-60} 200 {x-60} 266 {x-4} 296 L{x+84} 296 C{x+140} 266 {x+140} 200 {x+84} 170 Z", "#E3D2AF") + "".join(E(x + a, c, 11, 7, "#fff", w=2, rot=(a * 7) % 60) for a, c in ((-20, 216), (-20, 246), (8, 232), (10, 262), (36, 212), (40, 244), (66, 262), (68, 228), (96, 214), (98, 248), (14, 196), (70, 194), (40, 280)))
    if k == 3:
        b += P(f"M{x} 196 C{x-18} 212 {x-18} 254 {x} 270 L{x+80} 270 C{x+98} 254 {x+98} 212 {x+80} 196 Z", BONE) + P(f"M{x+26} 190 V276 M{x+54} 190 V276", st="#D9CDB6", w=2.5) + P(f"M{x+2} 194 H{x+78} M{x+2} 272 H{x+78}", st=BONE, w=7)
    if k < 3:
        b += AR(x + 160, 235, x + 214, 235, 5)
hand("healing", 1160, 470, b)

# ---- why the metaphysis --------------------------------------------------------------------------------------
b = P("M300 40 C250 40 240 130 300 170 H700 C760 130 750 40 700 40 Z", BONE) + P("M300 170 H700 V226 H300 Z", CART) + "".join(chon(330 + i * 42, 198, 9) for i in range(9))
b += P("M300 226 H700 C660 330 640 380 640 560 H360 C360 380 340 330 300 226 Z", BONE)
for i in range(4):
    x = 362 + i * 76
    b += P(f"M{x} 470 V270 C{x} 238 {x+38} 238 {x+38} 270 V470", st=RED, w=11) + P(f"M{x} 470 V270 C{x} 238 {x+38} 238 {x+38} 270 V470", st="#E58A7E", w=5)
b += P("M200 520 H330 C420 520 560 520 610 500", st=RED, w=12) + "".join(P(f"M{362+i*76} 470 V514", st=RED, w=8) for i in range(4))
b += "".join(C(x, y, 5.5, "#5B7F2B", K, 1.5) for i in range(4) for x, y in ((362 + i * 76 + a, c) for a, c in ((4, 262), (18, 246), (32, 260), (12, 280), (28, 282))))
hand("loops", 1000, 590, b)


# ---- one mineral problem, two ages ---------------------------------------------------------------------------
def leg(x, s, plates):
    """Femur over tibia and fibula. s bows the leg outward."""
    o = P(f"M{x} 60 C{x+s} 130 {x+s} 210 {x+4} 290 L{x-10} 316 H{x+62} L{x+48} 290 C{x+44+s} 210 {x+44+s} 130 {x+44} 60 C{x+30} 44 {x+14} 44 {x} 60 Z", BONE)
    o += P(f"M{x-8} 336 H{x+60} L{x+46} 362 C{x+42+s} 430 {x+40+s} 490 {x+40} 556 H{x+4} C{x+4+s} 490 {x+4+s} 430 {x+6} 362 Z", BONE)
    if plates:
        for y in (290, 356):
            o += P(f"M{x-14} {y} C{x+10} {y+7} {x+40} {y+7} {x+66} {y} V{y+16} C{x+40} {y+20} {x+10} {y+20} {x-14} {y+16} Z", CART)
    return o


b = leg(170, -58, True) + G_(560, 0, 1, '<g transform="scale(-1,1)">' + leg(190, -58, True) + "</g>")
b += leg(800, 0, False) + leg(960, 0, False) + "".join(P(f"M{x} {y} l16 6 l12 -7", st="#000", w=5) for x, y in ((802, 190), (962, 440)))
b += P("M600 30 V580", st=GR, w=2.5, x='stroke-dasharray="10 10"')
hand("softbone", 1180, 610, b)


# ---- osteosarcoma: where it starts (femur above, tibia below, drawn on their sides) --------------------------
def burst(x, y, r):
    pts = [(x + (r if i % 2 else r * .68) * math.cos(i * math.pi / 11), y + (r if i % 2 else r * .68) * math.sin(i * math.pi / 11)) for i in range(22)]
    return P("M" + "L".join(f"{a:.0f} {c:.0f}" for a, c in pts) + "Z", "#D9A89C", w=3)


b = P("M40 130 H400 C450 128 480 100 520 92 V268 C480 262 450 236 400 232 H40 Z", BONE) + P("M520 92 H552 V268 H520 Z", CART) + P("M552 92 C640 84 660 140 640 180 C660 220 640 276 552 268 Z", BONE)
b += P("M690 92 C676 150 676 210 690 268 H740 V92 Z", BONE) + P("M740 92 H772 V268 H740 Z", CART) + P("M772 92 C820 104 850 134 900 138 H1180 V222 H900 C850 226 820 256 772 268 Z", BONE)
b += burst(460, 118, 62) + burst(836, 236, 56)
hand("tumor", 1220, 350, b)


# ---- osteomyelitis: three ways in (a mind map with room to write) --------------------------------------------
def node(x, y, w, h, fill="#fff"):
    return P(f"M{x+22} {y} H{x+w-22} C{x+w} {y} {x+w} {y+h} {x+w-22} {y+h} H{x+22} C{x} {y+h} {x} {y} {x+22} {y} Z", fill, w=4)


b = P("M560 300 C480 280 440 190 400 150 M560 330 C480 340 430 440 390 480 M740 315 C820 315 830 315 880 315", w=5)
b += G_(525, 210, 1, P("M70 20 C52 -6 96 -22 112 4 C132 -20 172 -2 152 26 C142 42 138 52 138 66 V150 C138 164 144 172 154 188 C172 216 132 232 112 210 C94 232 50 216 70 188 C80 172 86 164 86 150 V66 C86 52 82 42 70 20 Z", "#F2C9C0", w=4) + "".join(C(112 + a, c, 6, "#5B7F2B", K, 1.5) for a, c in ((-8, 90), (8, 104), (-4, 124), (12, 80), (0, 60))))
b += P("M70 150 C130 110 180 190 240 150 S330 120 390 150", st=RED, w=26) + P("M70 150 C130 110 180 190 240 150 S330 120 390 150", st="#E58A7E", w=14) + "".join(C(x, y, 6, "#5B7F2B", K, 1.5) for x, y in ((120, 142), (190, 156), (262, 146), (330, 138)))
b += P("M70 440 C150 410 300 410 380 446 V540 C300 520 150 520 70 540 Z", "#F9EDE8") + P("M190 428 C206 476 250 476 266 428 Z", "#C9584B") + "".join(C(x, y, 6, "#5B7F2B", K, 1.5) for x, y in ((214, 444), (232, 452), (244, 440), (226, 486), (232, 508)))
b += P("M910 230 V400 M960 230 V292 L980 304 L1000 290 V230 M960 400 V330 L978 320 L1000 332 V400", w=4) + P("M960 230 V292 L980 304 L1000 290 V230 Z", BONE) + P("M960 400 V330 L978 320 L1000 332 V400 Z", BONE) + P("M1052 230 V290 M1052 334 V400", w=4) + AR(1160, 312, 1024, 312, 6) + "".join(C(x, 296 + (i % 2) * 30, 6, "#5B7F2B", K, 1.5) for i, x in enumerate((1036, 1070, 1104, 1130)))
hand("waysin", 1240, 580, b)


# ---- the supportive connective tissue family (a mind map with room to write) ---------------------------------
def osteon(x, y, R):
    return "".join(C(x, y, R * f, BONE if f == 1 else "none", K, 2.5) for f in (1, .8, .6, .42)) + C(x, y, R * .2, RED)


b = P("M630 70 C500 80 300 90 250 150 M630 70 C760 80 900 90 960 150 M250 230 C180 260 130 270 110 320 M250 230 V320 M250 230 C320 260 370 270 390 320 M960 230 C900 260 850 270 830 320 M960 230 C1020 260 1070 270 1090 320", w=5)
b += node(480, 24, 300, 76) + node(130, 150, 240, 80, CART) + node(840, 150, 240, 80, BONE)
b += "".join(C(x, 390, 58, CART) for x in (110, 250, 390))
b += "".join(chon(110 + a, 390 + c, 11) for a, c in ((-22, -18), (20, -10), (-6, 24)))
b += "".join(P(f"M{212+i*15} {356+(i%2)*8} q9 34 -4 74", st="#A3264F", w=3) for i in range(6)) + chon(238, 384, 11) + chon(268, 402, 11)
b += "".join(P(f"M344 {362+i*18} q23 -14 46 0 t46 0", st="#A3264F", w=5) for i in range(4)) + chon(390, 393, 10)
b += osteon(830, 390, 58)
b += C(1090, 390, 58, "#F2C9C0") + P("M1040 372 L1078 392 L1092 340 M1078 392 L1070 440 M1078 392 L1120 404 L1142 372 M1120 404 L1116 442", st="#D9C193", w=13) + P("M1040 372 L1078 392 L1092 340 M1078 392 L1070 440 M1078 392 L1120 404 L1142 372 M1120 404 L1116 442", st=BONE, w=7)
hand("family", 1220, 480, b)
