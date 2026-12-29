#!/usr/bin/env python3
"""Spring 2027 BIO 004 brain dump sheets, Module 1 to 5, plus the lab sheets.

Each sheet has two drawings: A, the normal anatomy, and B, a problem. Students do both.
The printed page follows her own Module 5 sheets (Dec 27, 2026): same lines, same places, one page per competency.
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
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap" rel="stylesheet">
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
.up{font-weight:700;text-transform:uppercase;letter-spacing:.14em;font-size:13px;margin:0}
.run{display:flex;justify-content:space-between;gap:20px;border-top:1px solid #1B1B1D;border-bottom:1px solid #1B1B1D;padding:5px 0 12px}
.nd,.ft,.prt{display:none}
.rule{border-left:1px solid #1B1B1D;padding:2px 0 2px 12px;margin:10px 0 16px;font-size:15px}
.cols{display:grid;grid-template-columns:320px 1fr;gap:20px}
.head{display:grid;grid-template-columns:52px 1fr;gap:16px}
.num{border:1.5px solid #1B1B1D;border-radius:4px;height:50px;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:22px}
.num+.up{font-size:11px;text-align:center;margin-top:5px}.topic{font-size:12px}
h2.t{font-family:'Plain Digits','Plus Jakarta Sans',sans-serif;font-size:23px;line-height:1.25;font-weight:500;margin:4px 0 6px}
.can{margin:0;font-size:16px}
.pick{margin:18px 0 10px}
.pr{border:1.5px solid #1B1B1D;border-radius:4px;padding:10px 14px 12px 50px;margin:0 0 10px;position:relative}
.ck{width:15px;height:15px;border:1.5px solid #1B1B1D;border-radius:3px;position:absolute;left:12px;top:14px}
.ab{position:absolute;left:33px;top:9px;font-size:16px;letter-spacing:0}
.pr h3{font-family:'Plain Digits','Atkinson Hyperlegible',sans-serif;font-size:12.5px;line-height:1.5;letter-spacing:.11em;font-weight:700;text-transform:uppercase;padding-top:2px}
.pr p{margin:4px 0 0;font-size:15px}.pr div p+p{margin-top:8px}
.box{border:1.5px solid #1B1B1D;border-radius:4px;min-height:420px;display:flex;flex-direction:column;justify-content:space-between;align-items:flex-start}
.box .up{background:#1B1B1D;color:#fff;padding:3px 14px;font-size:12px}.box .sp{margin:0;padding:0 12px 8px;font-size:14px;align-self:flex-end}
.passes{border-top:1px dotted #1B1B1D;padding-top:10px;margin-top:14px}.passes .up{margin:0 0 10px;font-size:12.5px}.passes i{display:inline-block;width:70px;border-bottom:1px solid #1B1B1D;margin-left:10px}
.chk{border-top:1px solid #1B1B1D;margin:12px 0 0;padding-top:8px;font-size:14px}
@media(max-width:760px){.cols{grid-template-columns:1fr}.toc{columns:1}.box{min-height:300px}}
@page{size:letter;margin:.49in .5in .35in}
@media print{
 body{font-size:9.6pt;line-height:1.38}main{max-width:none;padding:0}
 .skip,.pdf{display:none}
 .cover{height:9.9in;padding-top:.35in}h1{font-size:40pt}.topics{font-size:13pt}
 .eb,.topic{color:#1B1B1D}.toc{column-gap:.35in}.toc a{padding:3.1pt 0;gap:8pt;min-height:0}.toc.long a{padding:1.6pt 0}.cover h2{margin:18pt 0 5pt;font-size:12.5pt}
 .cover{display:none}
 .sheet{border:0;margin:0;padding:0;break-before:page;height:10.15in;display:flex;flex-direction:column}.cover+.sheet{break-before:auto}
 .up{font-size:7.3pt;letter-spacing:.13em}.run .prt{display:block;font:inherit;letter-spacing:inherit}.run .prt+span{display:none}.nd{display:flex;gap:10pt}.nd i{display:inline-block;width:1.4in;border-bottom:1px solid #1B1B1D;margin-left:4pt}.nd span+span i{width:.92in}
 .run{padding:.5pt 0 7.5pt}.rule{font-size:7.8pt;line-height:1.35;margin:4.5pt 0 7pt;padding:1.5pt 0 1.5pt 7pt}
 .cols{flex:1;grid-template-columns:2.3in 1fr;gap:.14in;min-height:0}.side{display:flex;flex-direction:column}
 .head{grid-template-columns:.37in 1fr;gap:.12in}.num{height:.36in;font-size:14pt;border-width:1.1px;border-radius:3px}.num+.up{font-size:6pt;margin-top:3pt}
 .topic{font-size:6.3pt}h2.t{font-size:12.6pt;line-height:1.12;margin:3pt 0 4pt;text-wrap:wrap}.can{font-size:7.9pt;line-height:1.3}
 .pick{font-size:6.8pt;margin:10pt 0 6pt}
 .pr{border-width:1.1px;border-radius:3px;padding:4pt 6pt 5pt 22pt;margin:0 0 5pt}.ck{width:7.5pt;height:7.5pt;border-width:1px;border-radius:2px;left:5pt;top:6pt}.ab{left:14pt;top:4pt;font-size:8.4pt;line-height:1.35}
 .pr h3{font-size:6.3pt;line-height:1.4;padding-top:1.4pt}.pr p{font-size:7.4pt;line-height:1.28;margin:2pt 0 0}.pr div p+p{margin-top:4pt}
 .box{min-height:0;border-width:1.1px;border-radius:3px}.box .up{font-size:6.6pt;padding:2pt 7pt}.box .sp{font-size:6.9pt;padding:0 6pt 3pt}
 .passes{margin-top:auto;padding-top:6pt}.passes .up{font-size:7pt;margin:0 0 7pt}.passes .up:last-child{margin-bottom:0}.passes i{width:.45in;margin-left:6pt}
 .chk{font-size:7.4pt;margin:6pt 0 0;padding-top:4pt}
 .ft{display:flex;justify-content:space-between;font:8pt 'Plain Digits','Plus Jakarta Sans',sans-serif;margin:15pt 0 0}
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
            n=int(r["Number"]), t=r["Competency"], can=r["You should be able to"],
            lab=bool(r["Practical exam"]), day=r["Lab date"], **p))
    return groups


def sheet(s, i, total, name):
    pr = lambda ab, h, *ps: (f'<div class="pr"><span class="ck" aria-hidden="true"></span><div>'
                             f'<h3><span class="ab">{ab}</span> {h}</h3>{"".join(f"<p>{e(p)}</p>" for p in ps)}</div></div>')
    prompts = pr("A", "Normal", s["normal"]) + pr("B", f"Problem: {e(s['problem'])}", s["task"], s["more"])
    lab = '<p class="up">Also a lab skill</p>' if s["lab"] and name != "Lab" else ""
    run = f"BIO 004 · {name} note sheet {i} of {total}"
    return f"""<section class="sheet" id="c{s['n']}" aria-labelledby="h{s['n']}">
<div class="run up">{f'<h1 class="prt">{run}</h1>' if i == 1 else ""}<span>{run}</span><span class="nd"><span>Name<i></i></span><span>Date<i></i></span></span></div>
<p class="rule">The box is <b>drawn</b>, not written. Do both prompts and divide the box however it needs. Words go inside the drawing, in labels and little boxes with arrows between them. Sentences running across the page do not count.</p>
<div class="cols"><div class="side">
<div class="head"><div><div class="num">{s['n']}</div><p class="up">Comp</p></div><div><p class="topic up">{e(s['topic'])}</p><h2 class="t" id="h{s['n']}">{e(s['t'])}</h2>
<p class="can"><b>You should be able to:</b> {e(s['can'])}</p></div></div>
<p class="pick up">Do both. A first, then B.</p>{prompts}
<div class="passes"><p class="up">Pass 1 color<i></i></p><p class="up">Pass 2 color<i></i></p>{lab}</div>
</div><div class="box"><p class="up">Draw it</p><p class="sp">split it up however the prompt needs</p></div></div>
<p class="chk">Pass 1 from the notes, before the video. Pass 2 in the second color, after it, in the same box. Then check it on the {name} answers page.</p>
<div class="ft"><span>BIO 004 {name} Note Sheets, Dr. Sharilyn Rennie</span><span>Page {i} of {total}</span></div>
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
<title>BIO 004 {name} Note Sheets: Normal and Problem Prompts</title>
{HEAD}
<style>{CSS}</style></head><body>
<a class="skip" href="#c{sheets[0]['n']}">Skip to the first sheet</a>
<main>
<section class="cover" aria-labelledby="top">
<p class="eb">BIO 004 · Human Anatomy · Spring 2027</p>
<h1 id="top">{name} Note Sheets</h1>
<p class="topics">{topics}</p>
<p class="sub">{when}. One sheet per competency, {len(sheets)} sheets.{order} Dr. Sharilyn Rennie</p>
<a class="pdf" href="{pdf}" target="_blank" rel="noopener">Print these sheets (PDF)</a>
<h2>How to use them</h2>
<ol class="how"><li>Before the video, draw A, the normal anatomy, from your notes. Use one color.</li>
<li>Draw B, the problem. Show what changed and what function is lost.</li>
<li>After the video, add and fix things in a second color, in the same box.</li><li>Check your drawings on the {name} answers page.</li></ol>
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
        if pages != k:
            print(f"  warning: {p} has {pages} pages for {k} sheets: a sheet runs over")
        shutil.copy(p, ROOT / "packets" / pathlib.Path(p).name)


if __name__ == "__main__":
    build()
