"""Hand-drawn L07 joint figures, same look as the L06 bone drawings (color for the screen, -bw for the packet).
No answers are printed inside the pictures. Run: python3 draw.py, then node ../shot.js"""
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figkit import *

BONE, CART, FLUID, SYN, FIB, LIG, DISC, TEND, PERI = ("#F6F0E4", "#CFE0EA", "#F6E7A8", "#C9584B", "#D9C193",
                                                     "#8A6A3A", "#D9A89C", "#EFE6D2", "#8E7AA6")
RR, RW, WW = "#C9584B", "#EBB9AE", "#FFFFFF"

BW_DEFS = ('<pattern id="dots" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#fff"/><circle cx="6" cy="6" r="1.8" fill="#1B1B1D"/></pattern>'
           '<pattern id="hatch" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="9" height="9" fill="#fff"/><line x1="0" y1="0" x2="0" y2="9" stroke="#1B1B1D" stroke-width="2.2"/></pattern>'
           '<pattern id="cross" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="9" height="9" fill="#fff"/><line x1="0" y1="0" x2="0" y2="9" stroke="#1B1B1D" stroke-width="2"/><line x1="0" y1="0" x2="9" y2="0" stroke="#1B1B1D" stroke-width="2"/></pattern>')
FILL_BW = {BONE: "#fff", CART: "url(#dots)", FLUID: "#E6E6E6", DISC: "url(#cross)", TEND: "url(#hatch)", RR: "#3A3A3C",
           RW: "url(#hatch)", "#DCEBF5": "#E6E6E6", "#E9C9BE": "#E6E6E6"}
STROKE_BW = {TEND: "#B0B0B4", SYN: "#1B1B1D", FIB: "#6A6A6F", LIG: "#1B1B1D", PERI: "#4A4A4F", O: "#1B1B1D", G: "#1B1B1D", "#C9A46A": "#1B1B1D"}
OK = {"#B0B0B4", "#fff", "#FFF", "#FFFFFF", "#000", "#1B1B1D", "#E6E6E6", "#3A3A3C", "#4A4A4F", "#6A6A6F", "none"}


def bw(body):
    body = re.sub(r'fill="([^"]+)"', lambda m: f'fill="{FILL_BW.get(m.group(1), m.group(1))}"', body)
    body = re.sub(r'stroke="([^"]+)"', lambda m: f'stroke="{STROKE_BW.get(m.group(1), m.group(1))}"', body)
    left = set(re.findall(r'(?:fill|stroke)="(#[0-9A-Fa-f]{3,6})"', body)) - OK
    if left:
        print("colors not mapped to black and white:", left)
    return body


def hand(name, w, h, body):
    f = ('<filter id="hand" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.014" numOctaves="2" seed="4"/>'
         '<feDisplacementMap in="SourceGraphic" scale="6" xChannelSelector="R" yChannelSelector="G"/></filter>')
    svg(name, w, h, f'<defs>{f}</defs><g filter="url(#hand)">{body}</g>')
    svg(name + "-bw", w, h, f'<defs>{f}{BW_DEFS}</defs><g filter="url(#hand)">{bw(body)}</g>')


# ---- a synovial joint cut in half ------------------------------------------------------------------------------
# Upper bone ends in a rounded head at y 415, lower bone has a flat top at y 445. Capsule wraps both sides.
b = E(600, 440, 232, 108, FLUID, "none")                                              # synovial fluid in the cavity
b += P("M450 -10 V200 C450 260 392 290 392 345 C392 400 470 415 600 415 C730 415 808 400 808 345 C808 290 750 260 750 200 V-10 Z", BONE)
b += P("M393 345 C393 400 470 415 600 415 C730 415 807 400 807 345 L789 345 C789 388 720 397 600 397 C480 397 411 388 411 345 Z", CART, w=2.5)
b += P("M380 469 C460 456 740 456 820 469 C820 522 762 544 762 584 V810 H438 V584 C438 544 380 522 380 469 Z", BONE)
b += P("M381 469 C460 456 740 456 819 469 L819 487 C740 474 460 474 381 487 Z", CART, w=2.5)
b += P("M834 420 L716 440 L834 462 Z", DISC)                                           # articular disc (meniscus), right side
for s in (1, -1):                                                                     # capsule: fibrous membrane outside, synovial membrane inside
    X = lambda x: 600 + s * (x - 600)
    b += P(f"M{X(436)} 285 C{X(338)} 320 {X(326)} 555 {X(442)} 597", st=FIB, w=24)
    b += P(f"M{X(447)} 305 C{X(366)} 336 {X(356)} 540 {X(447)} 574", st=SYN, w=7)
    b += P(f"M{X(441)} -10 V286", st=PERI, w=6) + P(f"M{X(431)} 596 V810", st=PERI, w=6)  # periosteum on the shafts
b += P("M444 220 C300 300 298 600 434 672", st=LIG, w=15)                             # extracapsular ligament, left
TP = "M838 -10 C838 120 840 200 850 280 C868 400 870 470 862 560 C850 660 800 720 792 810"
b += P(TP, st=TEND, w=34) + P(TP, st="#C9A46A", w=2.5)
b += E(788, 190, 30, 72, "#DCEBF5", SYN, w=4)                                         # bursa between tendon and bone
hand("synovial", 1200, 800, b)


# ---- three structural classes ----------------------------------------------------------------------------------
def zig(x0, y0, y1, amp=16, step=34):
    pts, y, k = [], y0, 0
    while y < y1:
        pts.append(f"{x0 + (amp if k % 2 else -amp)} {y}")
        y += step
        k += 1
    return "L".join(pts + [f"{x0} {y1}"])


# fibrous: two skull plates meeting at a jagged suture
c = P(f"M40 70 H190 L{zig(190, 70, 350)[0:0]}" if False else "", "none")
left = f"M40 70 H190 L{zig(190, 70, 350)} L40 350 Z"
right = f"M360 70 H212 L{zig(212, 70, 350)} L360 350 Z"
c = P(left, BONE) + P(right, BONE) + P(f"M201 70 L{zig(201, 70, 350)}", st=FIB, w=12)
# cartilaginous: two vertebral bodies with a disc of fibrocartilage between
c += P("M470 60 H730 V170 C730 182 470 182 470 170 Z", BONE) + P("M470 250 C470 238 730 238 730 250 V360 H470 Z", BONE)
c += P("M462 172 C462 186 738 186 738 172 L738 248 C738 236 462 236 462 248 Z", DISC)
# synovial: two bone ends with a cavity and capsule
c += E(1000, 210, 130, 52, FLUID, "none")
c += P("M930 40 V120 C930 160 890 175 890 192 C890 212 940 214 1000 214 C1060 214 1110 212 1110 192 C1110 175 1070 160 1070 120 V40 Z", BONE)
c += P("M890 232 C940 226 1060 226 1110 232 C1110 252 1070 262 1070 290 V370 H930 V290 C930 262 890 252 890 232 Z", BONE)
c += P("M891 192 C891 212 940 214 1000 214 C1060 214 1109 212 1109 192 L1100 192 C1100 204 1060 205 1000 205 C940 205 900 204 900 192 Z", CART, w=2)
c += P("M891 232 C940 226 1060 226 1109 232 L1109 240 C1060 234 940 234 891 240 Z", CART, w=2)
for s in (1, -1):
    X = lambda x: 1000 + s * (x - 1000)
    c += P(f"M{X(928)} 140 C{X(858)} 160 {X(858)} 262 {X(930)} 285", st=FIB, w=14)
    c += P(f"M{X(934)} 152 C{X(876)} 170 {X(876)} 252 {X(934)} 272", st=SYN, w=4)
hand("classes", 1200, 420, c)


# ---- six synovial joint shapes ---------------------------------------------------------------------------------
def cell(i):
    return (i % 3) * 400, (i // 3) * 330


s6 = ""
x, y = cell(0)   # plane: two flat surfaces sliding
s6 += P(f"M{x+90} {y+70} H{x+310} V{y+150} H{x+90} Z", BONE) + P(f"M{x+90} {y+160} H{x+310} V{y+240} H{x+90} Z", BONE)
s6 += AR(x + 150, y + 290, x + 250, y + 290, 4, O) + AR(x + 250, y + 290, x + 150, y + 290, 4, O)
x, y = cell(1)   # hinge: a spool (cylinder) lying in a matching trough, like a door hinge
s6 += P(f"M{x+80} {y+215} C{x+80} {y+290} {x+320} {y+290} {x+320} {y+215} L{x+340} {y+215} V{y+300} H{x+60} V{y+215} Z", BONE)
s6 += P(f"M{x+110} {y+120} H{x+290} C{x+330} {y+120} {x+330} {y+240} {x+290} {y+240} H{x+110} Z", BONE) + E(x + 110, y + 180, 28, 60, BONE)
s6 += P(f"M{x+170} {y+20} V{y+122} M{x+230} {y+20} V{y+122}") + P(f"M{x+170} {y+20} H{x+230}")
s6 += P(f"M{x+360} {y+120} C{x+390} {y+160} {x+390} {y+210} {x+360} {y+250}", st=O, w=4) + AR(x + 366, y + 242, x + 358, y + 254, 4, O)
x, y = cell(2)   # pivot: a peg turning inside a ring, seen from above
s6 += C(x + 200, y + 160, 95, BONE) + C(x + 200, y + 160, 58, "#fff") + C(x + 200, y + 160, 46, BONE)
s6 += P(f"M{x+200} {y+160} m-60 -100 a120 120 0 0 1 120 0", st=O, w=4) + AR(x + 250, y + 55, x + 262, y + 63, 4, O)
x, y = cell(3)   # condyloid: an oval bump in an oval hollow
s6 += P(f"M{x+150} {y+30} V{y+120} C{x+100} {y+130} {x+90} {y+190} {x+200} {y+192} C{x+310} {y+190} {x+300} {y+130} {x+250} {y+120} V{y+30} Z", BONE)
s6 += P(f"M{x+70} {y+175} C{x+90} {y+225} {x+310} {y+225} {x+330} {y+175} V{y+290} H{x+70} Z", BONE)
s6 += AR(x + 40, y + 150, x + 40, y + 230, 4, O) + AR(x + 360, y + 230, x + 360, y + 150, 4, O)
x, y = cell(4)   # saddle: two saddles crossed
s6 += P(f"M{x+120} {y+30} V{y+120} C{x+160} {y+160} {x+240} {y+160} {x+280} {y+120} V{y+30} Z", BONE)
s6 += P(f"M{x+120} {y+300} V{y+190} C{x+160} {y+140} {x+240} {y+140} {x+280} {y+190} V{y+300} Z", BONE)
s6 += P(f"M{x+120} {y+190} C{x+110} {y+170} {x+120} {y+145} {x+130} {y+135}", st="#C9A46A", w=3)
s6 += AR(x + 330, y + 120, x + 330, y + 210, 4, O) + AR(x + 160, y + 315, x + 240, y + 315, 4, O)
x, y = cell(5)   # ball and socket: a ball in a cup
s6 += P(f"M{x+120} {y+200} C{x+120} {y+300} {x+280} {y+300} {x+280} {y+200} L{x+300} {y+200} C{x+300} {y+320} {x+100} {y+320} {x+100} {y+200} Z", BONE)
s6 += C(x + 200, y + 190, 78, BONE) + P(f"M{x+250} {y+130} L{x+330} {y+40} L{x+352} {y+60} L{x+268} {y+150} Z", BONE)
s6 += P(f"M{x+60} {y+120} a150 150 0 0 1 50 -80", st=O, w=4) + AR(x + 100, y + 48, x + 112, y + 38, 4, O)
s6 += AR(x + 40, y + 180, x + 40, y + 250, 4, O)
hand("six", 1200, 660, s6)


# ---- meniscus blood supply zones, top of the tibia -------------------------------------------------------------
m = P("M80 280 C80 120 260 70 440 110 C520 125 560 150 600 150 C640 150 680 125 760 110 C940 70 1120 120 1120 280 "
      "C1120 430 940 500 760 470 C680 455 640 430 600 430 C560 430 520 455 440 470 C260 500 80 430 80 280 Z", BONE)


def arc(cx, cy, rx, ry, a0, a1, color, w):
    """Stroke an elliptical arc from angle a0 to a1 (degrees, y down, increasing clockwise)."""
    p = lambda a: (cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    d = f"M{x0:.1f} {y0:.1f} A{rx} {ry} 0 {1 if a1 - a0 > 180 else 0} 1 {x1:.1f} {y1:.1f}"
    return P(d, st=K, w=w + 5).replace('stroke-linecap="round"', 'stroke-linecap="butt"') + P(d, st=color, w=w).replace('stroke-linecap="round"', 'stroke-linecap="butt"')


# medial meniscus (left in this view): a wide C, open toward the middle of the knee, split into three zones
for k, col in enumerate((RR, RW, WW)):
    m += arc(330, 285, 200 - k * 32, 150 - k * 32, 38, 322, col, 30)
# lateral meniscus (right): almost a closed O, one color
m += arc(880, 285, 165, 125, 200, 520, DISC, 56)
hand("meniscus", 1200, 560, m)


# ---- movement mind map: empty boxes ----------------------------------------------------------------------------
mm = node(470, 250, 260, 90)
for (bx, by), kids in (((90, 70), [(40, 200), (230, 200)]), ((870, 70), [(820, 200), (1010, 200)]),
                       ((90, 470), [(40, 360), (230, 360)]), ((870, 470), [(820, 360), (1010, 360)])):
    mm += P(f"M{600 + (-1 if bx < 600 else 1) * 130} {295} L{bx + 120} {by + 35 if by < 300 else by + 35}", w=3) + node(bx, by, 240, 70, "#fff")
mm = node(470, 250, 260, 90)
branches = [(70, 40), (890, 40), (70, 500), (890, 500)]
for bx, by in branches:
    cx, cy = bx + 120, by + 35
    mm += P(f"M600 295 L{cx} {cy}", w=3)
for bx, by in branches:
    mm += node(bx, by, 240, 70)
    for k in range(3):
        kx = bx + (-20 if bx < 600 else 20) + k * 0
        ky = by + (100 + k * 0 if by < 300 else -100)
    # three small leaf boxes under or over each branch
    for k in range(3):
        lx = bx - 40 + k * 110 if bx < 600 else bx - 30 + k * 110
        ly = by + 110 if by < 300 else by - 100
        mm += P(f"M{bx + 120} {by + (70 if by < 300 else 0)} L{lx + 50} {ly + (0 if by < 300 else 50)}", w=2.5) + node(lx, ly, 100, 50)
mm += node(470, 250, 260, 90)
hand("movemap", 1200, 610, mm)
