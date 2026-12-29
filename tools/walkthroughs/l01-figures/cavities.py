"""Line drawings of the body cavities and serous membranes for L01. Used by draw.py (pictures) and closeups.py (number positions).

Each picture takes a list of numbers. The number sits in the white margin and a thin line runs to a dot on the structure."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from figkit import *
from figkit import G_
from sketch import LIMB, INNER, SIDE, LEGIN, SUP, curve, ink, mir, both, GRAY


def shape(pts, fill, w=3, st=K):
    return f'<path d="{curve(pts, True)}" fill="{fill}" stroke="{st}" stroke-width="{w}" stroke-linejoin="round"/>'


def lead(a, *pts):
    """White-edged line from the number at a to a dot on the structure (last point)."""
    d = "M" + " L".join(f"{x} {y}" for x, y in (a,) + pts)
    x, y = pts[-1]
    return P(d, w=7, st="#fff") + P(d, w=2.6) + C(x, y, 7, K, "#fff", 2.5)


def bracket(x, y1, y2, out):
    return P(f"M{x-16*out} {y1} L{x} {y1} L{x} {y2} L{x-16*out} {y2} M{x} {(y1+y2)/2} L{x+18*out} {(y1+y2)/2}", w=2.8)


# Dr. Rennie's drawings (cavity_art.py cuts them out of the sheet): pixel positions on the sheet -> positions in the picture
Z = .86
s_ = lambda x, y: (round(262 + (x - 200) * Z), round(10 + (y - 24) * Z))
f_ = lambda x, y: (round(835 + (x - 796) * Z), round(10 + (y - 24) * Z))
side_art = lambda: f'<image href="src-cav-side.png" x="262" y="10" width="{356*Z}" height="{978*Z}"/>'
front_art = lambda: f'<image href="src-cav-front.png" x="835" y="10" width="{684*Z}" height="{978*Z}"/>'
RX, LX, FL, FR = 620, 246, 780, 1440
LEADS = {
    77: ((RX, 78), s_(410, 120)), 78: ((RX, 372), s_(486, 430)),
    81: ((FL, 300), f_(1000, 300)), 82: ((FL, 184), f_(1140, 215)), 83: ((FL, 420), (900, 420), f_(1150, 350)),
    84: ((FL, 520), (930, 520), f_(1010, 477)), 86: ((FL, 620), f_(1090, 640)), 87: ((FL, 740), f_(1110, 850)),
}
BR = {76: (RX + 50, s_(0, 50)[1], s_(0, 842)[1], 1), 79: (LX, s_(0, 330)[1], s_(0, 960)[1], -1), 80: (FR, f_(0, 162)[1], f_(0, 440)[1], 1), 85: (FR, f_(0, 500)[1], f_(0, 922)[1], 1)}


def cavities(nums, side=True, front=True, shift=0, w=1500):
    """Returns (svg body, {number: (x, y)})."""
    b, at = "", {}
    if side:
        b += side_art()
    if front:
        b += front_art()
    for n in nums:
        if n in LEADS:
            b += lead(*LEADS[n])
            at[n] = LEADS[n][0]
        else:
            x, y1, y2, out = BR[n]
            b += bracket(x, y1, y2, out)
            at[n] = (x + 40 * out, (y1 + y2) / 2)
    return f'<g transform="translate({shift},0)">{b}</g>', {n: (x + shift, y) for n, (x, y) in at.items()}


# serous membranes ----------------------------------------------------------
WALL, FLUID, ORG = "#EBDDC6", "#D6E4EC", "#E9C9BF"


def sac(outer, inner):
    """One closed sac: outer = layer on the wall, inner = layer on the organ. Both lists start and end at the root of the organ."""
    d1, d2 = curve(outer), curve(inner[::-1])
    j1 = "L" + d2[1:]
    fill = f'<path d="{d1} {j1} Z" fill="{FLUID}"/>'
    a, c = outer[0], inner[0]
    e, h = outer[-1], inner[-1]
    ends = P(f"M{a[0]} {a[1]} L{c[0]} {c[1]} M{e[0]} {e[1]} L{h[0]} {h[1]}", w=7, st=O)
    return fill + ends + f'<path d="{d1}" fill="none" stroke="{O}" stroke-width="8"/><path d="{curve(inner)}" fill="none" stroke="{GOLD_}" stroke-width="8"/>'


GOLD_ = "#8A6A1F"


def serous(nums, general=True, pleura=True, shift=0):
    b, at = "", {}
    ring = lambda cx, cy, r, a0, a1, k=1.0: [(cx + r * math.cos(math.radians(a)), cy + r * k * math.sin(math.radians(a))) for a in [a0 + (a1 - a0) * i / 28 for i in range(29)]]
    if general:
        cx, cy = 440, 400
        b += E(cx, cy, 300, 292, WALL) + E(cx, cy, 236, 228, "#fff", w=0)
        b += P(f"M{cx+120} {cy-52} L{cx+232} {cy-52} L{cx+232} {cy+52} L{cx+120} {cy+52}Z", ORG, ORG)
        inn = ring(cx, cy, 160, 19, 341, .97)
        b += E(cx, cy, 158, 153, ORG, w=0) + sac(ring(cx, cy, 234, 13, 347, .97), inn)
        b += TX(cx + 6, cy + 10, "Organ", 34) + TX(cx, 154, "Body wall", 26, w=600) + TX(cx, 44, "Any serous membrane", 30)
    if pleura:
        o = [(1000, 452), (992, 520), (984, 600), (1010, 640), (1090, 652), (1180, 672), (1262, 716), (1284, 690), (1282, 600), (1268, 480), (1232, 350), (1170, 232), (1096, 166), (1040, 172), (1010, 220), (1000, 290), (1000, 352)]
        i = [(1030, 446), (1026, 510), (1022, 572), (1044, 598), (1110, 610), (1180, 630), (1236, 652), (1240, 600), (1226, 486), (1192, 366), (1140, 262), (1092, 208), (1056, 212), (1036, 250), (1030, 300), (1030, 358)]
        wall = [(960, 720), (1060, 712), (1180, 730), (1290, 770), (1336, 742), (1334, 600), (1318, 470), (1276, 330), (1204, 204), (1110, 122), (1030, 118), (960, 150)]
        b += f'<clipPath id="cw"><rect x="1004" y="90" width="400" height="700"/></clipPath><g clip-path="url(#cw)"><path d="{curve(wall)} Z" fill="{WALL}"/>' + ink(wall, rough=False) + "</g>"
        b += f'<path d="{curve(i)} Z" fill="{ORG}"/>' + sac(o, i)
        b += P("M930 96 L930 340 Q930 396 880 420 L880 452 Q950 446 968 420 Q1000 440 1060 446 L1060 408 Q986 398 986 340 L986 96Z", "#F5EFE2")
        b += "".join(P(f"M934 {y} H982", w=2.4, st=GRAY) for y in range(118, 350, 26))
        b += TX(1128, 470, "Lung", 34) + TX(958, 82, "Trachea", 24, w=600) + TX(1190, 44, "Example: the pleura", 30) + TX(1262, 176, "Chest wall", 24, w=600, a="start") + L(1256, 176, 1176, 200, w=2)
    L_ = {88: ((70, 260), (225, 316)), 89: ((70, 400), (281, 400)), 90: ((70, 540), (256, 480)),
          91: ((1430, 520), (1258, 536)), 92: ((1430, 390), (1254, 422)), 93: ((1430, 650), (1240, 600))}
    for n in nums:
        b += lead(*L_[n])
        at[n] = L_[n][0]
    return f'<g transform="translate({shift},0)">{b}</g>', {n: (x + shift, y) for n, (x, y) in at.items()}


def peritoneum(nums, shift=0):
    """Slice across the abdomen, front at the top: one membrane lines the wall, then turns and wraps the organ."""
    cx, cy, r = 750, 325, 88
    ring = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in [76 - 332 * i / 28 for i in range(29)]]
    wall = [(778, 548), (850, 508), (960, 474), (1060, 484), (1122, 462), (1140, 400), (1090, 282), (960, 206), (750, 176)]
    outer = wall + [(2 * cx - x, y) for x, y in wall[-2::-1]]
    b = E(cx, 420, 480, 325, WALL) + P(f"M{cx-26} 556 L{cx-20} 400 L{cx+20} 400 L{cx+26} 556Z", ORG, ORG)
    b += C(cx, cy, r - 3, ORG, ORG, 1) + sac(outer, ring) + P(f"M{cx-26} {cy} q8 -30 26 -24 q18 -8 28 20 q4 24 -16 30 q-30 8 -38 -26Z", "#fff", w=2.4)
    for m in (1, -1):
        kx = cx + m * 180
        b += G_(kx, 578, 1, f'<g transform="scale({m},1)">' + P("M10 -52 C40 -64 82 -40 80 2 C78 44 36 60 4 48 C-14 40 -6 22 -8 4 C-10 -16 -14 -40 10 -52Z", "#C98A78") + "</g>")
    b += E(cx, 610, 58, 42, "#F5EFE2") + P(f"M{cx-60} 664 L{cx-16} 646 L{cx+16} 646 L{cx+60} 664 L{cx+14} 672 L{cx} 716 L{cx-14} 672Z", "#F5EFE2")
    b += TX(cx, 138, "Front body wall", 24, w=600) + TX(cx, 780, "Back", 24, w=600) + TX(cx, 619, "Spine", 24, w=600) + TX(cx, 50, "The peritoneum in a slice across the abdomen", 30)
    leads = {100: ((90, 250), (428, 268)), 101: ((90, 370), (663, 337)), 102: ((90, 490), (470, 420)), 103: ((1410, 330), (812, 338)), 104: ((1410, 610), (975, 580))}
    at = {99: (330, 40)}
    for n in nums:
        if n in leads:
            b += lead(*leads[n])
            at[n] = leads[n][0]
    return f'<g transform="translate({shift},0)">{b}</g>', at


# name: (function, arguments, width, height, alt text)
PICS = {
    "cavities": (cavities, (range(76, 88),), 1500, 860, "Line drawings of the body cavities: side view on the left, front view on the right, with numbered lines"),
    "serous": (serous, (range(88, 94),), 1500, 800, "Line drawings of a serous membrane around an organ, and the pleura around a lung, with numbered lines"),
    "peritoneum": (peritoneum, (range(99, 105),), 1500, 800, "Line drawing of a slice across the abdomen, showing the peritoneum, one organ inside it and the kidneys behind it, with numbered lines"),
    "cav1": (cavities, ((76, 77, 78, 79), True, False, 260), 1500, 860, "Line drawing of the body cavities, side view, facing left, with four numbers"),
    "cav2": (cavities, ((80, 81, 82, 83), False, True, -300), 1500, 860, "Line drawing of the body cavities, front view, with the chest numbered"),
    "cav3": (cavities, ((84, 85, 86, 87), False, True, -300), 1500, 860, "Line drawing of the body cavities, front view, with the diaphragm and the cavity below it numbered"),
    "ser1": (serous, ((88, 89, 90), True, False, 330), 1500, 800, "Line drawing of a serous membrane around an organ, with three numbers"),
    "ser2": (serous, ((91, 92, 93), False, True, -390), 1500, 800, "Line drawing of the pleura around a lung, with three numbers"),
}


def draw_all():
    for name, (fn, a, w, h, _) in PICS.items():
        svg(name, w, h, fn(*a)[0])


def marks(name):
    fn, a, w, h, _ = PICS[name]
    return {n: {"img": name, "x": round(x / w * 100, 1), "y": round(y / h * 100, 1)} for n, (x, y) in fn(*a)[1].items()}


if __name__ == "__main__":
    draw_all()
