"""L04: copy her muscle and nerve slide image and paint out the six unlabeled leader lines on the neuron panel.
Run from the repo root: python3 tools/walkthroughs/l04-figures/clean.py   (needs opencv-python-headless)"""
import os, sys
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from photokit import line_mask, paint_out

im = cv2.imread("img/m1-tissues-muscle-nerve.jpg")
LINES = [(1160, 716, 1415, 770), (1160, 788, 1270, 782), (1160, 888, 1440, 818),
         (1740, 716, 1462, 735), (1740, 787, 1465, 779), (1740, 985, 1523, 981)]
out = paint_out(im, line_mask(im, LINES, width=7, heads=False))
cv2.imwrite("img/walk/l04/mn.jpg", out, [cv2.IMWRITE_JPEG_QUALITY, 90])
