#!/usr/bin/env python3
"""Spring 2027 BIO 004 brain dump note sheets, Module 1 to 5.

Writes, for each module N:
  note-sheets-module-N.html                      accessible web page (the main link for students)
  BIO004-UnitN-Note-Sheet-Packet.pdf             tagged PDF for printing, plus a copy in packets/

The sheet text comes from the BIO004-M1..5-Note-Sheet-Packet.html pages (Fall module order).
Which module a sheet goes in, and its number, come from bio004-solano-competencies-master.csv:
Module 1 = Midterm Exam I ... Module 5 = Final Lecture Exam. Move a competency to another exam there and rerun.
Students see Module N, never Unit N. File names keep Unit so links still work.

Run: python3 packets/build_note_sheets_spring.py      then check the PDFs with veraPDF (PDF/UA-1)
"""
import csv
import html
import pathlib
import re
import shutil
import sys

from bs4 import BeautifulSoup

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import print_pdf  # noqa: E402

MODULES = [
    (1, "Midterm Exam I", "Wed Feb 10", "Foundations · Cell · Tissues · Skin"),
    (2, "Midterm Exam II", "Wed Mar 10", "Bone · Joints · Blood · Heart"),
    (3, "Midterm Exam III", "Mon Apr 12", "Muscle · Vessels · Lymphatic · Respiratory · Digestive"),
    (4, "Midterm Exam IV", "Mon May 3", "Endocrine · Urinary · Reproductive"),
    (5, "Final Lecture Exam", "Wed May 26", "Nervous tissue · Brain · Spinal cord · Nerves · ANS"),
]

HEAD = """<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Plus+Jakarta+Sans:wght@300;600;700&display=swap" rel="stylesheet">
<style>@font-face{font-family:'Plain Digits';src:url(fonts/plain-digits-400.ttf) format('truetype');font-weight:100 599;unicode-range:U+30-39;size-adjust:94%;font-display:block}
@font-face{font-family:'Plain Digits';src:url(fonts/plain-digits-700.ttf) format('truetype');font-weight:600 900;unicode-range:U+30-39;size-adjust:94%;font-display:block}</style>"""

CSS = """
*{box-sizing:border-box}
body{margin:0;background:#fff;color:#1B1B1D;font:17px/1.55 'Plain Digits','Atkinson Hyperlegible',sans-serif}
h1,h2,h3{font-family:'Plain Digits','Plus Jakarta Sans',sans-serif;margin:0;text-wrap:balance}
a{color:#6F2D23}a:focus-visible,button:focus-visible,.pdf:focus-visible{outline:3px solid #1B1B1D;outline-offset:3px}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;background:#fff;padding:10px 14px;z-index:9}
main{max-width:1040px;margin:0 auto;padding:40px 22px 60px}
.eb{font-size:14px;color:#6F2D23;font-weight:700;margin:0 0 10px}
h1{font-family:'Plus Jakarta Sans',sans-serif;font-weight:300;font-size:clamp(34px,6vw,52px);line-height:1.08;letter-spacing:-.02em}
.topics{font-size:19px;margin:12px 0 4px}.sub{color:#4A4A4F;margin:0}
.pdf{display:inline-block;margin:20px 0 0;padding:11px 18px;border:1.5px solid #1B1B1D;border-radius:8px;color:#1B1B1D;text-decoration:none;font-weight:700}
.pdf:hover{background:#1B1B1D;color:#fff}
.cover h2{font-size:20px;font-weight:600;margin:34px 0 8px}
.how{margin:0;padding-left:24px}.how li{margin:4px 0}
.toc{columns:2;column-gap:38px;list-style:none;margin:0;padding:0}
.toc li{break-inside:avoid;border-bottom:1px solid #D4D4D8;margin:0}
.toc a{display:flex;gap:12px;padding:7px 0;min-height:24px;color:#1B1B1D;text-decoration:none}.toc a:hover{text-decoration:underline}
.toc b{min-width:34px}
.sheet{border-top:1px solid #8E8E93;margin-top:44px;padding-top:26px}
.run{display:flex;justify-content:space-between;gap:20px;font-size:14px;color:#4A4A4F;margin:0 0 14px}
.nd{display:none}
.cols{display:grid;grid-template-columns:300px 1fr;gap:22px}
.topic{font-size:14px;color:#6F2D23;font-weight:700;margin:0 0 4px}
h2.t{font-size:23px;line-height:1.2;font-weight:600}
.num{display:inline-block;border:1.5px solid #1B1B1D;border-radius:7px;padding:3px 10px;font-size:17px;font-weight:700;margin:0 0 10px}
.can{margin:8px 0 14px}
.pick{font-weight:700;margin:0 0 8px}
.pr{border:1px solid #55555A;border-radius:8px;padding:12px 14px;margin:0 0 10px}
.pr h3{font-size:16px;font-weight:700}.pr p{margin:6px 0 0}
.box{border:1.5px solid #1B1B1D;border-radius:8px;min-height:380px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between}
.box p{margin:0;font-size:14px;color:#4A4A4F}.box p:first-child{font-weight:700;color:#1B1B1D}.box p+p{text-align:right}
.passes{margin:12px 0 0;font-size:15px}.passes span{display:inline-block;margin-right:16px}.passes i{display:inline-block;width:52px;border-bottom:1.2px solid #1B1B1D}
.key{margin:12px 0 0}.key svg{display:none}
.ft{display:none}
@media(max-width:760px){.cols{grid-template-columns:1fr}.toc{columns:1}.box{min-height:300px}}
@page{size:letter;margin:.5in .55in .45in}
@media print{
 body{font-size:9.6pt;line-height:1.38}main{max-width:none;padding:0}
 .skip,.pdf{display:none}
 .cover{height:9.9in;padding-top:.35in}h1{font-size:40pt}.topics{font-size:13pt}
 .eb,.topic{color:#1B1B1D}.toc{column-gap:.35in}.toc a{padding:3.1pt 0;gap:8pt;min-height:0}.toc.long a{padding:1.6pt 0}.cover h2{margin:18pt 0 5pt;font-size:12.5pt}
 .sheet{border:0;margin:0;padding:0;break-before:page;height:9.95in;display:flex;flex-direction:column}
 .run{font-size:8pt;border-bottom:1px solid #1B1B1D;padding-bottom:7pt;margin:0 0 9pt;color:#1B1B1D}
 .nd{display:block}.nd i{display:inline-block;width:1.25in;border-bottom:1px solid #1B1B1D;margin:0 10pt 0 5pt}
 .cols{flex:1;grid-template-columns:2.35in 1fr;gap:.17in;min-height:0}
 .topic{font-size:8pt}.num{font-size:12pt;margin:0 0 6pt}h2.t{font-size:14pt}
 .can{margin:5pt 0 9pt}.pick{margin:0 0 5pt}
 .pr{padding:6pt 8pt;margin:0 0 6pt}.pr h3{font-size:9.6pt}.pr p{margin:3pt 0 0}
 .box{min-height:0;padding:7pt 9pt}.box p{font-size:8pt}
 .passes{font-size:9pt;margin:8pt 0 0}
 .key{display:flex;gap:8pt;align-items:center;font-size:8.5pt;margin:9pt 0 0}.key svg{display:block;width:.62in;height:.62in;flex:none}.key a{color:#1B1B1D;text-decoration:none}
 .long .cols{grid-template-columns:2.6in 1fr}.long .cols>div:first-child{font-size:8.9pt;line-height:1.33}.long .pr h3{font-size:9pt}.long h2.t{font-size:13pt}
 .longer .cols{grid-template-columns:2.85in 1fr}.longer .cols>div:first-child{font-size:8.6pt;line-height:1.3}
 .ft{display:flex;justify-content:space-between;font-size:8pt;margin:7pt 0 0;color:#1B1B1D}
}
"""

HEIGHT_SENDER = """<script>
(function(){var id=location.pathname.split('/').pop();function s(){parent.postMessage({id:id,height:document.documentElement.scrollHeight},'*')}
if(parent!==window){new ResizeObserver(s).observe(document.body);addEventListener('load',s);addEventListener('resize',s)}})();
</script>"""

squash = lambda t: re.sub(r"\W", "", t.lower())
text = lambda el: re.sub(r"\s+", " ", el.get_text()).strip() if el else ""
e = html.escape


def load():
    rows = {(r["Fall 2026 module"], squash(r["Competency"])): r
            for r in csv.DictReader(open(ROOT / "bio004-solano-competencies-master.csv", encoding="utf8"))}
    groups = {}
    for m in range(1, 6):
        page = BeautifulSoup((ROOT / f"BIO004-M{m}-Note-Sheet-Packet.html").read_text("utf8"), "html.parser")
        for s in page.select("section.sheetpage"):
            for v in s.select(".vh"):
                v.decompose()
            r = rows.get((str(m), squash(text(s.h3))))
            if not r or not r["Lecture exam"]:
                continue  # lab only competencies have no lecture note sheet
            topic = re.sub(r"^(Week|Module) \d+ · ", "", text(s.select_one(".wk")))
            topic = re.sub(r" · Lecture( and Lab)?$", "", topic)
            can = text(s.select_one(".can")).replace("You should be able to:", "").strip()
            key = s.select_one(".sqr svg")
            groups.setdefault(r["Lecture exam"], []).append(dict(
                n=int(r["Number"]), t=text(s.h3), topic=topic, can=can, m=m,
                prompts=[(text(p.select_one(".form")), text(p.select_one(".tx")), text(p.select_one(".push"))) for p in s.select(".pk")],
                lab="lab skill" in text(s.select_one(".meta")), key=str(key) if key else ""))
    return groups


def sheet(s, i, total, n):
    prompts = "".join(f'<div class="pr"><h3>{"AB"[k]}. {e(f)}</h3><p>{e(t)}</p><p>{e(p)}</p></div>' for k, (f, t, p) in enumerate(s["prompts"]))
    key = ""
    if s["key"]:
        url = f"https://drsrennie-stack.github.io/new-build-bio4-solano/BIO004-M{s['m']}-Note-Sheet-Key.html#c{s['n']}"
        svg = re.sub(r"viewbox=", "viewBox=", s["key"])
        svg = re.sub(r"<svg[^>]*?(viewBox=\"[^\"]+\")[^>]*>", rf'<svg \1 role="img" aria-label="QR code for the key to competency {s["n"]}">', svg)
        key = f'<div class="key">{svg}<a href="{url}" target="_blank" rel="noopener">Check your drawing: open the key to this sheet</a></div>'
    lab = "<span>Also a lab skill</span>" if s["lab"] else ""
    size = len(s["can"]) + sum(len("".join(p)) for p in s["prompts"]) + (170 if s["key"] else 0)
    cls = " long longer" if size > 1430 else " long" if size > 1080 else ""
    return f"""<section class="sheet{cls}" id="c{s['n']}" aria-labelledby="h{s['n']}">
<div class="run"><span>Module {n} · Note sheet {i} of {total}</span><span class="nd">Name<i></i>Date<i></i></span></div>
<div class="cols"><div>
<p class="topic">{e(s['topic'])}</p><h2 class="t" id="h{s['n']}">Competency {s['n']}: {e(s['t'])}</h2>
<p class="can"><b>You should be able to:</b> {e(s['can'])}</p>
<p class="pick">Pick one and draw that one</p>{prompts}
<p class="passes"><span>Pass 1 color <i></i></span><span>Pass 2 color <i></i></span>{lab}</p>{key}
</div><div class="box"><p>Draw it</p><p>Split the box up however the prompt needs.</p></div></div>
<div class="ft"><span>BIO 004 · Human Anatomy · Spring 2027</span><span>Dr. Sharilyn Rennie</span></div>
</section>"""


def build():
    groups, pairs = load(), []
    for n, exam, date, topics in MODULES:
        sheets = sorted(groups[exam], key=lambda s: s["n"])
        nums = [s["n"] for s in sheets]
        assert len(set(nums)) == len(nums), nums
        toc = "".join(f'<li><a href="#c{s["n"]}"><b>{s["n"]}</b> {e(s["t"])}</a></li>' for s in sheets)
        keyed = sum(bool(s["key"]) for s in sheets)
        check = ("Check your drawing with the key. The QR code or link on each sheet opens it." if keyed == len(sheets) else
                 "Check your drawing against your notes. If the sheet has a key, its QR code or link opens it." if keyed else
                 "Check your drawing against your notes.")
        pdf = f"BIO004-Unit{n}-Note-Sheet-Packet.pdf"
        title = f"BIO 004 Module {n} Note Sheets · Spring 2027"
        body = "\n".join(sheet(s, i, len(sheets), n) for i, s in enumerate(sheets, 1))
        page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
{HEAD}
<style>{CSS}</style></head><body>
<a class="skip" href="#c{nums[0]}">Skip to the first note sheet</a>
<main>
<section class="cover" aria-labelledby="top">
<p class="eb">BIO 004 · Human Anatomy · Spring 2027</p>
<h1 id="top">Module {n} Note Sheets</h1>
<p class="topics">{topics}</p>
<p class="sub">One drawing sheet per competency, {len(sheets)} sheets. {exam}, {date}. Dr. Sharilyn Rennie</p>
<a class="pdf" href="{pdf}" target="_blank" rel="noopener">Print these sheets (PDF)</a>
<h2>How to use them</h2>
<ol class="how"><li>Pick one of the two prompts and draw it in the box from your notes, in one color.</li>
<li>After the concept video, add and fix things in a second color, in the same box.</li><li>{check}</li></ol>
<p class="sub">Draw, do not write sentences. Words go inside the drawing as labels, or in little boxes joined by arrows. Your own paper or a tablet works too.</p>
<h2>What is inside</h2><ul class="toc{' long' if len(sheets) > 38 else ''}">{toc}</ul>
</section>
{body}
</main>
{HEIGHT_SENDER}
</body></html>"""
        out = ROOT / f"note-sheets-module-{n}.html"
        out.write_text(page, "utf8")
        pairs += [str(out), str(ROOT / pdf)]
        print(f"Module {n}: {len(sheets)} sheets")
    print_pdf.main(pairs)
    import pikepdf
    for (n, exam, _, _), p in zip(MODULES, pairs[1::2]):
        pages = len(pikepdf.open(p).pages)
        if pages != len(groups[exam]) + 1:
            print(f"  warning: Module {n} has {pages} pages for {len(groups[exam])} sheets and a cover: a sheet runs over")
        shutil.copy(p, ROOT / "packets" / pathlib.Path(p).name)


if __name__ == "__main__":
    build()
