"""Whiteboard scenes for the neuro walkthrough videos.
A scene is a list of steps. Each step adds SVG strokes that are drawn line by line
(stroke-dashoffset animation), then filled, then labeled, in time with the narration.
render_scene_frames() returns PNG paths for every animation frame of every step."""
import math, random, html, os
E = html.escape
NAVY, MAROON, GRAY, GOLD = "#0B1530", "#8B3A2E", "#4A5A63", "#B8924A"
PURPLE, PALE, PINK = "#5B3F8C", "#E9E1F0", "#F3E3EA"

def _p(d, stroke=NAVY, w=4, fill="none", fo=0.0):
    return f'<path d="{d}" stroke="{stroke}" stroke-width="{w}" fill="{fill}" data-fo="{fo}" stroke-linecap="round" stroke-linejoin="round"/>'

def _c(x, y, r, stroke=NAVY, w=2.5, fill="none", fo=0.0):
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" stroke="{stroke}" stroke-width="{w}" fill="{fill}" data-fo="{fo}"/>'

def _label(text, x, y, tx, ty, anchor="start"):
    # leader from the label (tail, in white space) to the structure (tip)
    return (_p(f"M{tx} {ty} L{x} {y}", stroke=GRAY, w=2.5) + _c(x, y, 4, stroke=GRAY, fill=GRAY, fo=1) +
            f'<text x="{tx + (8 if anchor == "start" else -8)}" y="{ty + 9}" text-anchor="{anchor}" class="lbl">{E(text)}</text>')

def wavy(x0, x1, y, amp=10, n=6):
    pts = [f"M{x0} {y}"]
    step = (x1 - x0) / n
    for i in range(n):
        xa = x0 + step * (i + .5); xb = x0 + step * (i + 1)
        pts.append(f"Q{xa:.0f} {y + (amp if i % 2 else -amp)} {xb:.0f} {y}")
    return " ".join(pts)

# ---------------------------------------------------------------- cerebral cortex
def cortex():
    rnd = random.Random(7)
    S = []
    S.append(_p(wavy(60, 860, 90, 8, 8), w=5) + _p(wavy(60, 860, 470, 12, 6), stroke=GRAY, w=3) +
             '<text x="40" y="96" class="note" text-anchor="end">Surface</text>')
    dots = "".join(_c(rnd.uniform(70, 850), rnd.uniform(110, 455), rnd.choice([3, 4, 5]), stroke=PURPLE, w=2, fill=PURPLE, fo=.8) for _ in range(150))
    S.append(dots + _label("Gray matter of the cortex", 860, 200, 900, 200))
    cells, dend = "", ""
    for (x, y, s) in [(200, 340, 1.0), (420, 300, 1.2), (640, 360, 1.0), (770, 250, .8), (310, 200, .8)]:
        w, h = 34 * s, 46 * s
        cells += _p(f"M{x} {y - h} L{x + w} {y + h * .45} L{x - w} {y + h * .45} Z", stroke=PURPLE, w=4, fill=PALE, fo=1) + _c(x, y + 4, 9 * s, stroke=NAVY, w=3, fill=NAVY, fo=1)
        dend += _p(f"M{x} {y - h} C{x + 6} {y - h - 60} {x - 6} {y - h - 120} {x + 2} 100", stroke=PURPLE, w=4)
        dend += _p(f"M{x} {y - h - 70} l-30 -30 M{x} {y - h - 40} l28 -26", stroke=PURPLE, w=2.5)
        dend += _p(f"M{x - w} {y + h * .45} l-34 26 M{x + w} {y + h * .45} l34 26", stroke=PURPLE, w=3)
        dend += _p(f"M{x} {y + h * .45} L{x + 4} 560", stroke=MAROON, w=3)
    S.append(cells + _label("Pyramidal cell", 455, 300, 900, 300))
    S.append(dend + _label("Apical dendrite", 424, 170, 900, 130) + _label("Axon, heading down", 424, 420, 900, 420))
    fib = "".join(_p(wavy(70, 850, y, 5, 10), stroke="#9AA3AF", w=2.5) for y in range(505, 760, 34))
    fib += "".join(_c(rnd.uniform(80, 840), rnd.uniform(495, 760), 3, stroke=PURPLE, w=1.5, fill=PURPLE, fo=.6) for _ in range(14))
    S.append(fib + _label("Underlying white matter", 860, 640, 900, 640))
    return S

# ---------------------------------------------------------------- cerebellum
def cerebellum():
    rnd = random.Random(3)
    S = []
    S.append(_p(wavy(60, 860, 80, 6, 8), w=5) + _p("M60 330 L860 330", stroke=GRAY, w=3) + _p("M60 560 L860 560", stroke=GRAY, w=3) +
             '<text x="40" y="86" class="note" text-anchor="end">Surface</text>')
    mol = "".join(_c(rnd.uniform(70, 850), rnd.uniform(100, 320), 3, stroke=PURPLE, w=1.5, fill=PURPLE, fo=.6) for _ in range(24))
    gran = "".join(_c(rnd.uniform(70, 850), rnd.uniform(355, 550), 4, stroke=NAVY, w=2, fill=PURPLE, fo=1) for _ in range(420))
    br = _p("M890 85 l14 0 L904 555 l-14 0", stroke=MAROON, w=3)
    S.append(mol + gran + br + f'<text x="918" y="305" class="lbl">Cerebellar cortex</text>' +
             '<text x="40" y="205" class="note" text-anchor="end">Molecular</text><text x="40" y="230" class="note" text-anchor="end">layer</text>'
             '<text x="40" y="318" class="note" text-anchor="end">Purkinje</text><text x="40" y="343" class="note" text-anchor="end">row</text>'
             '<text x="40" y="450" class="note" text-anchor="end">Granular</text><text x="40" y="475" class="note" text-anchor="end">layer</text>'
             '<text x="40" y="680" class="note" text-anchor="end">White</text><text x="40" y="705" class="note" text-anchor="end">matter</text>')
    cells = ""
    for x in range(140, 860, 140):
        cells += _p(f"M{x - 26} 340 C{x - 34} 300 {x - 14} 282 {x} 280 C{x + 14} 282 {x + 34} 300 {x + 26} 340 Z", stroke=MAROON, w=4, fill="#F4E9DA", fo=1)
        cells += _c(x, 318, 9, stroke=NAVY, w=3, fill=NAVY, fo=1)
    S.append(cells + _label("Purkinje cells, one row", 700, 300, 918, 380))
    tree = ""
    for x in range(140, 860, 140):
        tree += _p(f"M{x} 280 L{x} 230", stroke=MAROON, w=5)
        for dx, top in [(-60, 110), (-30, 95), (0, 90), (30, 95), (60, 110)]:
            tree += _p(f"M{x} 230 Q{x + dx * .4} 190 {x + dx} {top}", stroke=MAROON, w=2.5)
            tree += _p(f"M{x + dx * .7} {top + 40} l{-10 if dx < 0 else 10} -22", stroke=MAROON, w=2)
        tree += _p(f"M{x} 340 L{x + 6} 600", stroke=NAVY, w=3)
    S.append(tree + _label("Dendrite tree, fanned out", 760, 150, 918, 150) + _label("Axon to the white matter", 846, 470, 918, 470))
    fib = "".join(_p(wavy(70, 850, y, 4, 10), stroke="#9AA3AF", w=2.5) for y in range(590, 770, 32))
    S.append(fib + _label("White matter (arbor vitae)", 860, 680, 918, 680))
    return S

SCENES = {"cortex": ("Cerebral cortex, histology", cortex), "cerebellum": ("Cerebellum, histology", cerebellum)}

PAGE = """<!doctype html><html><head><meta charset="utf-8">
<style>
@import url('https://fonts.googleapis.com/css2?family=Kalam:wght@400;700&family=Plus+Jakarta+Sans:wght@600;800&family=DM+Sans:wght@700&display=swap');
*{margin:0;padding:0;box-sizing:border-box}
body{width:1920px;height:1080px;overflow:hidden;background:#FAFAF9;color:#0B1530;font-family:'Plus Jakarta Sans',Arial,sans-serif}
.eb{position:absolute;left:80px;top:56px;font:700 20px 'DM Sans',Arial;letter-spacing:.22em;text-transform:uppercase;color:#8B3A2E}
h1{position:absolute;left:80px;top:90px;font-size:50px;font-weight:800}
.board{position:absolute;left:80px;top:200px;width:1760px;height:800px;background:#fff;border:1px solid #DCE0E6;border-radius:14px}
svg .lbl{font:700 30px 'Plus Jakarta Sans',Arial,sans-serif;fill:#0B1530}
svg .lbl.on{fill:#8B3A2E}
svg .note{font:600 22px 'Plus Jakarta Sans',Arial,sans-serif;fill:#4A5A63}
.ft{position:absolute;left:80px;right:80px;bottom:34px;display:flex;justify-content:space-between;font-size:19px;color:#4A5A63}
</style></head><body>
<div class="eb">BIO 004 Human Anatomy &middot; Module 5 &middot; Whiteboard</div><h1>__TITLE__</h1>
<div class="board"><svg viewBox="0 0 1560 830" width="1760" height="800">__STEPS__</svg></div>
<div class="ft"><span><b>Dr. Sharilyn Rennie</b> &middot; Solano Community College &middot; Spring 2027</span><span>Drawn for this course</span></div>
<script>
const G=[...document.querySelectorAll('svg > g')];
G.forEach(g=>g.querySelectorAll('path,circle').forEach(e=>{const L=e.getTotalLength?e.getTotalLength():100;e.dataset.len=L;e.style.strokeDasharray=L;}));
window.draw=function(k,p){
  G.forEach((g,i)=>{
    const q = i<k?1:(i===k?p:0);
    g.style.display = q>0?'':'none';
    const els=[...g.querySelectorAll('path,circle')];
    els.forEach((e,j)=>{
      const t=Math.min(1,Math.max(0,(q*1.25*els.length - j*0.25*1)/Math.max(1,els.length*0.35)));
      const L=+e.dataset.len; e.style.strokeDashoffset = L*(1-Math.min(1,q*1.4));
      e.style.fillOpacity = Math.max(0,(q-0.65)/0.35)*(+e.dataset.fo||0);
    });
    g.querySelectorAll('text').forEach(t=>{t.style.opacity=Math.max(0,(q-0.7)/0.3);t.classList.toggle('on',i===k&&k>0);});
  });
};
</script></body></html>"""

def page(name):
    title, fn = SCENES[name]
    steps = "".join(f'<g transform="translate(170 -20)">{s}</g>' for s in fn())
    return PAGE.replace("__TITLE__", E(title)).replace("__STEPS__", steps)

def render_scene_frames(page_obj, name, k, outdir, fps=12, secs=2.2):
    """PNG frames that draw step k (earlier steps already complete). Returns list of paths."""
    os.makedirs(outdir, exist_ok=True)
    page_obj.set_content(page(name), wait_until="networkidle"); page_obj.wait_for_timeout(300)
    n = max(2, int(fps * secs)); out = []
    for i in range(n + 1):
        page_obj.evaluate(f"draw({k},{i / n})")
        f = f"{outdir}/{name}-{k:02d}-{i:03d}.png"; page_obj.screenshot(path=f); out.append(f)
    return out
