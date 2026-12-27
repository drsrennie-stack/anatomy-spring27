"""Tissue photos for the L03 packet and walkthrough: crops her slide and Loops images, paints out old arrows,
lays them out in grids for the packet and one large picture per tissue for the screen.
Run: python3 closeups.py <folder with the Loops images, named tissues_sNN.jpg and tissues-2_sNN.jpg>"""
import os
import pprint
import sys
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from photokit import line_mask, paint_out, BLACK, WHITE

ROOT = os.path.join(HERE, "../../../")
LP, OUT = sys.argv[1], ROOT + "img/walk/l03/"
ASPECT = 1.53
SL = lambda n: ROOT + f"img/m1-tissues-{n}.jpg"
A = lambda n: f"{LP}/tissues_s{n:02d}.jpg"
B = lambda n: f"{LP}/tissues-2_s{n:02d}.jpg"

# name: (file, crop box, old straight arrows to paint out, boxes holding old dark letters to paint out)
TILES = {
    "alveoli": (B(23), (573, 100, 1262, 550), [], []),
    "duct": (B(21), (600, 110, 1200, 502), [], []),
    "columnar": (B(11), (573, 135, 1262, 585), [], []),
    "airway": (B(5), (573, 50, 1262, 500), [], []),
    "keratin": (A(3), (92, 36, 634, 390), [(480, 565, 506, 378)], []),
    "wetsquam": (B(17), (573, 57, 1262, 507), [], []),
    "sweat": (SL("epi-strat"), (1350, 92, 1822, 400), [], []),
    "stratcol": (SL("epi-strat"), (92, 640, 610, 978), [], []),
    "transitional": (B(3), (579, 40, 1040, 341), [], []),
    "spread": (A(27), (36, 180, 666, 586), [(210, 92, 128, 176)], [(200, 425, 310, 500)]),
    "mast": (A(27), (726, 200, 1108, 450), [(832, 120, 832, 263), (1066, 333, 968, 333)], [(1064, 310, 1108, 355)]),
    "areolar": (B(29), (573, 115, 1261, 565), [], []),
    "adipose": (B(33), (573, 134, 1262, 584), [], []),
    "reticular": (B(41), (573, 153, 1208, 568), [], []),
    "regular": (B(31), (573, 120, 1262, 570), [], []),
    "irregular": (B(43), (573, 130, 1262, 580), [], []),
    "elastic": (A(37), (484, 10, 1000, 347), [], []),
    "mesenchyme": (SL("ct-proper"), (350, 700, 668, 908), [], []),
    "mucous": (SL("ct-proper"), (1155, 615, 1740, 997), [], []),
    "hyaline": (B(61), (582, 60, 1253, 498), [], []),
    "elcart": (SL("cart-bone"), (1062, 240, 1470, 506), [], []),
    "fibrocart": (B(51), (573, 147, 1225, 573), [], []),
    "bone": (A(31), (584, 50, 1279, 504), [], []),
    "rbc": (A(35), (502, 415, 798, 608), [], []),
    "neut": (A(51), (496, 200, 1112, 602), [(423, 185, 702, 388)], []),
    "lymph": (A(53), (444, 202, 1010, 572), [(632, 163, 708, 308)], []),
    "mono": (A(47), (570, 90, 1130, 456), [(388, 113, 773, 209)], []),
    "eos": (A(35), (560, 330, 1005, 620), [(787, 229, 835, 473)], []),
    "baso": (A(45), (477, 200, 1037, 566), [(419, 231, 696, 358), (871, 68, 928, 272)], []),
}
cache = {}


def tile(name, w):
    if name not in cache:
        f, (x0, y0, x1, y1), lines, letters = TILES[name]
        im = cv2.imread(f)
        m = np.zeros(im.shape[:2], np.uint8)
        if lines:
            m = line_mask(im, lines, 9)
        for a, b, c, d in letters:
            dark = (im[b:d, a:c].max(axis=2) < 105).astype(np.uint8) * 255
            m[b:d, a:c] |= cv2.dilate(dark, np.ones((7, 7), np.uint8))
        if m.any():
            im = cv2.inpaint(im, m, 7, cv2.INPAINT_TELEA)
        cache[name] = im[y0:y1, x0:x1]
    s = cache[name]
    return cv2.resize(s, (w, round(w / ASPECT)), interpolation=cv2.INTER_AREA if s.shape[1] > w else cv2.INTER_CUBIC)


def arrow(im, a, b, k):
    a, b = np.array(a, float), np.array(b, float)
    v = (b - a) / np.hypot(*(b - a))
    n = np.array([-v[1], v[0]])
    head = lambda g: np.int32([b + g * v, b - (17 * k + g) * v + (7.5 * k + g) * n, b - (17 * k + g) * v - (7.5 * k + g) * n])
    e = b - 13 * k * v
    for col, w, g in ((WHITE, 7 * k, 2.6 * k), (BLACK, 3 * k, 0)):
        cv2.line(im, tuple(map(int, a)), tuple(map(int, e)), col, int(round(w)), cv2.LINE_AA)
        cv2.fillPoly(im, [head(g)], col, cv2.LINE_AA)


IMAGES, MARKS, WALK_IMAGES, WALK_MARKS = {}, {}, {}, {}
SPECS = {}


def grid(key, cols, rows, alt, images, marks, w, side, gap):
    """rows: list of (tile, number for the whole picture or None, [(number, side, tail y, (tip x, tip y))]); tips are fractions of the tile."""
    h = round(w / ASPECT)
    cw, ch = w + 2 * side, h + gap
    nr = (len(rows) + cols - 1) // cols
    im = np.full((ch * nr, cw * cols, 3), 255, np.uint8)
    H, W = im.shape[:2]
    num = lambda n, x, y: marks.__setitem__(n, {"img": key, "x": round(x / W * 100, 1), "y": round(y / H * 100, 1)})
    for i, (t, whole, det) in enumerate(rows):
        x0, y0 = i % cols * cw + side, i // cols * ch + gap // 2
        im[y0:y0 + h, x0:x0 + w] = tile(t, w)
        cv2.rectangle(im, (x0 - 1, y0 - 1), (x0 + w, y0 + h), (150, 150, 150), 1)
        if whole:
            num(whole, x0 - side * .5, y0 + side * .36)
        for n, sd, ty, (tx, tip) in det:
            a = (x0 - side * .5 if sd == "l" else x0 + w + side * .5, y0 + ty * h)
            arrow(im, a, (x0 + tx * w, y0 + tip * h), w / 560)
            num(n, *a)
    fn = f"{key}.jpg"
    cv2.imwrite(OUT + fn, im, [cv2.IMWRITE_JPEG_QUALITY, 86])
    images[key] = (fn, W, H, alt)


def topic(key, alt, rows, cols=2):
    grid(key, cols, rows, alt, IMAGES, MARKS, 620 if cols == 2 else 430, 90, 50)
    for t, whole, det in rows:
        grid(f"one-{t}", 1, [(t, whole, det)], alt.split(":")[0], WALK_IMAGES, WALK_MARKS, 1040, 110, 60)


topic("grid-simple", "Tissue photos: four epithelia, each with a number", [("alveoli", 8, []), ("duct", 9, []), ("columnar", 10, []), ("airway", 11, [])])
grid("top", 2, [("columnar", None, [(12, "l", .12, (.525, .12)), (14, "r", .62, (.60, .42))]), ("airway", None, [(13, "l", .14, (.33, .115))])],
     "Tissue photos with arrows at three structures on the surface of an epithelium", IMAGES, MARKS, 620, 90, 50)
grid("one-top", 1, [("columnar", None, [(12, "l", .12, (.525, .12)), (14, "r", .62, (.60, .42))])], "Epithelium photo with arrows at two structures", WALK_IMAGES, WALK_MARKS, 1040, 110, 60)
grid("one-cilia", 1, [("airway", None, [(13, "l", .14, (.33, .115))])], "Epithelium photo with an arrow at the surface", WALK_IMAGES, WALK_MARKS, 1040, 110, 60)
topic("grid-strat", "Tissue photos: layered epithelia, each with a number", [("keratin", 15, [(16, "r", .22, (.8, .3))]), ("wetsquam", 17, []), ("sweat", 18, []), ("stratcol", 19, []), ("transitional", 20, [])])
topic("ctparts", "Tissue photos: fibers and cells of connective tissue with numbered arrows",
      [("spread", None, [(31, "l", .72, (.13, .78)), (32, "r", .2, (.77, .4)), (33, "l", .4, (.25, .42)), (34, "r", .78, (.72, .67))]), ("mast", None, [(35, "r", .5, (.64, .5))])])
topic("ctloose", "Tissue photos: three connective tissues, each with a number", [("areolar", 39, []), ("adipose", 40, []), ("reticular", 41, [])])
topic("ctdense", "Tissue photos: connective tissues packed with fibers, each with a number", [("regular", 42, []), ("irregular", 43, []), ("elastic", 44, [])])
topic("embryo", "Tissue photos: two connective tissues of the embryo, each with a number", [("mesenchyme", 45, []), ("mucous", 46, [])])
topic("grid-cart", "Tissue photos: three kinds of cartilage", [("hyaline", 47, [(48, "r", .1, (.86, .12)), (49, "r", .62, (.76, .62))]), ("elcart", 50, []), ("fibrocart", 51, [])])
topic("bone", "Photo of ground bone with numbered arrows", [("bone", 52, [(53, "r", .2, (.62, .33)), (54, "l", .62, (.42, .56)), (55, "r", .6, (.68, .62))])], cols=1)
topic("blood", "Blood smear photos with numbered arrows",
      [("rbc", None, [(56, "l", .3, (.3, .45)), (57, "r", .7, (.6, .7))]), ("neut", 58, []), ("lymph", 59, []), ("mono", 60, []), ("eos", 61, []), ("baso", 62, [(63, "r", .2, (.82, .24))])], cols=3)

with open(os.path.join(HERE, "../l03_closeups.py"), "w") as f:
    f.write('"""Made by l03-figures/closeups.py. Tissue photos, packet number positions and on-screen close-ups."""\n')
    for k in ("IMAGES", "MARKS", "WALK_IMAGES", "WALK_MARKS"):
        f.write(k + " = " + pprint.pformat(globals()[k], width=170) + "\n")
