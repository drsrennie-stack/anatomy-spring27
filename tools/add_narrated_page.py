#!/usr/bin/env python3
"""Put a narrated walkthrough (the page that stops after each box) on the course site.

Takes the finished one-file page, moves the voice into its own .mp3 so the page opens fast,
and adds a link back to the topic page and the printable packet.

Usage: python3 tools/add_narrated_page.py PAGE.html walk-l01-introduction week1
"""
import base64, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
src, walk, topic = sys.argv[1:4]
for f in (f"walkthroughs/{walk}-packet.pdf", f"{topic}-concept-videos.html"): assert (ROOT/f).exists(), f
s = Path(src).read_text(); out = ROOT/"walkthroughs/narrated"; out.mkdir(exist_ok=True)
m = re.search(r'src="data:audio/mpeg;base64,([^"]+)"', s); assert m
(out/f"{walk}.mp3").write_bytes(base64.b64decode(m.group(1)))
s = s[:m.start()] + f'src="{walk}.mp3"' + s[m.end():]
nav = (f'<nav class="row" aria-label="Course links" style="gap:8px 22px;margin:0 0 14px"><a href="../../{topic}-concept-videos.html" target="_top" style="color:#8B3A2E;font-weight:700">Back to the topic page</a>'
       f'<a href="../{walk}-packet.pdf" target="_blank" rel="noopener" style="color:#8B3A2E;font-weight:700">Lost your packet? Open and print (PDF, new tab)</a></nav>')
assert s.count("</header>\n<div id=\"stage\">") == 1
s = s.replace("</header>\n<div id=\"stage\">", "</header>\n" + nav + "\n<div id=\"stage\">")
(out/f"{walk}.html").write_text(s); print(walk, round(len(s)/1e6, 1), "MB page,", round((out/f"{walk}.mp3").stat().st_size/1e6, 1), "MB voice")
