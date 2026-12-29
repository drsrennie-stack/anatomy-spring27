#!/usr/bin/env python3
"""Spring 2027 BIO 004 brain dump sheets, Module 1 to 5, plus the lab sheets.

Each sheet has two drawings: A, the normal anatomy, and B, a problem. Students do both.
Writes, for each module N:
  note-sheets-module-N.html                      accessible web page (the main link for students)
  BIO004-UnitN-Note-Sheet-Packet.pdf             tagged PDF for printing, plus a copy in packets/
and note-sheets-lab.html with BIO004-Lab-Note-Sheet-Packet.pdf for competencies with no lecture exam date.

The prompts come from packets/note-sheets-normal-problem.json (no answers in it, keep it that way: this repo is public).
Which module a sheet goes in, and its number, come from bio004-solano-competencies-master.csv:
Module 1 = Midterm Exam I ... Module 5 = Final Lecture Exam. Move a competency to another exam there and rerun.
Students see Module N, never Unit N. File names keep Unit so links still work.

Run: python3 packets/build_note_sheets_spring.py      then check the PDFs with veraPDF (PDF/UA-1)
"""
import csv
import html
import json
import pathlib
import re
import shutil
import sys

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

TOPICS = {  # plain names for topics the CSV shortens
    "Lab: BV/N 3": "Abdominal and lower limb vessels and nerves",
    "Lab: Muscles": "Abdominal wall and lower limb muscles",
    "Lab: Upper Extremity Muscles": "Upper extremity muscles",
    "Lab: Upper Extremity Vessels": "Upper extremity vessels",
    "Lab: Upper Extremity Nerves": "Upper extremity nerves",
    "Head and Neck Lab Muscles": "Head and neck muscles",
    "Alimentary Canal": "Digestive: alimentary canal",
    "Accessory Organs": "Digestive: accessory organs",
}


def topic(t):
    return TOPICS.get(t) or re.sub(r"^The ", "", t).capitalize().replace("csf", "CSF")


HEAD = """<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Plus+Jakarta+Sans:wght@300;600;700&display=swap" rel="stylesheet">
<style>@font-face{font-family:'Plain Digits';src:url(fonts/plain-digits-400.ttf) format('truetype');font-weight:100 599;unicode-range:U+30-39;size-adjust:94%;font-display:block}
@font-face{font-family:'Plain Digits';src:url(fonts/plain-digits-700.ttf) format('truetype');font-weight:600 900;unicode-range:U+30-39;size-adjust:94%;font-display:block}</style>"""

CSS = """
*{box-sizing:border-box}
body{margin:0;background:#fff;color:#1B1B1D;font:17px/1.55 'Plain Digits','Atkinson Hyperlegible',sans-serif}
h1,h2,h3{font-family:'Plain Digits','Plus Jakarta Sans',sans-serif;margin:0;text-wrap:balance;word-spacing:.08em}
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
 .long .cols{grid-template-columns:2.6in 1fr}.long .cols>div:first-child{font-size:8.9pt;line-height:1.33}.long .pr h3{font-size:9pt}.long h2.t{font-size:13pt}
 .longer .cols{grid-template-columns:2.85in 1fr}.longer .cols>div:first-child{font-size:8.6pt;line-height:1.3}
 .ft{display:flex;justify-content:space-between;font-size:8pt;margin:7pt 0 0;color:#1B1B1D}
}
"""

HEIGHT_SENDER = """<script>
(function(){var id=location.pathname.split('/').pop();function s(){parent.postMessage({id:id,height:document.documentElement.scrollHeight},'*')}
if(parent!==window){new ResizeObserver(s).observe(document.body);addEventListener('load',s);addEventListener('resize',s)}})();
</script>"""

e = html.escape
HOW = "Draw, do not write sentences. Words go inside the drawing as labels, or in little boxes joined by arrows. Your own paper or a tablet works too."


def load():
    prompts = json.loads((ROOT / "packets/note-sheets-normal-problem.json").read_text("utf8"))
    groups = {}
    for r in csv.DictReader(open(ROOT / "bio004-solano-competencies-master.csv", encoding="utf-8-sig")):
        p = prompts[r["Number"]]
        groups.setdefault(r["Lecture exam"] or "Lab", []).append(dict(
            n=int(r["Number"]), t=r["Competency"], topic=topic(r["Topic"]), can=r["You should be able to"],
            lab=bool(r["Practical exam"]), day=r["Lab date"], **p))
    return groups


def sheet(s, i, total, name):
    prompts = (f'<div class="pr"><h3>A. Normal</h3><p>{e(s["normal"])}</p></div>'
               f'<div class="pr"><h3>B. Problem: {e(s["problem"])}</h3><p>{e(s["task"])}</p>'
               f'<p>{"" if s["more"].startswith("Now ") else "Now do the same for these. "}{e(s["more"])}</p></div>')
    lab = "<span>Also a lab skill</span>" if s["lab"] and name != "Lab" else ""
    size = len(s["can"]) + len(s["normal"] + s["task"] + s["more"])
    cls = " long longer" if size > 1430 else " long" if size > 1080 else ""
    return f"""<section class="sheet{cls}" id="c{s['n']}" aria-labelledby="h{s['n']}">
<div class="run"><span>{name} · Brain dump sheet {i} of {total}</span><span class="nd">Name<i></i>Date<i></i></span></div>
<div class="cols"><div>
<p class="topic">{e(s['topic'])}</p><h2 class="t" id="h{s['n']}">Competency&nbsp;{s['n']}: {e(s['t'])}</h2>
<p class="can"><b>You should be able to:</b> {e(s['can'])}</p>
<p class="pick">Do both. A first, then B.</p>{prompts}
<p class="passes"><span>Pass 1 color <i></i></span><span>Pass 2 color <i></i></span>{lab}</p>
</div><div class="box"><p>Draw it</p><p>Split the box up however the prompts need.</p></div></div>
<div class="ft"><span>BIO 004 · Human Anatomy · Spring 2027</span><span>Dr. Sharilyn Rennie</span></div>
</section>"""


def build():
    groups, pairs, counts = load(), [], []
    packets = [(f"Module {n}", exam, f"{exam}, {date}", topics, f"note-sheets-module-{n}", f"BIO004-Unit{n}-Note-Sheet-Packet.pdf")
               for n, exam, date, topics in MODULES]
    packets.append(("Lab", "Lab", "Bones, muscles, vessels and nerves you learn in lab",
                    "Skeleton · Muscles · Vessels · Nerves · Spinal cord", "note-sheets-lab", "BIO004-Lab-Note-Sheet-Packet.pdf"))
    assert set(groups) == {p[1] for p in packets}
    for name, exam, when, topics, stem, pdf in packets:
        sheets = sorted(groups[exam], key=lambda s: (s["day"], s["n"]) if name == "Lab" else s["n"])
        toc = "".join(f'<li><a href="#c{s["n"]}"><b>{s["n"]}</b> {e(s["t"])}</a></li>' for s in sheets)
        body = "\n".join(sheet(s, i, len(sheets), name) for i, s in enumerate(sheets, 1))
        order = " They are in the order you do them in lab." if name == "Lab" else ""
        page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>BIO 004 {name} Brain Dump Sheets · Spring 2027</title>
{HEAD}
<style>{CSS}</style></head><body>
<a class="skip" href="#c{sheets[0]['n']}">Skip to the first sheet</a>
<main>
<section class="cover" aria-labelledby="top">
<p class="eb">BIO 004 · Human Anatomy · Spring 2027</p>
<h1 id="top">{name} Brain Dump Sheets</h1>
<p class="topics">{topics}</p>
<p class="sub">{when}. One sheet per competency, {len(sheets)} sheets.{order} Dr. Sharilyn Rennie</p>
<a class="pdf" href="{pdf}" target="_blank" rel="noopener">Print these sheets (PDF)</a>
<h2>How to use them</h2>
<ol class="how"><li>Draw A, the normal anatomy, in the box from your notes. Use one color.</li>
<li>Draw B, the problem. Show what changed and what function is lost.</li>
<li>After the video, add and fix things in a second color, in the same box.</li><li>Check your drawings against your notes.</li></ol>
<p class="sub">{HOW}</p>
<h2>What is inside</h2><ul class="toc{' long' if len(sheets) > 38 else ''}">{toc}</ul>
</section>
{body}
</main>
{HEIGHT_SENDER}
</body></html>"""
        out = ROOT / f"{stem}.html"
        out.write_text(page, "utf8")
        pairs += [str(out), str(ROOT / pdf)]
        counts.append(len(sheets))
        print(f"{name}: {len(sheets)} sheets")
    print_pdf.main(pairs)
    import pikepdf
    for k, p in zip(counts, pairs[1::2]):
        pages = len(pikepdf.open(p).pages)
        if pages != k + 1:
            print(f"  warning: {p} has {pages} pages for {k} sheets and a cover: a sheet runs over")
        shutil.copy(p, ROOT / "packets" / pathlib.Path(p).name)


if __name__ == "__main__":
    build()
