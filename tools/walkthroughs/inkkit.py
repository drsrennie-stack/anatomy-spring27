"""Ink-drawing parts that stay easy to tell apart in black and white: each tissue part has its own shape, weight and pattern.
hand2() writes every figure twice: name.jpg in color for the screen and name-bw.jpg in true black and white for the packet."""
import math
import random

import figkit
from figkit import *

rnd = random.Random(11)
# color on screen -> tone on paper. Nuclei are always the darkest part of a cell, cytoplasm is always white.
BW = {"#E9A79B": "#ffffff", "#F3DDD5": "#E6E6E8", "#F2DFB0": "#ffffff", "#F3DDD6": "#ffffff", "#B9A8C9": "#3A3A3C", "#241B2E": "#ffffff", "#FBF3E4": "#ffffff", "#C9A46A": "#4A4A4C", "#7C5E2C": "#ffffff",
      "#D8A79B": "#6E6E70", "#B5382B": "#1B1B1D", "#F6D5CF": "#ffffff", "#5A4A6E": "#1B1B1D", "#3E6B4E": "#8A8A8C", "#8B3A2E": "#1B1B1D",
      "#EFE2C2": "#ffffff", "#E3B7AA": "#A6A6A8", "#E8C46A": "#1B1B1D", "#EAF0E6": "#ffffff", "#CFE0EA": "#ffffff", "#F6E3A6": "#ffffff",
      "#BFD3E3": "#ffffff", "#E9A79A": "#8E8E90", "#F2DFA0": "#D2D2D4", "#EADFEA": "#ffffff", "#D8C4D8": "#D2D2D4", "#F6F0E4": "#ffffff",
      "#E8B7AC": "#D2D2D4", "#A85C4E": "#1B1B1D", "#C98B7C": "#8E8E90", "#B8705F": "#6E6E70", "#D98C80": "#A6A6A8", "#E9C9BE": "#D2D2D4",
      "#F9EDE8": "#ffffff", "#7E2118": "#1B1B1D", "#8E7AA6": "#4A4A4C", "#6B4E8E": "#3A3A3C", "#E6DEEE": "#ffffff", "#DCD3EA": "#ffffff",
      "#E6D3C4": "#ffffff", "#FFF6D8": "#ffffff", "#D9C3D8": "#4A4A4C", "#3E6B9E": "#1B1B1D", "#D9A89C": "#4A4A4C", "#F4EBD8": "#ffffff",
      "#DCE8EE": "#E6E6E8", "#A3447F": "#3A3A3C", "#A3264F": "#1B1B1D", "#E3A08F": "#1B1B1D", "#6B6A3A": "#1B1B1D", "#FFF9EC": "#ffffff",
      "#E2EEF4": "#ffffff", "#F2C1B6": "#ffffff", "#8B5A4A": "#1B1B1D", "#C9584B": "#8E8E90", "#EBB9AD": "#C4C4C6", "#8A8A90": "#8A8A8C",
      "#D9B7DD": "#D2D2D4", "#CFE3EE": "#ffffff", "#A9B58A": "#8E8E90", "#E4E9D2": "#ffffff", "#EAF0F4": "#ffffff", "#F0B7A6": "#D2D2D4"}
DEFS = ('<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="5" cy="6" r="2" fill="#1B1B1D"/><circle cx="16" cy="16" r="2" fill="#1B1B1D"/></pattern>'
        '<pattern id="fine" width="11" height="11" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.5" fill="#1B1B1D"/><circle cx="8.5" cy="8.5" r="1.5" fill="#1B1B1D"/></pattern>'
        '<pattern id="hatch" width="11" height="11" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V11" stroke="#1B1B1D" stroke-width="3"/></pattern>'
        '<pattern id="wave" width="60" height="28" patternUnits="userSpaceOnUse"><path d="M6 10 q8 -7 16 0 t16 0" fill="none" stroke="#3E6B9E" stroke-width="2.5"/></pattern>')


def hand2(name, w, h, body, text=""):
    import re
    hand(name, w, h, f"<defs>{DEFS}</defs>" + body, text)
    s = open(name + ".svg.html").read()
    open(name + "-bw.svg.html", "w").write(re.sub(r"#[0-9A-Fa-f]{6}", lambda m: BW.get(m.group(0).upper(), m.group(0)) if m.group(0).upper() in UP else m.group(0), s))


BW = {k.upper(): v for k, v in BW.items()}
UP = set(BW)
CELL, NUC, COL, RED, LUM, DOT = "#F3DDD6", "#B9A8C9", "#EBB9AD", "#B5382B", "#F6D5CF", "#241B2E"


def pat(d, base, p, w=3, st=K):
    """A shape with a base tone and a pattern on top."""
    return P(d, base, "none", 0) + P(d, f"url(#{p})", st, w)


def raw(d, st, w, x=""):
    return f'<path d="{d}" fill="none" stroke="{st}" stroke-width="{w}" {x}/>'


def coll(d, w=18):
    """Collagen: a thick rope with cross bands."""
    return raw(d, K, w + 6, 'stroke-linecap="round"') + raw(d, COL, w, 'stroke-linecap="round"') + raw(d, K, w, 'stroke-dasharray="2.5 11"')


def elas(d, w=4):
    """Elastic: one thin solid black line."""
    return P(d, w=w)


def net(x, y, w, h, c=34, sw=3):
    """Reticular: a fine branching net, like chicken wire drawn by hand."""
    o, r = "", c * .56
    J = {}
    def pt(a, b):
        k = (round(a / 6), round(b / 6))
        for dk in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            if (k[0] + dk[0], k[1] + dk[1]) in J:
                return J[k[0] + dk[0], k[1] + dk[1]]
        J[k] = (min(max(a + rnd.uniform(-5, 5), x), x + w), min(max(b + rnd.uniform(-5, 5), y), y + h))
        return J[k]
    seen = set()
    j, cy = 0, y + r
    while cy - r * .4 < y + h:
        cx = x + (j % 2) * r * .87
        while cx < x + w + r:
            v = [pt(cx + r * math.cos(t), cy + r * math.sin(t)) for t in [math.pi / 6 + q * math.pi / 3 for q in range(6)]]
            for a, b in zip(v, v[1:] + v[:1]):
                edge = any(abs(a[q] - e) < 1 and abs(b[q] - e) < 1 for q, e in ((0, x), (0, x + w), (1, y), (1, y + h)))
                if a != b and not edge and (b, a) not in seen and (a, b) not in seen:
                    seen.add((a, b))
                    o += P(f"M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}", w=sw)
            cx += r * 1.74
        cy += r * 1.5
        j += 1
    return o


def nucl(x, y, a, b, rot=0):
    return f'<g transform="rotate({rot} {x} {y})">' + E(x, y, a, b, NUC, w=2.5) + C(x - a * .2, y - b * .15, max(2.4, min(a, b) * .2), DOT, "none", 0) + "</g>"


def fb(x, y, s=1, rot=0):
    """Fibroblast: long thin spindle."""
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">' + P("M-92 6 C-62 2 -46 -20 0 -21 C42 -20 58 -4 94 -10 C62 6 44 21 2 21 C-40 21 -60 10 -92 6 Z", CELL, w=3.5) + nucl(0, 0, 26, 11) + "</g>"


def rbc(x, y, r=20):
    return C(x, y, r, "#D98C80", K, 2.5) + C(x, y, r * .42, LUM, "none", 0)


def neu(x, y, s=1, rot=0):
    """White blood cell: round, with a dark nucleus in three linked lobes."""
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">' + C(0, 0, 40, "#fff", K, 3.5) + C(0, 0, 38, "url(#fine)", "none", 0) + P("M-16 -12 L14 -14 L6 16", w=8, st=NUC) + "".join(C(a, b, r, NUC, K, 2) for a, b, r in ((-16, -11, 12), (15, -13, 11), (5, 17, 12))) + "</g>"


def macro(x, y, s=1):
    """Macrophage: big, ragged edge with reaching arms, kidney-shaped nucleus, swallowed bacteria."""
    o = f'<g transform="translate({x},{y}) scale({s})">'
    d = "M-96 -40 C-80 -74 -50 -58 -34 -84 C-20 -112 4 -96 10 -76 C30 -92 66 -96 66 -64 C70 -46 104 -58 118 -34 C126 -12 92 -8 94 12 C98 34 122 44 100 66 C80 80 58 56 40 78 C20 104 -8 92 -18 72 C-40 84 -74 92 -84 64 C-90 44 -62 34 -78 14 C-92 0 -112 -14 -96 -40 Z"
    o += P(d, CELL, w=4) + P(d, "url(#dots)", "none", 0)
    o += P("M-22 -50 C6 -70 50 -52 44 -16 C36 4 18 -8 14 -20 C6 -32 -14 -14 -28 -24 C-36 -34 -32 -44 -22 -50 Z", NUC, w=3)
    for a, b, r in ((-52, 32, 21), (6, 44, 22), (62, 26, 19)):
        o += C(a, b, r, "#fff", K, 3) + "".join(P(f"M{a + u} {b + v} l9 -6", w=6) for u, v in ((-10, -3), (0, 9)))
    return o + "</g>"


def bact(x, y, rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot})">' + P("M-11 0 H11", w=11) + "</g>"


def plasma(x, y, s=1):
    """Plasma cell: egg shape, nucleus pushed to one end with a clock-face pattern, packed rough ER."""
    o = f'<g transform="translate({x},{y}) scale({s})">' + P("M-104 4 C-104 -46 -52 -70 6 -68 C70 -66 104 -40 104 0 C104 42 66 68 4 68 C-54 68 -104 50 -104 4 Z", CELL, w=4)
    o += "".join(P(f"M{-88 + i * 15} {-26 - i * 4.5} Q{-104 + i * 17} 2 {-88 + i * 15} {28 + i * 4.5}", w=2.6) for i in range(6))
    o += C(48, 0, 43, "#fff", K, 3.5) + C(48, 0, 9, NUC, "none", 0)
    for i in range(8):
        t = i * math.pi / 4
        o += P(f"M{48 + 41 * math.cos(t - .23):.1f} {41 * math.sin(t - .23):.1f} L{48 + 20 * math.cos(t):.1f} {20 * math.sin(t):.1f} L{48 + 41 * math.cos(t + .23):.1f} {41 * math.sin(t + .23):.1f} Z", NUC, "none", 0)
    return o + "</g>"


def anti(x, y, rot=0, s=1):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">' + P("M0 20 V0 L-14 -17 M0 0 L14 -17", w=6.5, st="#8B3A2E") + "</g>"


def fat(x, y, r, a=40):
    """Adipocyte: one empty droplet, thin rim, nucleus flattened against the edge."""
    t = math.radians(a)
    o = C(x, y, r, CELL, K, 4) + C(x, y, r - 9, "#FFF6D8", K, 2)
    o += E(round(x + (r - 7) * math.cos(t)), round(y + (r - 7) * math.sin(t)), 9, r * .3, NUC, K, 2.5, rot=a)
    return o + P(f"M{x - r * .55:.0f} {y - r * .28:.0f} Q{x - r * .4:.0f} {y - r * .58:.0f} {x - r * .08:.0f} {y - r * .62:.0f}", w=3)


def mast(x, y, s=1):
    """Mast cell: packed with black granules, pale nucleus in the middle."""
    o = f'<g transform="translate({x},{y}) scale({s})">' + E(0, 0, 66, 48, CELL, w=4)
    for i, (r1, r2, n) in enumerate(((56, 39, 19), (43, 29, 14), (31, 21, 9))):
        o += "".join(C(round(r1 * math.cos(q * 2 * math.pi / n + i), 1), round(r2 * math.sin(q * 2 * math.pi / n + i), 1), 5.4, "#6B4E8E", "none", 0) for q in range(n))
    return o + E(0, 0, 20, 13, "#fff", K, 3) + "</g>"


def wall(pts, th=15, skip=()):
    """A row of flat lining cells (endothelium or mesothelium) along a line of points, dark nuclei bulging in the middle."""
    o = ""
    for i, ((a, b), (c, d)) in enumerate(zip(pts, pts[1:])):
        if i in skip:
            continue
        mx, my, r = (a + c) / 2, (b + d) / 2, math.degrees(math.atan2(d - b, c - a))
        L_ = math.hypot(c - a, d - b) / 2
        o += f'<g transform="translate({mx:.0f},{my:.0f}) rotate({r:.0f})">' + P(f"M{-L_:.0f} 0 Q{-L_ * .5:.0f} {-th * .35:.0f} 0 {-th} Q{L_ * .5:.0f} {-th * .35:.0f} {L_:.0f} 0 Q{L_ * .5:.0f} {th * .5:.0f} 0 {th * .6} Q{-L_ * .5:.0f} {th * .5:.0f} {-L_:.0f} 0 Z", CELL, w=3) + E(0, -2, min(20, L_ * .4), th * .5, NUC, w=2) + "</g>"
    return o


def tubev(x, y, r=34):
    """A small vessel cut across: ring of lining cells with red cells inside."""
    return C(x, y, r, LUM, K, 9) + C(x, y, r, "none", CELL, 3.5) + "".join(E(round(x + r * math.cos(t)), round(y + r * math.sin(t)), 5, 11, NUC, K, 1.5, rot=math.degrees(t)) for t in (.6, 3.4)) + rbc(x - r * .28, y - r * .12, r * .36) + rbc(x + r * .32, y + r * .3, r * .32)


def strat(x, y, w, n=5, ker=True):
    """Stratified squamous: cubes at the bottom, flatter toward the top, then dead flakes with no nuclei. y is the bottom."""
    o, c = "", w / n
    for i in range(n):
        o += P(f"M{x + i * c:.0f} {y} V{y - 44} Q{x + i * c + c / 2:.0f} {y - 54} {x + i * c + c:.0f} {y - 44} V{y} Z", CELL, w=3) + nucl(round(x + i * c + c / 2), y - 24, 13, 14)
    yy = y - 46
    for h, k in ((32, 0), (24, 1), (15, 0), (11, 1)):
        off = c * .5 if not k else 0
        cc = c * (1 if h > 20 else 1.25)
        q = x - off
        while q < x + w - 1:
            a, b = max(q, x), min(q + cc, x + w)
            if b - a > 8:
                o += P(f"M{a:.0f} {yy} L{a:.0f} {yy - h * .55:.0f} L{a + (b - a) * .25:.0f} {yy - h} H{a + (b - a) * .75:.0f} L{b:.0f} {yy - h * .55:.0f} L{b:.0f} {yy} Z", CELL, w=2.6)
                if b - a > c * .7:
                    o += E(round((a + b) / 2), round(yy - h * .5), 11 if h > 20 else 13, max(2.6, h * .25), NUC, K, 1.5)
            q += cc
        yy -= h
    if ker:
        for r in range(5):
            q = x - (r % 2) * 40
            while q < x + w - 5:
                a, b = max(q, x), min(q + 84, x + w)
                o += P(f"M{a:.0f} {yy - 5} Q{(a + b) / 2:.0f} {yy - 14} {b:.0f} {yy - 5} Q{(a + b) / 2:.0f} {yy + 4} {a:.0f} {yy - 5} Z", "#D9B7DD", w=2.6)
                q += 84
            yy -= 11
    return o, yy


def bmem(x, y, w):
    return P(f"M{x - 6} {y} H{x + w + 6}", st="#C9A46A", w=12)


def goblet(x, y, w, h):
    """Goblet cell: a cup of mucus on a thin stem, spilling out at the top."""
    return P(f"M{x} {y} H{x + w} V{y + h} H{x} Z", CELL, w=3) + pat(f"M{x + 4} {y + 2} C{x - 2} {y + h * .3:.0f} {x + 6} {y + h * .52:.0f} {x + w * .4:.0f} {y + h * .6:.0f} H{x + w * .6:.0f} C{x + w - 6} {y + h * .52:.0f} {x + w + 2} {y + h * .3:.0f} {x + w - 4} {y + 2} C{x + w * .8:.0f} {y - 26} {x + w * .2:.0f} {y - 26} {x + 4} {y + 2} Z", "#E4E9D2", "fine", 3.5) + nucl(round(x + w / 2), round(y + h * .8), 9, 13)


def brush(x, y, h, n=9):
    """Ground substance: a feathery proteoglycan."""
    return P(f"M{x} {y} q14 {h * .25:.0f} 0 {h * .5:.0f} t0 {h * .5:.0f}", w=4, st="#3E6B9E") + "".join(P(f"M{x + 5} {y + 8 + i * (h - 14) / n:.0f} l24 -9 M{x - 1} {y + 8 + i * (h - 14) / n:.0f} l-22 -9", w=2.4, st="#3E6B9E") for i in range(n))
