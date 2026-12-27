"""Photo helpers for the walkthrough close-ups: paint out old arrows, crop, draw new arrows, record number positions.
Needs: pip install opencv-python-headless numpy."""
import pprint
import cv2
import numpy as np

BLACK, ORANGE, RED, GOLD, WHITE = (29, 27, 27), (47, 142, 235), (40, 60, 215), (74, 161, 201), (255, 255, 255)


def line_mask(im, lines, width=6, heads=True):
    """Mask that covers straight arrows (x1, y1, x2, y2), tip last."""
    m = np.zeros(im.shape[:2], np.uint8)
    for x1, y1, x2, y2 in lines:
        cv2.line(m, (x1, y1), (x2, y2), 255, width)
        if heads:
            v = np.array([x2 - x1, y2 - y1], float)
            v /= np.hypot(*v)
            p, n = np.array([x2, y2]), np.array([-v[1], v[0]])
            cv2.fillPoly(m, [np.int32([p + 4 * v, p - 15 * v + 9 * n, p - 15 * v - 9 * n])], 255)
            cv2.circle(m, (x1, y1), 4, 255, -1)
    return m


def paint_out(im, m):
    """Fill the masked lines from their surroundings; keep white paper pure white."""
    out = cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA)
    near = cv2.dilate(m, np.ones((9, 9), np.uint8)) > 0
    out[near & (out.min(axis=2) > 236)] = 255
    return out


def write_marks(path, note):
    with open(path, "w") as f:
        f.write(f'"""{note}"""\n')
        f.write("WALK_IMAGES = " + pprint.pformat(Pic.IMAGES, width=160) + "\nWALK_MARKS = " + pprint.pformat(Pic.MARKS, width=160) + "\n")


class Pic:
    """One close-up: crop a cleaned photo, then draw numbered arrows on it. Set OUT to the image folder first."""
    OUT, IMAGES, MARKS = "", {}, {}

    def __init__(self, key, s, box, alt, up=2):
        x0, y0, x1, y1 = box
        h, w = s.shape[:2]
        c = np.full((y1 - y0, x1 - x0, 3), 255, np.uint8)
        a, b, cc, d = max(0, x0), max(0, y0), min(w, x1), min(h, y1)
        c[b - y0:d - y0, a - x0:cc - x0] = s[b:d, a:cc]
        self.im = cv2.resize(c, None, fx=up, fy=up, interpolation=cv2.INTER_CUBIC)
        self.key, self.o, self.up, self.size, self.alt = key, (x0, y0), up, (x1 - x0, y1 - y0), alt

    def p(self, x, y):
        return int(round((x - self.o[0]) * self.up)), int(round((y - self.o[1]) * self.up))

    def poly(self, pts, col=BLACK, w=2.4, close=False, halo=True):
        q = [np.int32([self.p(*a) for a in pts])]
        u = self.up
        if halo:
            cv2.polylines(self.im, q, close, WHITE, int((w + 2.6) * u), cv2.LINE_AA)
        cv2.polylines(self.im, q, close, col, max(1, int(w * u)), cv2.LINE_AA)

    def num(self, n, x, y):
        self.MARKS[n] = {"img": self.key, "x": round((x - self.o[0]) / self.size[0] * 100, 1), "y": round((y - self.o[1]) / self.size[1] * 100, 1)}

    def arrow(self, n, tail, tip, col=BLACK, k=1.0):
        a, b = np.array(self.p(*tail), float), np.array(self.p(*tip), float)
        v = (b - a) / np.hypot(*(b - a))
        nn = np.array([-v[1], v[0]])
        L, W, u = 15 * self.up * k, 6.5 * self.up * k, self.up * k
        head = lambda g: np.int32([b + g * v, b - (L + g) * v + (W + g) * nn, b - (L + g) * v - (W + g) * nn])
        e = b - L * .8 * v
        ln = lambda c, w: cv2.line(self.im, tuple(int(i) for i in a), tuple(int(i) for i in e), c, int(w), cv2.LINE_AA)
        ln(WHITE, 5.4 * u), cv2.fillPoly(self.im, [head(2.4 * u)], WHITE, cv2.LINE_AA)
        ln(col, 2.6 * u), cv2.fillPoly(self.im, [head(0)], col, cv2.LINE_AA)
        self.num(n, *tail)

    def lead(self, n, pts):
        self.poly(pts, w=1.6)
        self.num(n, *pts[0])

    def bracket(self, n, x, y1, y2, out, at=None):
        """Bracket at x; out is the side the number sits on (-1 left, 1 right)."""
        self.poly([(x - 12 * out, y1), (x, y1), (x, y2), (x - 12 * out, y2)], w=1.8)
        self.num(n, x + 20 * out, at or (y1 + y2) / 2)

    def credit(self, t):
        cv2.putText(self.im, t, (14, self.im.shape[0] - 14), cv2.FONT_HERSHEY_SIMPLEX, .62, (90, 90, 90), 1, cv2.LINE_AA)

    def save(self):
        fn = "zoom-" + self.key + ".jpg"
        cv2.imwrite(self.OUT + fn, self.im, [cv2.IMWRITE_JPEG_QUALITY, 84])
        self.IMAGES[self.key] = (fn, self.im.shape[1], self.im.shape[0], self.alt)
