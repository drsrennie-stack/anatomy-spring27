"""Line-sketch figures for the L01 pictures: standing (front), supine and prone (side view).
Every figure is hand-plotted points joined with smooth curves. No photos and no 3D models."""
import random
K, OX, GRAY = "#1B1B1D", "#8B3A2E", "#8A8A90"


def curve(pts, close=False, jit=0, seed=1):
    """Smooth path through the points (Catmull-Rom). A point written (x, y, 1) is a sharp corner."""
    r = random.Random(seed)
    p = [(q[0] + r.uniform(-jit, jit), q[1] + r.uniform(-jit, jit), len(q) > 2) for q in pts]
    n = len(p)
    at = lambda i: p[i % n] if close else p[max(0, min(n - 1, i))]
    d = f"M{p[0][0]:.1f} {p[0][1]:.1f}"
    for i in range(n if close else n - 1):
        a, b, c, e = at(i - 1), at(i), at(i + 1), at(i + 2)
        c1 = (b[0], b[1]) if b[2] else (b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6)
        c2 = (c[0], c[1]) if c[2] else (c[0] - (e[0] - b[0]) / 6, c[1] - (e[1] - b[1]) / 6)
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {c[0]:.1f} {c[1]:.1f}"
    return d + (" Z" if close else "")


def ink(pts, close=False, w=3, fill="none", st=K, rough=True):
    """One firm pencil line plus a faint second pass, so it reads as a sketch."""
    s = f'<path d="{curve(pts, close)}" fill="{fill}" stroke="{st}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    if rough:
        s += f'<path d="{curve(pts, close, 1.3, 7)}" fill="none" stroke="{st}" stroke-width="{w * .4:.1f}" opacity=".55" stroke-linecap="round"/>'
    return s


def mir(pts):
    return [(-q[0],) + tuple(q[1:]) for q in pts]


def both(pts, **k):
    return ink(pts, **k) + ink(mir(pts), **k)


HEAD = [(0, 8), (22, 12), (37, 32), (40, 58), (37, 84), (27, 108), (12, 122), (0, 125)]
LIMB = [  # neck, shoulder, outer arm to the wrist
    (22, 114), (22, 136), (32, 148), (62, 160), (92, 168), (112, 184), (121, 208), (125, 242), (131, 282), (139, 320),
    (150, 352), (158, 388), (163, 424), (168, 452)]
HAND = [  # thumb out to the side, palm forward
    (168, 452), (178, 464), (194, 482), (205, 500), (203, 508), (194, 505), (183, 493), (181, 506), (184, 530), (183, 552), (177, 557), (173, 550),
    (171, 530), (171, 556), (167, 564), (161, 558), (160, 532), (158, 554), (153, 559), (148, 552), (149, 528), (145, 543), (140, 546), (136, 539),
    (139, 515), (140, 492), (147, 470), (146, 456)]
INNER = [(146, 456), (136, 424), (124, 388), (115, 356), (108, 322), (100, 286), (91, 252), (88, 236)]
SIDE = [(88, 236), (85, 272), (77, 316), (72, 350), (76, 384), (87, 418), (95, 452), (99, 492), (98, 540), (91, 590), (81, 634), (74, 664),
        (75, 692), (79, 726), (76, 764), (66, 806), (58, 838), (58, 852)]
FOOT = [(58, 852), (66, 866), (78, 880), (80, 888), (70, 892), (44, 892), (30, 889), (28, 876), (33, 860), (34, 846)]
LEGIN = [(34, 846), (31, 806), (24, 762), (20, 724), (23, 692), (26, 664), (22, 622), (14, 566), (6, 510), (0, 486)]


def body_d():
    half = LIMB + HAND[1:] + INNER[1:] + SIDE[1:] + FOOT[1:] + LEGIN[1:]
    return half


def front(shorts=True, fill="#fff", face=True, detail=True):
    """Standing in anatomical position, front view. Origin: top of head is (0,8), soles are y=892."""
    h = body_d()
    out = f'<path d="{curve(h)} L0 114 Z" fill="{fill}"/><path d="{curve(mir(h))} L0 114 Z" fill="{fill}"/>'
    sh = [(77, 392), (87, 418), (95, 452), (99, 492), (99, 530), (60, 540), (9, 530), (0, 486)]
    if shorts:
        for s in (sh, mir(sh)):
            out += f'<path d="{curve(s)} L0 396 Z" fill="#D8D8DC"/>'
        out += both([(9, 530), (60, 541), (99, 531)], w=2) + ink([(-78, 392), (-40, 398), (0, 400), (40, 398), (78, 392)], w=2)
        out += ink([(0, 400), (1, 440), (0, 486)], w=1.4, st=GRAY, rough=False)
    out += both(LIMB) + both(HAND, w=2.4, rough=False) + both(INNER) + both(SIDE) + both(FOOT, w=2.6) + both(LEGIN)
    # head
    H = HEAD + mir(HEAD[1:-1])[::-1]
    out += both([(39, 56), (46, 54), (47, 68), (41, 82), (37, 82)], w=2.2, fill=fill, rough=False)
    out += ink(H, close=True, fill=fill)
    hair = [(-40, 60), (-41, 36), (-26, 10), (0, 2), (26, 10), (41, 36), (40, 60), (35, 44), (26, 34), (4, 30), (-20, 34), (-35, 46)]
    out += ink(hair, close=True, w=2.2, fill="#C9C9CE")
    if face:
        out += both([(9, 60), (17, 56), (26, 60)], w=2.4, rough=False) + both([(10, 69), (17, 65), (25, 69), (17, 72), (10, 69)], w=1.6, rough=False)
        out += both([(3, 88), (7, 86), (6, 82)], w=1.6, rough=False) + ink([(-12, 101), (0, 104), (12, 101)], w=2.2, rough=False) + ink([(-5, 109), (0, 110), (5, 109)], w=1.3, st=GRAY, rough=False)
    if detail:
        g = dict(st=GRAY, w=1.8, rough=False)
        out += both([(8, 164), (34, 160), (70, 166), (92, 172)], **g) + both([(4, 262), (30, 272), (62, 266), (82, 242)], **g)
        out += ink([(0, 186), (1, 230), (0, 262)], **g) + ink([(-2, 356), (0, 362), (2, 356)], w=2.4, rough=False)
        out += both([(34, 650), (48, 640), (62, 650)], **g) + both([(38, 676), (49, 684), (61, 676)], **g)
        out += both([(117, 344), (129, 350), (141, 344)], **g) + both([(172, 472), (164, 484), (162, 500)], **g) + both([(142, 512), (156, 508), (176, 512)], **g)
        out += both([(150, 460), (160, 462), (168, 456)], **g)
        for x in (39, 47, 55, 63):
            out += both([(x, 884), (x + 1, 891)], **g)
    return out


# side views: (x, height above the table), feet left, head right, 0-840 long
SUP = [(14, 0), (6, 18), (4, 56), (8, 92), (14, 104), (24, 102), (30, 84), (40, 62), (54, 50), (92, 50), (150, 60), (206, 64), (238, 74), (262, 78), (288, 74), (334, 84), (390, 96),
       (430, 98), (470, 94), (520, 94), (566, 104), (612, 114), (648, 108), (676, 88), (702, 76), (716, 74), (724, 90), (732, 95), (740, 93), (745, 98), (751, 97), (756, 100), (765, 110), (773, 103),
       (780, 98), (794, 98), (812, 90), (830, 70), (835, 44), (822, 18), (798, 5), (770, 8), (746, 22), (722, 26), (694, 12), (650, 1), (598, 0), (540, 9), (492, 8), (446, 0), (400, 1), (344, 12), (276, 20),
       (212, 8), (150, 1), (96, 8), (52, 14), (32, 4)]
PRO = [(2, 2), (6, 18), (26, 38), (50, 56), (66, 60), (82, 52), (100, 44), (140, 58), (186, 68), (232, 60), (268, 52), (322, 66), (390, 88), (432, 106), (470, 104), (506, 88), (544, 82), (592, 96), (640, 106),
       (680, 98), (704, 84), (728, 80), (752, 92), (786, 98), (816, 86), (831, 62), (829, 36), (814, 18), (800, 12), (790, 11), (782, 2), (773, 8), (768, 7), (764, 12), (757, 9), (748, 11), (740, 22), (722, 30), (704, 26), (680, 10), (646, 0),
       (590, 2), (530, 12), (470, 10), (426, 4), (360, 4), (270, 0), (210, 8), (150, 10), (90, 8), (44, 4)]
ARM_S = [(664, 80), (640, 88), (606, 74), (550, 62), (500, 52), (460, 44), (424, 44), (396, 40), (366, 34), (362, 28), (372, 24), (398, 24), (424, 20), (460, 24), (500, 26), (556, 28), (616, 26), (652, 36), (672, 60)]
ARM_P = [(664, 84), (640, 92), (606, 82), (550, 70), (500, 60), (460, 50), (424, 48), (396, 46), (366, 42), (362, 36), (372, 31), (398, 30), (424, 26), (460, 30), (500, 34), (556, 38), (616, 38), (652, 46), (672, 66)]


def side(kind, fill="#fff"):
    """Lying figure, side view, table at y=0 (y runs up as negative). kind: 'supine' or 'prone'."""
    f = lambda pts: [(x, -y * 1.12) + tuple(r) for x, y, *r in pts]
    S = kind == "supine"
    pts = SUP if S else PRO
    out = ink(f(pts), close=True, fill=fill)
    cid = "c" + kind
    out += f'<clipPath id="{cid}"><path d="{curve(f(pts), True)}"/></clipPath><g clip-path="url(#{cid})">'
    out += f'<path d="{curve(f([(352, -9), (356, 50), (350, 130), (472, 130), (478, 50), (474, -9)]), False)} Z" fill="#D8D8DC" stroke="{K}" stroke-width="2"/>'
    if S:
        hair = [(806, 112), (800, 84), (786, 74), (780, 56), (764, 46), (756, 22), (744, 10), (760, -12), (850, -12), (860, 112)]
    else:
        hair = [(748, 130), (752, 88), (764, 70), (778, 62), (784, 46), (800, 36), (806, 20), (812, 0), (850, 0), (860, 130)]
    out += ink(f(hair), close=True, fill="#C9C9CE", w=2.2, rough=False) + '</g>'
    out += ink(f(pts), close=True)
    out += ink(f(ARM_S if S else ARM_P), close=True, fill=fill, w=2.6)
    g = dict(st=GRAY, w=1.8, rough=False)
    if S:
        out += ink(f([(766, 60), (774, 62), (778, 54), (772, 44), (764, 46)]), w=2.2, fill=fill, rough=False)
        out += ink(f([(777, 88), (784, 85), (781, 80)]), w=2, rough=False) + ink(f([(745, 97), (747, 88), (746, 84)]), w=2, rough=False)
        out += ink(f([(400, 40), (412, 38), (424, 30)]), **g) + ink(f([(384, 30), (404, 30)]), **g) + ink(f([(250, 68), (262, 62), (276, 66)]), **g) + ink(f([(44, 20), (52, 26), (60, 22)]), **g)
    else:
        out += ink(f([(764, 48), (772, 46), (776, 54), (770, 64), (762, 60)]), w=2.2, fill=fill, rough=False)
        out += ink(f([(792, 22), (799, 25), (796, 30)]), w=2, rough=False) + ink(f([(764, 11), (766, 20), (765, 24)]), w=2, rough=False)
        out += ink(f([(384, 37), (404, 37)]), **g) + ink(f([(258, 46), (270, 42), (280, 48)]), **g) + ink(f([(60, 46), (68, 44), (74, 38)]), **g) + ink(f([(604, 88), (640, 97), (662, 92)]), **g)
    return out


if __name__ == "__main__":
    g = lambda x, y, s, b: f'<g transform="translate({x},{y}) scale({s})">{b}</g>'
    b = g(300, 0, 1, front()) + g(600, 340, 1, side("supine")) + g(600, 740, 1, side("prone"))
    b += f'<path d="M580 340H1460M580 740H1460" stroke="{K}" stroke-width="2"/>'
    open("test.svg.html", "w").write(f'<!doctype html><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="1500" height="900"><rect width="1500" height="900" fill="#fff"/>{b}</svg>')
