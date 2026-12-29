"""Clean her Loops joint images for L07: paint out the old black arrows and circles so our numbered pins can go in white space.
Run: python3 photos.py SRC_DIR  (SRC_DIR holds joints-NN.png pulled from the old L07 walkthrough). Writes img/walk/l07/*.jpg.
The knee keeps its own arrows: the numbers sit at their tails, in white space."""
import os
import sys
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "..", "img", "walk", "l07")
# name: (source, [boxes in percent x0, y0, x1, y1 where dark arrow/circle pixels are painted out])
JOBS = {
    "skull": ("joints-06", [(47, 54, 54, 92)]),
    "pubic": ("joints-08", [(41, 51, 52, 60)]),
    "chest": ("joints-05", [(56, 33, 75, 49)]),
    "facet": ("joints-11", [(48, 43, 63, 66)]),
    "atlantoaxial": ("joints-10", [(42, 0, 82, 56)]),
    "occipital": ("joints-09", [(15, 52, 23.5, 67.5), (21, 30, 61, 60), (57, 20, 70.5, 46)]),
    "knee": ("joints-01", []),
}
os.makedirs(OUT, exist_ok=True)
for name, (src, boxes) in JOBS.items():
    im = cv2.imread(os.path.join(sys.argv[1], src + ".png"))
    H, W = im.shape[:2]
    mask = np.zeros((H, W), np.uint8)
    dark = (im.max(axis=2) < (125 if name == "occipital" else 70)).astype(np.uint8)
    for x0, y0, x1, y1 in boxes:
        a, b, c, d = int(x0 * W / 100), int(y0 * H / 100), int(x1 * W / 100), int(y1 * H / 100)
        mask[b:d, a:c] = dark[b:d, a:c]
    mask = cv2.dilate(mask, np.ones((5, 5), np.uint8), iterations=2) * 255
    out = cv2.inpaint(im, mask, 7, cv2.INPAINT_TELEA) if boxes else im
    cv2.imwrite(os.path.join(OUT, name + ".jpg"), out, [cv2.IMWRITE_JPEG_QUALITY, 90])
    print(name, W, H)
