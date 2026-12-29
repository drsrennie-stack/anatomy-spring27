"""Prepares Dr. Rennie's body cavity drawings (returned sheet) for cavities.py: frames removed, paper cleaned, and in the side view
the vertebral bodies put in front of the vertebral cavity. Run: python3 cavity_art.py returned/intro-sheet2-body-cavities.png  -> src-cav-side.png, src-cav-front.png"""
import os
import subprocess
import sys

from PIL import Image
from sketch import curve

HERE = os.path.dirname(os.path.abspath(__file__))
K = "#0a0a0a"
im = Image.open(sys.argv[1]).convert("L")
W, H = im.size
lut = [0 if v < 40 else 255 if v > 238 else v for v in range(256)]
im = im.point(lut)
px = im.load()
for y in range(836, 925):  # old canal tip, below the part that is redrawn
    for x in range(436, 482):
        if 105 < px[x, y] < 190 and x > 440:
            px[x, y] = 255
im = im.resize((W * 2, H * 2), Image.LANCZOS)
im.save(os.path.join(HERE, "_base.png"))

FRONT = []  # inner edge of the line in front of the spine, read from the sheet: where the gray canal starts
raw = Image.open(sys.argv[1]).convert("L").load()
for y in range(222, 846, 8):
    FRONT.append((next(x for x in range(355, 470) if all(135 < raw[x + i, y] < 175 for i in range(5))), y))
BACK = [(401, 221), (433, 224), (434, 240), (433, 265), (444, 300), (460, 330), (478, 360), (490, 390), (499, 430), (502, 460), (503, 500), (500, 540), (493, 575), (487, 610), (481, 645), (480, 680), (485, 720), (495, 750), (503, 785), (507, 825), (507, 842)]


def at(pts, y):
    for (a, b), (c, d) in zip(pts, pts[1:]):
        if b <= y <= d:
            return a + (c - a) * (y - b) / (d - b)
    return pts[-1][0]


mid = [(385, 217), (392, 232), (409, 254)] + [(at(BACK, y) - 13, y) for y in range(285, 846, 28)]
b = '<path d="M' + " L".join(f"{x - 1} {y}" for x, y in FRONT) + " L" + " L".join(f"{x + 7} {y}" for x, y in BACK[::-1]) + ' Z" fill="#fff"/>'
ys = [243 + i * 31.5 for i in range(20)]
front = lambda y: at(FRONT, y) + max(0, y - 770) / 72 * 8
for y0, y1 in zip(ys, ys[1:]):
    y0, y1 = y0 + 2.4, y1 - 2.4
    g = lambda y: at(mid, y) - 15
    # the discs tilt with the curve of the spine
    s = (at(mid, y1) - at(mid, y0)) / (y1 - y0) * 14
    b += f'<path d="M{front(y0):.1f} {y0 + s / 2:.1f} L{g(y0):.1f} {y0 - s / 2:.1f} L{g(y1):.1f} {y1 - s / 2:.1f} L{front(y1):.1f} {y1 + s / 2:.1f} Z" fill="#fff" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>'
d = curve(mid)
b += f'<path d="{d}" fill="none" stroke="{K}" stroke-width="30"/><path d="{d}" fill="none" stroke="#999" stroke-width="20"/><path d="M{at(mid, 845) - 13:.0f} 843 q13 14 26 0" fill="#999" stroke="{K}" stroke-width="5"/>'
# open the canal into the skull
b += '<path d="M374 204 L394 204 L394 217 L375 217Z" fill="#999"/>'
f = '<rect x="1095" y="926" width="90" height="26" fill="#fff"/><path d="M1121 958 Q1124 936 1140 936 Q1156 936 1160 958" fill="none" stroke="#0a0a0a" stroke-width="5.5" stroke-linecap="round"/>'
for name, (x, y, w, h), extra in (("side", (200, 24, 356, 978), b), ("front", (796, 24, 684, 978), f)):
    open(os.path.join(HERE, f"_{name}.html"), "w").write(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{w*2}" height="{h*2}" viewBox="{x} {y} {w} {h}"><image href="_base.png" width="{W}" height="{H}"/>{extra}</svg>')
js = "const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage();for(const n of['side','front']){await p.goto('file://%s/_'+n+'.html');await p.waitForTimeout(300);const s=await p.$('svg'),x=await s.boundingBox();await p.setViewportSize({width:x.width,height:x.height});await p.screenshot({path:'%s/src-cav-'+n+'.png'})}await b.close()})()" % (HERE, HERE)
subprocess.run(["node", "-e", js], check=True)
for n in ("side", "front"):
    q = os.path.join(HERE, f"src-cav-{n}.png")
    Image.open(q).convert("L").quantize(32).save(q, optimize=True)
for n in ("_base.png", "_side.html", "_front.html"):
    os.remove(os.path.join(HERE, n))
