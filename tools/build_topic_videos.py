#!/usr/bin/env python3
"""One page per topic: the walkthrough first, the full concept lecture under it.

Edits <topic>-concept-videos.html in place and is safe to run again. The page address never changes.
When a walkthrough recording exists, put its embed address in REC and run this again:
the picture turns into the video. A file in walkthroughs/video/ works too (name.mp4, with name.vtt captions and name.jpg poster). Loom: https://www.loom.com/embed/<id>  YouTube: https://www.youtube.com/embed/<id>

Usage: python3 tools/build_topic_videos.py [page ...]    (no names = every page in TOPICS)
"""
import html, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
# page: (topic name, walkthrough file without .html, picture, alt text)
TOPICS = {
    "week1": ("Introduction to anatomy", "walk-l01-introduction", "img/walk/l01/regions-front.jpg", "Front view of a person in anatomical position"),
    "tissues": ("Epithelial and connective tissues", "walk-l03-tissues", "img/topic/tissues.jpg", "Micrograph of simple columnar epithelium"),
    "integumentary": ("Skin", "walk-l05-integumentary", "img/walk/l05/layers.jpg", "Skin model in section, showing hairs, glands and fat"),
    "cell": ("The cell", "walk-l02-cell", "img/walk/l02/regions.jpg", "Drawing of a cell with lines pointing to its three regions"),
    "muscle-tissue": ("Muscle tissue", "walk-l04-muscle-nervous", "img/walk/l04/mn.jpg", "Micrographs of skeletal, cardiac and smooth muscle and nervous tissue"),
    "nervous-tissue": ("Nervous tissue", "walk-l04-muscle-nervous", "img/walk/l04/mn.jpg", "Micrographs of skeletal, cardiac and smooth muscle and nervous tissue"),
}
SHARED = {"walk-l04-muscle-nervous": "Muscle and nervous tissue"}  # one walkthrough and packet for two topics
REC = {  # walkthrough file: embed address of the recording
    "walk-l01-introduction": "walkthroughs/video/walk-l01-introduction.mp4",
    "walk-l02-cell": "walkthroughs/video/walk-l02-cell.mp4",
    "walk-l04-muscle-nervous": "walkthroughs/video/walk-l04-muscle-nervous.mp4",
}
NOTES = {  # walkthrough file: corrections shown under its recording
    "walk-l04-muscle-nervous": """<div class="tv-n"><h3>Two notes about this video</h3>
<p><b>Box 11: fill it in for a dendrite.</b> In this video and in your printed packet, the arrow points to what is probably the axon. The dendrites are the other branches coming off the cell body.</p>
<p><b>&ldquo;Myofibril&rdquo; should be &ldquo;muscle fiber&rdquo; or &ldquo;muscle cell.&rdquo;</b> This is at about 2:45, 4:45, 5:30 and 6:10. A muscle fiber is the whole cell. Myofibrils are the thin strands inside it, made of actin and myosin.</p></div>""",
}
CSS = """<style id="tv-css">
html body,html body .videoblock{background:#fff!important}
.tv{margin:0 0 34px;border-top:1px solid #1B1B1D;padding-top:20px}
.tv-k{font:700 12px/1.3 'Plus Jakarta Sans',sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#8B3A2E;margin:0 0 4px}
.tv h2{font-family:'Plus Jakarta Sans',sans-serif;font-weight:800;font-size:clamp(22px,2.6vw,30px);letter-spacing:-.02em;margin:0 0 18px;color:#1B1B1D}
.tv-g{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(240px,1fr);gap:28px;align-items:start}
.tv-pic{display:block;border:1px solid rgba(27,27,29,.18);text-decoration:none;color:#1B1B1D;background:#fff}
.tv-pic img{display:block;width:100%;height:auto;max-height:420px;object-fit:contain;background:#fff}
.tv-pic span{display:block;padding:13px 16px;border-top:1px solid rgba(27,27,29,.18);font-weight:700;color:#8B3A2E}
.tv-pic:hover span{background:#8B3A2E;color:#fff}
.tv-pic:focus-visible{outline:3px solid #8B3A2E;outline-offset:3px}
.tv-vid{position:relative;padding-bottom:56.25%;height:0;background:#1B1B1D}
.tv-vid video{position:absolute;inset:0;width:100%;height:100%}
.tv-vid iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.tv ol{margin:0 0 20px;padding:0;list-style:none;counter-reset:tv}
.tv ol li{counter-increment:tv;display:flex;gap:12px;padding:11px 0;border-bottom:1px solid rgba(27,27,29,.14);font-size:16px;line-height:1.45}
.tv ol li::before{content:counter(tv);flex:none;font:700 15px/1.55 'Plus Jakarta Sans',sans-serif;color:#8B3A2E}
.tv-a{display:block;padding:11px 0;color:#8B3A2E;font-weight:700}
.tv-a small{display:block;font-weight:400;font-size:14px;color:#4A4A4F}
.tv-n{margin:18px 0 0;border-top:1px solid #8B3A2E;padding-top:14px;font-size:16px;line-height:1.5}
.tv-n h3{font:700 17px/1.3 'Plus Jakarta Sans',sans-serif;color:#8B3A2E;margin:0 0 8px;letter-spacing:0;text-transform:none}
.tv-n p{margin:0 0 8px}.tv-n ul{margin:0 0 10px;padding-left:20px}.tv-n li{margin:2px 0}
body.present .tv{display:none}
@media (max-width:860px){.tv-g{grid-template-columns:1fr;gap:18px}}
@media print{.tv{display:none}}
</style>"""
NARRATED = {"walk-l01-introduction", "walk-l02-cell"}  # has a page in walkthroughs/narrated/ (tools/add_narrated_page.py)
def block(name, walk, pic, alt):
    e = html.escape; w = f"walkthroughs/{walk}.html"; rec = REC.get(walk)
    if rec and rec.endswith(".mp4"):
        for x in (".mp4", ".vtt", ".jpg"): assert (ROOT/(rec[:-4]+x)).exists(), rec[:-4]+x
        media = (f'<video controls preload="metadata" playsinline poster="{rec[:-4]}.jpg" aria-label="{e(name)}: walkthrough video by Dr. Sharilyn Rennie">'
                 f'<source src="{rec}" type="video/mp4"><track kind="captions" src="{rec[:-4]}.vtt" srclang="en" label="English"></video>')
    elif rec:
        media = f'<iframe src="{e(rec)}" title="{e(name)}: walkthrough video by Dr. Sharilyn Rennie" allow="fullscreen; picture-in-picture" allowfullscreen loading="lazy"></iframe>'
    left = (f'<div class="tv-vid">{media}</div>' if rec else
            f'<a class="tv-pic" href="{w}" target="_top"><img src="{pic}" alt="{e(alt)}"><span>Open the walkthrough &#8594;</span></a>')
    extra = f'<a class="tv-a" href="{w}" target="_top">Online walkthrough<small>The same structures, at your own pace</small></a>' if rec else ''
    if walk in NARRATED:
        assert (ROOT/f"walkthroughs/narrated/{walk}.html").exists(), walk
        extra = f'<a class="tv-a" href="walkthroughs/narrated/{walk}.html" target="_top">Same video, one box at a time<small>It stops after every box so you have time to write</small></a>' + extra
    return f"""<!-- tv:start --><section class="tv" aria-labelledby="tv-h">
<p class="tv-k">Do this before class</p><h2 id="tv-h">Walkthrough{": " + SHARED[walk] if walk in SHARED else ""}</h2>
<div class="tv-g"><div>{left}{NOTES.get(walk, '') if rec else ''}</div><div>
<ol><li>Get out your printed packet.</li><li>Find each number in your packet and fill in the box. The numbers match.</li><li>Bring your finished packet to class.</li></ol>
{extra}<a class="tv-a" href="walkthroughs/{walk}-packet.pdf" target="_blank" rel="noopener">Lost your packet? Open and print<small>Blank PDF, opens in a new tab</small></a>
</div></div></section><!-- tv:end -->
"""
def run(page):
    name, walk, pic, alt = TOPICS[page]
    for f in (f"walkthroughs/{walk}.html", f"walkthroughs/{walk}-packet.pdf", pic): assert (ROOT/f).exists(), f
    p = ROOT/f"{page}-concept-videos.html"; s = p.read_text()
    s = re.sub(r"<!-- tv:start -->.*?<!-- tv:end -->\n", "", s, flags=re.S)
    s = re.sub(r'<style id="tv-css">.*?</style>', "", s, flags=re.S)
    s = s.replace("</head>", CSS + "</head>", 1)
    s = re.sub(r"<!-- tl:start -->.*?<!-- tl:end -->\n", "", s, flags=re.S)
    a = '<section aria-labelledby="lecvid-h" class="videoblock">'
    if a in s:   # deck pages
        assert s.count(a) == 1, page
        s = s.replace(a, block(name, walk, pic, alt) + a)
        s, n = re.subn(r'(<section aria-labelledby="lecvid-h".*?<p class="slide-eyebrow">)[^<]*(</p><h2 class="slide-title" id="lecvid-h">)[^<]*', r"\1Optional\2Full concept lecture", s, count=1, flags=re.S); assert n == 1
    else:        # single video pages
        a = '<div class="vid" id="video">'; assert s.count(a) == 1, page
        s = s.replace(a, block(name, walk, pic, alt) + '<!-- tl:start --><div class="tv" style="margin-bottom:0"><p class="tv-k" style="color:#4A4A4F">Optional</p><h2>Full concept lecture</h2></div><!-- tl:end -->\n' + a)
    p.write_text(s); print("built", p.name, "recording" if walk in REC else "link to walkthrough")
for pg in sys.argv[1:] or TOPICS: run(pg)
