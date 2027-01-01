"""Hand-drawn L05 skin figures. The wobble is on purpose: imperfect drawings make students comfortable drawing their own.
No answers are printed inside the pictures. Run: python3 draw.py, then node ../shot.js"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figkit import *
from figkit import G_

os.chdir(HERE)
random.seed(5)
SKIN, PINK, DERM, FAT, RED, BLOOD, BROWN, NUC, LANG, NERVE, BONE, YEL = (
    "#F3D9CF", "#F7E3EA", "#F4C9C2", "#F6E7A8", "#B5382B", "#D9574A", "#6B3E26", "#8E7BB0", "#E8D07A", "#E0A23B", "#F6F0E4", "#F0C75E")


# Black-and-white print style (packet only; the screen keeps color), matching the Tissues (L03) inkkit.py style: black outlines, at most four fills per picture
# (white, light gray, hatch, dots, crosshatch, solid black), no two touching parts with the same fill.
BW_DEFS = ('<pattern id="dots" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#fff"/><circle cx="6" cy="6" r="1.8" fill="#1B1B1D"/></pattern>'
           '<pattern id="hatch" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="9" height="9" fill="#fff"/><line x1="0" y1="0" x2="0" y2="9" stroke="#1B1B1D" stroke-width="2.2"/></pattern>'
           '<pattern id="cross" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="9" height="9" fill="#fff"/><line x1="0" y1="0" x2="0" y2="9" stroke="#1B1B1D" stroke-width="2"/><line x1="0" y1="0" x2="9" y2="0" stroke="#1B1B1D" stroke-width="2"/></pattern>')
FILL_BW = {SKIN: "#fff", PINK: "#fff", DERM: "url(#dots)", FAT: "#E6E6E6", BLOOD: "url(#cross)", BROWN: "#1B1B1D", NUC: "#3A3A3C",
           LANG: "#fff", BONE: "url(#dots)", "#9A6440": "url(#hatch)", "#3A2E4A": "#1B1B1D", "#F7EBDD": "#E6E6E6",
           "#C9D7E8": "#fff", "#E8D9F4": "#E6E6E6", "#B9A8E0": "#8A8A8F", "#C9B4EA": "#fff", "#E7C760": "#4A4A4F",
           "#F2C8C8": "url(#hatch)", "#FBF4EE": "#fff", "#E9C9BE": "#4A4A4F", "#E9C2C8": "#E6E6E6", "#C46A5E": "url(#hatch)",
           "#FBF0C6": "#fff", "#E07B6C": "url(#hatch)", "#F2A3B4": "#fff", "#F2B9B2": "#fff", "#F7EAE6": "#fff", "#7A2E24": "#1B1B1D",
           "#8E2A20": "#1B1B1D"}
STROKE_BW = {RED: "#1B1B1D", NERVE: "#1B1B1D", YEL: "#1B1B1D", BROWN: "#1B1B1D", BLOOD: "#1B1B1D", "#B89A2E": "#1B1B1D",
             "#C98C78": "#1B1B1D", "#7A68A8": "#4A4A4F", "#C9A14A": "#1B1B1D", "#8E2A20": "#1B1B1D", "#C77": "#6A6A6F",
             "#B9A39C": "#6A6A6F", "#3A2E4A": "#1B1B1D", "#F2A89E": "#fff", "#E7C760": "#4A4A4F"}


def bw(body):
    import re
    body = re.sub(r'fill="([^"]+)"', lambda m: f'fill="{FILL_BW.get(m.group(1), m.group(1))}"', body)
    body = re.sub(r'stroke="([^"]+)"', lambda m: f'stroke="{STROKE_BW.get(m.group(1), m.group(1))}"', body)
    left = set(re.findall(r'(?:fill|stroke)="(#[0-9A-Fa-f]{3,6})"', body)) - {"#fff", "#1B1B1D", "#E6E6E6", "#3A3A3C", "#4A4A4F", "#8A8A8F", "#6A6A6F"}
    if left:
        print("colors not mapped to black and white:", left)
    return body


def hand(name, w, h, body):
    f = ('<filter id="hand" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.014" numOctaves="2" seed="4"/>'
         '<feDisplacementMap in="SourceGraphic" scale="6" xChannelSelector="R" yChannelSelector="G"/></filter>')
    svg(name, w, h, f'<defs>{f}</defs><g filter="url(#hand)">{body}</g>')                         # color, for the screen
    svg(name + "-bw", w, h, f'<defs>{f}{BW_DEFS}</defs><g filter="url(#hand)">{bw(body)}</g>')   # black and white, for the packet


def AR(x1, y1, x2, y2, w=4, st=K):
    a = math.atan2(y2 - y1, x2 - x1)
    h = 15
    return (P(f"M{x1} {y1}L{x2} {y2}", w=w, st=st)
            + P(f"M{x2 - h * math.cos(a - .5):.1f} {y2 - h * math.sin(a - .5):.1f}L{x2} {y2}L{x2 - h * math.cos(a + .5):.1f} {y2 - h * math.sin(a + .5):.1f}", w=w, st=st))


def kcell(x, y, w, h, nuc=True, fill=SKIN):
    s = P(f"M{x} {y}h{w}v{h}h{-w}Z", fill, w=2.5)
    if nuc:
        s += E(x + w / 2, y + h / 2, min(w, h) * .26, min(w, h) * .22, NUC, w=2)
    return s


def node(x, y, w, h, fill="#fff"):
    return P(f"M{x+22} {y} H{x+w-22} C{x+w} {y} {x+w} {y+h} {x+w-22} {y+h} H{x+22} C{x} {y+h} {x} {y} {x+22} {y} Z", fill, w=4)


# ---- 1. the four cells of the epidermis ----------------------------------------------------------------------
def cells():
    b = P("M150 520 H1090 V600 H150 Z", DERM, w=0)                    # dermis
    b += P("M150 520 H1090", w=4)                                       # basement membrane
    x0, x1 = 160, 1080
    # stratum basale: one row of cube cells
    for i, x in enumerate(range(x0, x1, 52)):
        if i in (6, 13):
            continue
        b += kcell(x, 466, 52, 54)
    # stratum spinosum: offset rows of many-sided cells
    for r, y in enumerate((412, 358)):
        for x in range(x0 - (26 if r else 0), x1, 58):
            if x < x0 or x + 58 > x1 + 2:
                continue
            b += kcell(x, y, 58, 54)
    for x in range(x0 + 10, x1 - 60, 64):                               # stratum granulosum
        b += kcell(x, 330, 64, 28) + "".join(C(x + 12 + k * 12, 338 + (k % 2) * 8, 3, "#3A2E4A", "#3A2E4A", 1) for k in range(4))
    for k, y in enumerate((300, 280, 262, 246, 232, 220)):            # stratum corneum: flat dead sheets
        b += P(f"M{x0 + (k % 2) * 20} {y + 22}C{x0+250} {y + 14} {x0+500} {y + 26} {x1 - (k % 2) * 20} {y + 18}V{y + 4}C{x0+500} {y + 12} {x0+250} {y} {x0 + (k % 2) * 20} {y + 6}Z", "#F7EBDD", w=2)
    # melanocyte in the basale (gap at i == 6), long processes up between keratinocytes
    mx = x0 + 6 * 52 + 26
    for dx, top in ((-70, 380), (-20, 360), (40, 372), (90, 395)):
        b += P(f"M{mx} 490 C{mx + dx * .3} 450 {mx + dx * .8} 430 {mx + dx} {top}", st=BROWN, w=7)
    b += P(f"M{mx-22} 518 C{mx-26} 486 {mx-12} 470 {mx} 470 C{mx+14} 470 {mx+26} 486 {mx+22} 518 Z", "#9A6440", w=3) + C(mx, 496, 9, NUC, w=2)
    b += "".join(C(mx + a, 482 + c, 3.2, BROWN, BROWN, 1) for a, c in ((-12, 4), (10, 2), (-4, -6), (14, 14)))
    # Merkel cell in the basale (gap at i == 13) sitting on a nerve disc
    kx = x0 + 13 * 52 + 26
    b += P(f"M{kx-22} 506 C{kx-26} 480 {kx-10} 470 {kx} 470 C{kx+12} 470 {kx+26} 480 {kx+22} 506 Z", "#C9D7E8", w=3) + C(kx, 488, 9, NUC, w=2)
    b += P(f"M{kx-26} 512 C{kx-10} 522 {kx+10} 522 {kx+26} 512", st=NERVE, w=8) + P(f"M{kx} 520 C{kx+6} 550 {kx-14} 575 {kx+10} 600", st=NERVE, w=6)
    # intraepidermal macrophage (Langerhans) in the spinosum: star shape, pale, many arms
    lx, ly = x0 + 9 * 58 - 10, 400
    for a in range(0, 360, 60):
        r = math.radians(a + 15)
        b += P(f"M{lx} {ly} L{lx + 52 * math.cos(r):.0f} {ly + 40 * math.sin(r):.0f}", st="#B89A2E", w=7)
    b += C(lx, ly, 20, LANG, w=3) + C(lx, ly, 8, NUC, w=2)
    hand("cells", 1240, 620, b)


# ---- 2. melanin transfer: three panels -----------------------------------------------------------------------
def melanin():
    b = ""
    # panel A: melanocyte making melanin
    b += P("M90 380 C80 300 120 250 170 250 C220 250 260 300 250 380 Z", "#9A6440", w=3) + C(170, 330, 22, NUC, w=2)
    b += "".join(C(x, y, 5, BROWN, BROWN, 1) for x, y in ((130, 300), (210, 296), (150, 280), (196, 360), (130, 356), (222, 340)))
    b += P("M60 384 H280", w=4)
    b += AR(305, 320, 375, 320)
    # panel B: a process reaching a keratinocyte, granules moving in
    b += P("M420 384 C415 330 440 300 470 300 C500 300 520 330 515 384 Z", "#9A6440", w=3) + C(468, 350, 13, NUC, w=2)
    b += P("M480 305 C520 250 560 220 610 215", st=BROWN, w=10)
    b += kcell(590, 160, 130, 110) + "".join(C(x, y, 5, BROWN, BROWN, 1) for x, y in ((540, 238), (575, 222), (612, 214), (630, 196)))
    b += P("M400 384 H740", w=4)
    b += AR(760, 320, 830, 320)
    # panel C: melanin cap over the nucleus, sun from above
    b += P("M880 150 H1100 V384 H880 Z", SKIN, w=3) + E(990, 290, 48, 40, NUC, w=3)
    b += P("M944 280 C944 236 1036 236 1036 280 C1020 262 960 262 944 280 Z", BROWN, w=2)
    for x in (930, 990, 1050):
        b += P(f"M{x} 20 l-10 22 l14 10 l-10 24", st=YEL, w=5) + AR(x - 6, 76, x - 6, 120, 4, YEL)
    b += P("M860 384 H1120", w=4)
    hand("melanin", 1160, 410, b)


# ---- 3. three ways a gland cell releases its product -----------------------------------------------------------
def release():
    b = ""
    for i, x in enumerate((120, 520, 920)):
        b += P(f"M{x-40} 470 H{x+240}", w=4)
    # merocrine: vesicles fuse at the top, cell intact
    b += P("M130 470 V230 H310 V470", SKIN, w=3) + C(220, 400, 26, NUC, w=2)
    b += "".join(C(x, y, 11, "#E8D9F4", w=2.5) for x, y in ((180, 300), (250, 320), (215, 270), (262, 262)))
    b += P("M200 230 C204 214 226 214 230 230", "#E8D9F4", w=2.5) + "".join(C(206 + k * 10, 196 - k * 8, 4, "#B9A8E0", "#7A68A8", 1.5) for k in range(3))
    # apocrine: top of the cell pinches off with the product
    b += P("M530 470 V250 H710 V470", SKIN, w=3) + C(620, 410, 26, NUC, w=2)
    b += P("M560 250 C560 170 680 170 680 250", "#E8D9F4", w=3) + P("M560 250 C580 240 660 240 680 250", w=3, st=RED)
    b += "".join(C(x, y, 8, "#C9B4EA", w=2) for x, y in ((600, 212), (640, 206), (620, 228)))
    b += AR(620, 160, 620, 110)
    # holocrine: the whole cell bursts; a new cell waits below
    b += P("M930 470 V380 H1110 V470", SKIN, w=3) + C(1020, 428, 20, NUC, w=2)
    b += P("M940 360 L950 250 L990 230 L1040 246 L1090 232 L1100 360 Z", "#F6E7A8", w=3, x='stroke-dasharray="14 10"')
    b += "".join(C(x, y, 7, "#E7C760", w=2) for x, y in ((980, 290), (1030, 300), (1060, 270), (1000, 330), (1070, 330)))
    b += "".join(P(f"M{x} {y} l{dx} {dy}", w=3) for x, y, dx, dy in ((950, 240, -20, -24), (1020, 226, 0, -30), (1092, 228, 22, -22)))
    hand("release", 1240, 500, b)


# ---- 4. glands: a map with room to write -----------------------------------------------------------------------
def glandmap():
    b = P("M620 110 C500 130 340 150 300 210 M620 110 C740 130 900 150 940 210 M300 300 V360 M300 300 C220 330 160 340 130 380 M300 300 C380 330 440 340 470 380", w=5)
    b += node(470, 40, 300, 80) + node(170, 210, 260, 90) + node(810, 210, 260, 90)
    # exocrine: a duct up to a surface
    b += P("M60 560 H560", w=4) + P("M80 560 V500 H540 V560", SKIN, w=0)
    # four duct shapes under exocrine
    def duct(x, kind):
        s = P(f"M{x} 500 V430", w=8, st=K) + P(f"M{x} 500 V430", w=4, st="#fff")
        if kind == "tub":
            s += P(f"M{x-14} 430 V610 H{x+14} V430", "#E8D9F4", w=3)
        if kind == "aci":
            s += C(x, 600, 34, "#E8D9F4") + P(f"M{x-8} 430 V570 M{x+8} 430 V570", w=3)
        if kind == "cmp":
            s += P(f"M{x} 430 V520 M{x} 520 L{x-40} 570 M{x} 520 L{x+40} 570", w=6) + C(x - 46, 590, 22, "#E8D9F4") + C(x + 46, 590, 22, "#E8D9F4") + C(x, 600, 22, "#E8D9F4") + P(f"M{x} 520 V578", w=6)
        return s
    b = b.replace(P("M80 560 V500 H540 V560", SKIN, w=0), "")
    b += P("M60 430 H560", w=4) + P("M60 390 H560 V430 H60 Z", SKIN, w=0)
    b += duct(130, "tub") + duct(300, "aci") + duct(470, "cmp")
    # endocrine: cells beside a capillary, no duct
    b += P("M740 520 C820 500 980 540 1100 520", st=BLOOD, w=34) + P("M740 520 C820 500 980 540 1100 520", st="#F2A89E", w=18)
    b += "".join(kcell(x, 420, 60, 60) for x in (780, 850, 920, 990)) + "".join(AR(x + 30, 488, x + 30, 506, 3, RED) for x in (780, 850, 920, 990))
    hand("glandmap", 1240, 660, b)


# ---- 5. the nail: from above and cut lengthwise -----------------------------------------------------------------
def nail():
    b = ""
    # top view
    b += P("M90 600 V250 C90 120 330 120 330 250 V600", SKIN, w=4)                       # fingertip
    b += P("M120 560 V270 C120 170 300 170 300 270 V560", "#F2C8C8", w=3)                 # nail body (pink)
    b += P("M120 270 C120 170 300 170 300 270 C300 300 120 300 120 270 Z", "#FBF4EE", w=0) # free edge zone (white)
    b += P("M120 280 C150 262 270 262 300 280", w=3)                                     # line where free edge starts
    b += P("M150 560 C150 500 270 500 270 560", "#FBF4EE", w=3)                          # lunula
    b += P("M110 560 C160 586 260 586 310 560", st="#C98C78", w=8)                       # eponychium
    # lengthwise cut: fingertip to the right, the nail fold on the left covers the root
    b += P("M500 520 H980 C1100 520 1130 450 1110 400 C1096 366 1076 356 1060 356 H710 V318 H560 C520 318 500 350 500 400 Z", SKIN, w=4)
    b += P("M560 470 H930 C980 470 1000 450 1000 430 C1000 410 980 396 950 396 H560 Z", BONE, w=3)     # distal phalanx
    b += P("M710 338 H1086 C1100 338 1102 352 1088 356 H710 Z", "#F2C8C8", w=3)                       # nail plate, free edge past the tip
    b += P("M710 338 H630 C616 338 616 354 630 356 H710", "#F2C8C8", w=3)                              # nail root under the fold
    b += P("M690 318 C704 318 716 326 724 338", st="#C98C78", w=8)                                     # eponychium: edge of the fold on the plate
    b += P("M624 362 H704 V382 H624 Z", "#E8D9F4", w=2.5)                                               # matrix below the root
    b += P("M1040 357 C1056 370 1072 366 1080 357", "#E9C9BE", w=3)                                     # hyponychium under the free edge
    hand("nail", 1180, 640, b)


# ---- 6. burn depth --------------------------------------------------------------------------------------------
def skinblock(x0, x1, y_epi=150, y_der=200, y_hyp=380, y_mus=520, follicle=True):
    s = P(f"M{x0} {y_epi} H{x1} V{y_der} H{x0} Z", "#E9C2C8", w=3)
    s += P(f"M{x0} {y_der} H{x1} V{y_hyp} H{x0} Z", DERM, w=3)
    s += P(f"M{x0} {y_hyp} H{x1} V{y_mus} H{x0} Z", FAT, w=3) + "".join(C(x, y, 16, "#FBF0C6", "#C9A14A", 2) for x in range(x0 + 30, x1 - 10, 46) for y in (y_hyp + 40, y_hyp + 96))
    s += P(f"M{x0} {y_mus} H{x1} V{y_mus + 50} H{x0} Z", "#C46A5E", w=3)
    if follicle:
        fx = (x0 + x1) // 2 + 60
        s += P(f"M{fx-10} {y_epi} V{y_hyp - 20} C{fx-10} {y_hyp+5} {fx+20} {y_hyp+5} {fx+20} {y_hyp - 20} V{y_epi}", "#E9C2C8", w=3) + P(f"M{fx+5} {y_epi - 60} V{y_hyp - 10}", w=6)
        s += C(fx - 70, y_hyp - 40, 26, "#fff") + P(f"M{fx-70} {y_hyp-66} V{y_epi}", w=3)  # coiled gland + duct
    return s


def burns():
    b = skinblock(300, 1000)
    b += P("M560 150 C560 100 700 100 700 150", "#FBF4EE", w=3)                                         # blister
    for x, y0, y1 in ((250, 150, 200), (180, 150, 330), (110, 150, 470)):
        b += P(f"M{x} {y0} V{y1} M{x-12} {y0} H{x+12} M{x-12} {y1} H{x+12}", st=RED, w=6)
    hand("burns", 1100, 600, b)


# ---- 7. deep wound healing: four stages ------------------------------------------------------------------------
def healing():
    b = ""
    for i in range(4):
        x0 = 30 + i * 300
        x1 = x0 + 260
        b += P(f"M{x0} 140 H{x1} V170 H{x0} Z", "#E9C2C8", w=3) + P(f"M{x0} 170 H{x1} V360 H{x0} Z", DERM, w=3)
        gap = f"M{x0+90} 140 L{x0+110} 300 H{x0+150} L{x0+170} 140 Z"
        if i == 0:                                                     # hemostasis: a clot fills the cut
            b += P(gap, BLOOD, w=3) + "".join(P(f"M{x0+100+k*7} {170+k*24} l{14} {8}", st="#8E2A20", w=2) for k in range(5))
        if i == 1:                                                     # inflammation: scab on top, white blood cells below
            b += P(f"M{x0+80} 140 C{x0+100} 110 {x0+160} 110 {x0+180} 140 Z", "#7A2E24", w=3)
            b += P(gap, "#E07B6C", w=3) + "".join(C(x0 + 130 + a, 200 + c, 6, "#fff", w=2) for a, c in ((-14, 0), (8, 28), (-4, 58), (12, -22), (-2, 82)))
        if i == 2:                                                     # proliferation: new vessels, epithelium creeps in
            b += P(f"M{x0+80} 140 C{x0+100} 110 {x0+160} 110 {x0+180} 140 Z", "#7A2E24", w=3)
            b += P(gap, "#F2A3B4", w=3)
            b += "".join(P(f"M{x0+115+k*12} 290 C{x0+105+k*12} 230 {x0+130+k*12} 200 {x0+118+k*12} 160", st=RED, w=3) for k in range(3))
            b += AR(x0 + 60, 152, x0 + 98, 152, 3) + AR(x0 + 200, 152, x0 + 162, 152, 3)
        if i == 3:
            b += P(f"M{x0+96} 170 L{x0+110} 300 H{x0+150} L{x0+164} 170 Z", "#F7EAE6", w=3) + "".join(P(f"M{x0+106} {y} H{x0+154}", st="#B9A39C", w=3) for y in range(182, 296, 14))
        if i < 3:
            b += AR(x1 + 8, 250, x1 + 34, 250)
    hand("healing", 1230, 400, b)


# ---- 8. three ways to biopsy skin ------------------------------------------------------------------------------
def biopsy():
    b = skinblock(160, 1080, follicle=False)
    b += P("M250 150 C285 240 395 240 430 150", "#fff", w=3, x='stroke-dasharray="10 8"')                 # shave: a thin top slice
    b += P("M580 150 V430 C580 446 660 446 660 430 V150", "#fff", w=3, x='stroke-dasharray="10 8"') + E(620, 150, 40, 10, "#fff", w=3)  # punch: a cylinder
    b += P("M800 150 C826 290 852 424 890 438 C928 424 954 290 980 150", "#fff", w=3, x='stroke-dasharray="10 8"') + P("M790 150 H990", w=3)                   # excision: a deep wedge
    hand("biopsy", 1240, 600, b)


# cells, release, glandmap, nail, burns and healing are now her ink drawings (img/walk/l05/); do not redraw them here.
for f in (melanin, biopsy):
    f()
