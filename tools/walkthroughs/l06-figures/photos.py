"""Bone photos for the L06 packet and walkthrough: her Loops and slide images with the old arrows and letters painted out.
Run: python3 photos.py <folder holding boneaxial2/, bone/ and tissues-2/ from the Loops image sets>"""
import os
import sys
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "../../../")
LP, OUT = sys.argv[1], ROOT + "img/walk/l06/"
read = lambda f: cv2.imread(os.path.join(LP, f))
save = lambda n, im: (cv2.imwrite(OUT + n + ".jpg", im, [cv2.IMWRITE_JPEG_QUALITY, 88]), print(n, im.shape[1], im.shape[0]))
big = lambda im, k=2: cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)


def clean(im, lines=(), boxes=(), width=4):
    """lines: (x1, y1, x2, y2[, width]) in image pixels; boxes: (x0, y0, x1, y1)."""
    m = np.zeros(im.shape[:2], np.uint8)
    for ln in lines:
        p = [int(round(v)) for v in ln[:4]]
        cv2.line(m, tuple(p[:2]), tuple(p[2:]), 255, ln[4] if len(ln) > 4 else width)
    for x0, y0, x1, y1 in boxes:
        m[int(y0):int(y1), int(x0):int(x1)] = 255
    out = cv2.inpaint(im, m, 4, cv2.INPAINT_TELEA)
    return out


def heal_across(im, lines, dy=8, w=10):
    """Short horizontal leader lines that cross the bone's outline: cover them with the strip just above, so the outline stays."""
    out = im.copy()
    for x0, y, x1, _ in lines:
        x0, x1, y = int(x0) - 2, int(x1) + 3, int(round(y))
        out[y - w // 2:y + w // 2 + 1, x0:x1] = im[y - w // 2 - dy - 1:y + w // 2 - dy, x0:x1]
    return out


# the lab model: her two slides differ only in their black arrows, so the lighter pixel of each pair is the clean model
save("model", big(np.maximum(read("boneaxial2/s10.jpg"), read("boneaxial2/s52.jpg"))[4:716, 195:1040]))

# the long bone: top half from s42 (larger), lower half from s04, joined just above the yellow marrow
top, low = read("boneaxial2/s42.jpg"), read("boneaxial2/s04.jpg")
z = lambda x0, y0, k, *L: [(x0 + a / k, y0 + b / k, x0 + c / k, y0 + d / k) for a, b, c, d in L]
top = clean(top, z(440, 0, 2.5, (636, 48, 716, 48), (412, 272, 556, 412), (378, 390, 504, 504), (366, 522, 466, 602), (500, 6, 524, 6)))
top = heal_across(top, z(440, 0, 2.5, (292, 872, 430, 872), (394, 992, 424, 992), (342, 1532, 406, 1532), (316, 1646, 408, 1646)))
# the black arrows sit mostly on white paper: blank them outside the bone, then repair the edge they touch
gray = top.max(axis=2)
dark = ((gray < 95) * 255).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(dark, connectivity=8)
arrows = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 350 and st[i, 0] > 600]).astype(np.uint8) * 255
arrows = cv2.dilate(arrows, np.ones((7, 7), np.uint8))
arrows[:, :600] = 0
top = cv2.inpaint(top, arrows, 4, cv2.INPAINT_TELEA)
top[:, 780:] = 255
low = heal_across(low, z(490, 320, 4, (426, 68, 482, 68), (404, 167, 484, 167), (390, 293, 488, 293), (430, 560, 494, 560), (318, 1488, 618, 1488)), dy=4, w=6)
low = clean(low, z(490, 320, 4, (312, 293, 388, 293), (300, 562, 430, 562), (176, 1546, 210, 1546)), [(530, 602, 538, 616)], width=3)
low[:, 700:] = 255
K = 1 / .5465
low = cv2.resize(low, None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC)
YT, YL = 600, int(round(329.6 * K))
dx = int(round(583 * K - 551.6))
H = YT + low.shape[0] - YL
bone = np.full((H, 380, 3), 255, np.uint8)
bone[:YT] = top[:YT, 420:800]
bone[YT:] = low[YL:, 420 + dx:800 + dx]
# paper: faint smears outside the bone go back to white (flood in from the page edge)
mask = np.zeros((H + 2, 382), np.uint8)
for y in range(0, H, 6):
    for x in (0, 379):
        if bone[y, x].min() > 215:
            cv2.floodFill(bone, mask, (x, y), (255, 255, 255), (16,) * 3, (16,) * 3, cv2.FLOODFILL_FIXED_RANGE | 8)
# where the black arrows crossed the outline: redraw the edge (points read off the saved picture) and blank what is outside it
edge = lambda P: np.array([((x - 434) / 1.9737, y / 1.9737) for x, y in P])
HEAD = edge([(930, 9), (965, 14), (1000, 28), (1028, 48), (1052, 75), (1070, 103), (1083, 135), (1088, 170), (1086, 205), (1075, 236), (1050, 270)])
NECK = edge([(935, 279), (905, 304), (880, 332), (860, 362), (845, 392), (829, 430), (815, 470), (808, 500), (804, 540)])
cv2.circle(bone, tuple(int(v) for v in (edge([(1062, 98)])[0])), 9, tuple(int(v) for v in bone[78, 296]), -1, cv2.LINE_AA)
for E_, far in ((HEAD, [(1190, 270), (1190, 0), (930, 0)]), (NECK, [(1000, 540), (1000, 300), (945, 290)])):
    cv2.fillPoly(bone, [np.int32(np.vstack([E_, edge(far)]) * 16)], (255, 255, 255), cv2.LINE_AA, 4)
    cv2.polylines(bone, [np.int32(E_ * 16)], False, (118, 112, 104), 1, cv2.LINE_AA, 4)
for x, y, w, h in ((540, 266, 9, 24), (594, 448, 12, 24), (434 + 36, 2180, 20, 60)):
    a, b = edge([(x, y)])[0]
    bone[int(b):int(b + h / 1.97), int(a):int(a + w / 1.97)] = 255
# the bone lies on its side (proximal end to the left) so it prints large enough to read
lay = lambda im: cv2.rotate(im, cv2.ROTATE_90_COUNTERCLOCKWISE)
save("longbone", big(lay(bone)))
save("longtop", big(lay(bone[:700]), 2))

# compact and spongy bone
save("spongy", big(clean(read("boneaxial2/s26.jpg")[2:718, 0:860],
                         [(870, 150, 716, 222, 20), (742, 212, 706, 227, 34), (870, 240, 600, 332, 20), (606, 330, 568, 342, 34)],
                         [(712, 188, 752, 236), (580, 306, 616, 350)])))

# osteon, ground bone: the wide view, then the close view
save("osteon", big(read("tissues/s31.jpg")[51:503, 586:1278]))
save("osteonclose", clean(read("bone/s18.jpg")[0:720, 306:1280], [(0, 153, 112, 184, 16), (100, 180, 130, 190, 36)]))

# periosteum on the lab model
im = read("boneaxial2/s02.jpg")[0:612, 0:902]
im[80:223, 831:] = 255
im[0:236, 866:] = 255
im[236:455, 880:] = 255
im = clean(im, [(850, 224, 838, 244, 22), (884, 440, 876, 452, 14)])
im[180:234, 831:] = 255
im[415:450, 874:] = 255
save("periosteum", big(im[180:, 380:]))

# cartilage
save("hyaline", big(read("tissues-2/s61.jpg")[60:498, 582:1253]))
save("fibro", big(read("tissues-2/s51.jpg")[150:566, 578:1262]))
save("elastic", big(cv2.imread(ROOT + "img/m1-tissues-cart-bone.jpg")[228:502, 1114:1476], 3))
