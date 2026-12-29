"""Tissue photos for the L03 walkthrough and packet: crops her slide and Loops images and paints out old arrows.
One clean photo per tissue (img/walk/l03/t-*.jpg, 1060 x 693). Numbers and arrows are added by build_walk.py.
Run: python3 closeups.py <folder with the Loops images, named tissues_sNN.jpg and tissues-2_sNN.jpg>"""
import os
import sys
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from photokit import line_mask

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
    "spread": (A(27), (36, 180, 666, 586), [(210, 92, 128, 176), (182, 485, 216, 485)], [(200, 425, 310, 500)]),
    "mast": (A(27), (726, 200, 1108, 450), [(832, 120, 832, 263), (1070, 333, 964, 333)], [(1060, 305, 1108, 360), (965, 318, 1000, 350)]),
    "areolar": (B(29), (573, 115, 1261, 565), [], []),
    "adipose": (B(33), (573, 134, 1262, 584), [], []),
    "reticular": (B(41), (573, 153, 1208, 568), [], []),
    "regular": (B(31), (573, 120, 1262, 570), [], []),
    "irregular": (B(43), (573, 130, 1262, 580), [], []),
    "elastic": (A(37), (500, 10, 1000, 335), [], []),
    "mesenchyme": (SL("ct-proper"), (350, 700, 668, 908), [], []),
    "mucous": (SL("ct-proper"), (1155, 615, 1740, 997), [], []),
    "hyaline": (B(61), (582, 60, 1253, 498), [], []),
    "elcart": (SL("cart-bone"), (1112, 240, 1470, 474), [], []),
    "fibrocart": (B(51), (573, 147, 1225, 573), [], []),
    "bone": (A(31), (584, 50, 1279, 504), [], []),
    "rbc": (A(35), (502, 415, 798, 608), [], []),
    "neut": (A(51), (496, 200, 1112, 602), [(423, 185, 702, 388)], []),
    "lymph": (A(53), (444, 202, 1010, 572), [(632, 163, 708, 308)], []),
    "mono": (A(47), (570, 90, 1130, 456), [(388, 113, 773, 209)], []),
    "eos": (A(35), (560, 330, 1005, 620), [(787, 229, 838, 485), (791, 229, 843, 485), (783, 229, 832, 480)], []),
    "baso": (A(45), (477, 200, 1037, 566), [(419, 231, 696, 358), (871, 68, 928, 272), (877, 68, 934, 272), (882, 68, 938, 268), (922, 236, 940, 262)], []),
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


for t in TILES:
    cv2.imwrite(f"{OUT}t-{t}.jpg", tile(t, 1060), [cv2.IMWRITE_JPEG_QUALITY, 86])
