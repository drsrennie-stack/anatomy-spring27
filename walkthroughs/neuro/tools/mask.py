"""Make 'blank' copies of labeled atlas slides: label words removed, leader lines and arrows kept.
Dark text on white is painted white; white text boxes on the photo are covered with navy."""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

def blank(src, dst, credit_y=0.93, title_h=999, white_rects=(), sat_clear=False, title=None):
    im = Image.open(src).convert("RGB"); a = np.asarray(im).astype(int); g = a.mean(2)
    H, W = g.shape
    sat = a.max(2) - a.min(2)
    nonwhite = (g < 225) | (sat > 40)
    core = nd.binary_opening(nonwhite, iterations=6)          # strips text and thin lines
    core = nd.binary_closing(core, iterations=4)
    lab, n = nd.label(core); sizes = nd.sum(core, lab, range(1, n + 1))
    photo = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s > 0.02 * H * W])
    photo = nd.binary_fill_holes(photo)
    out = np.asarray(im).copy()
    blue = (a[..., 2] > 150) & (a[..., 0] < 90) & (a[..., 1] < 120) & ~photo
    keep = np.zeros_like(g, bool)
    rows = np.where(blue.sum(1) > 40)[0]
    if len(rows):
        xs = np.where(blue[rows].any(0))[0]; xa, xb = max(0, xs.min() - 700), min(W, xs.max() + 50)
        top = rows.min(); gap = 0; y = top
        while y > 0 and gap <= 7:
            y -= 1
            if ((g[y, xa:xb] < 160) & ~photo[y, xa:xb]).any(): gap = 0; top = y
            else: gap += 1
        keep[top - 2:rows.max() + 6, xa:xb] = True
    # 1) everything dark or colored outside the photo that is not a long line/arrow is label text
    ink = ((g < 200) | (sat > 60)) & ~photo
    lab, n = nd.label(ink, structure=np.ones((3, 3)))
    for i, sl in enumerate(nd.find_objects(lab), 1):
        h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start
        if keep[sl].any(): continue                      # citation lines
        comp = lab[sl] == i
        if h > 45 or w > 90:                                        # long leader line or arrow
            continue
        if h >= title_h and sl[0].start < 0.12 * H: continue        # big title type at the top
        y0, y1 = max(0, sl[0].start - 3), min(H, sl[0].stop + 3); x0, x1 = max(0, sl[1].start - 3), min(W, sl[1].stop + 3)
        m = nd.binary_dilation(lab[y0:y1, x0:x1] == i, iterations=3) & ~photo[y0:y1, x0:x1]
        out[y0:y1, x0:x1][m] = 255
    # thin connected strokes like letters touching an arrow tip are left; good enough for a pause slide
    im2 = Image.fromarray(out); d = ImageDraw.Draw(im2)
    # 2) boxed white labels on the photo: thin white rectangle outlines
    bright = (a.min(2) > 205) & photo
    lab, n = nd.label(bright, structure=np.ones((3, 3)))
    for i, sl in enumerate(nd.find_objects(lab), 1):
        h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start
        fill = (lab[sl] == i).mean()
        c = lab[sl] == i
        edges = (c[0].mean() + c[-1].mean() + c[:, 0].mean() + c[:, -1].mean()) / 4
        if 70 <= w <= 600 and 22 <= h <= 80 and fill < 0.6 and edges > 0.5:
            d.rectangle((sl[1].start - 2, sl[0].start - 2, sl[1].stop + 2, sl[0].stop + 2), fill="#0B1530")
    # 2b) boxes found as paired horizontal white runs (top and bottom edges)
    wb = (a.min(2) > 195)
    runs = []
    for y in range(H):
        r = wb[y].astype(np.int8); dr = np.diff(np.concatenate([[0], r, [0]]))
        st = np.where(dr == 1)[0]; en = np.where(dr == -1)[0]
        for x0, x1 in zip(st, en):
            if 60 <= x1 - x0 <= 650 and photo[y, (x0 + x1) // 2]: runs.append((y, x0, x1))
    used = set()
    for i, (y, x0, x1) in enumerate(runs):
        for j in range(i + 1, len(runs)):
            y2, u0, u1 = runs[j]
            if y2 - y > 80: break
            if y2 - y >= 18 and abs(u0 - x0) < 8 and abs(u1 - x1) < 8 and (i, j) not in used:
                d.rectangle((x0 - 2, y - 2, x1 + 2, y2 + 2), fill="#0B1530"); used.add((i, j)); break
    # 3) unboxed white words on the photo: rows of small bright glyphs
    gl = []
    for i, sl in enumerate(nd.find_objects(lab), 1):
        h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start
        if 10 <= h <= 30 and 4 <= w <= 30 and (lab[sl] == i).mean() < 0.7: gl.append([sl[1].start, sl[0].start, sl[1].stop, sl[0].stop, 1])
    gl.sort(key=lambda b: (b[1], b[0])); words = []
    for b in gl:
        for m in words:
            if not (b[0] > m[2] + 12 or b[2] < m[0] - 12 or b[1] > m[3] + 3 or b[3] < m[1] - 3):
                m[0], m[1], m[2], m[3] = min(m[0], b[0]), min(m[1], b[1]), max(m[2], b[2]), max(m[3], b[3]); m[4] += 1; break
        else: words.append(b[:])
    for x0, y0, x1, y1, k in words:
        if k >= 5 and (x1 - x0) > 50 and (y1 - y0) < 36:
            d.rectangle((x0 - 5, y0 - 4, x1 + 5, y1 + 4), fill="#0B1530")
    for r in white_rects: d.rectangle(r, fill="white")
    if title:
        im2.paste(im.crop(title), title[:2])
    ko = np.asarray(im); cur = np.asarray(im2).copy(); cur[keep] = ko[keep]; im2 = Image.fromarray(cur)
    if sat_clear:
        b = np.asarray(im2).astype(int); s2 = b.max(2) - b.min(2)
        m = nd.binary_dilation((s2 > 140) & photo, iterations=3)
        from PIL import ImageFilter
        bl = np.asarray(im2.filter(ImageFilter.MedianFilter(31))).copy()
        b = b.astype(np.uint8); b[m] = bl[m]; im2 = Image.fromarray(b)
    im2.save(dst, quality=92)

if __name__ == "__main__":
    import sys
    T = {13: (0, 0, 760, 80), 17: (0, 0, 420, 75), 19: (0, 0, 1150, 75), 20: (0, 0, 560, 75), 21: (0, 0, 600, 75),
         23: (1450, 0, 1920, 130), 24: (0, 0, 520, 135), 25: (1150, 0, 1920, 85), 26: (1000, 0, 1450, 95),
         27: (880, 0, 1920, 85), 28: (550, 0, 1350, 85), 29: (1100, 0, 1550, 85)}
    EXTRA = {24: dict(white_rects=[(1110, 950, 1340, 1035)], sat_clear=True)}
    for k, v in T.items(): EXTRA.setdefault(k, {})["title"] = v
    for n in map(int, sys.argv[1:]):
        blank(f"fixed/atlas-{n:03d}.jpg", f"fixed/atlas-{n:03d}-blank.jpg", **EXTRA.get(n, {}))
