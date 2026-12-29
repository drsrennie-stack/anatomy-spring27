#!/usr/bin/env python3
"""Competency list for the whole course, on one page and in one printable PDF.

Reads bio004-solano-competencies-master.csv and writes
  competency-list.html              accessible web page, checks save on the device
  BIO004-Competency-List.pdf        tagged PDF for printing
Module 1 = Midterm Exam I ... Module 5 = Final Lecture Exam. Lecture competencies with no lecture exam
date yet (33 to 49, Chapters 7 and 8) stay in number order inside their module. Lab-only ones are listed at the end. The Lecture and Lab tags come from the Type column. Move a competency in the CSV and rerun.

Run: python3 tools/build_competency_list.py     then check the PDF with veraPDF (PDF/UA-1)
"""
import csv
import html
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "packets"))
import pdf_footer_artifacts  # noqa: E402
import print_pdf  # noqa: E402
from build_note_sheets_spring import HEAD, HEIGHT_SENDER, MODULES, topic  # noqa: E402

PRACTICALS = {"I": "Mon Feb 8", "II": "Wed Mar 3", "III": "Mon Mar 29", "IV": "Wed Apr 28", "V": "Mon May 24"}
e = html.escape

CSS = """
*{box-sizing:border-box}
body{margin:0;background:#fff;color:#1B1B1D;font:17px/1.5 'Plain Digits','Atkinson Hyperlegible',sans-serif}
h1,h2,h3{font-family:'Plain Digits','Plus Jakarta Sans',sans-serif;margin:0;text-wrap:balance;word-spacing:.08em}
a{color:#6F2D23}a:focus-visible,input:focus-visible{outline:3px solid #1B1B1D;outline-offset:3px}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;background:#fff;padding:10px 14px;z-index:9}
main{max-width:900px;margin:0 auto;padding:40px 22px 60px}
h1{font-weight:300;font-size:clamp(34px,6vw,50px);line-height:1.1;letter-spacing:-.02em}
.by{color:#4A4A4F;margin:8px 0 18px}
.how{padding-left:22px;margin:0 0 8px}.how li{margin:4px 0}
.pdf{display:inline-block;margin:14px 0 0;padding:11px 18px;border:1.5px solid #1B1B1D;border-radius:8px;color:#1B1B1D;text-decoration:none;font-weight:700}
.pdf:hover{background:#1B1B1D;color:#fff}
h2{font-size:26px;font-weight:600;margin:46px 0 2px}
.when{color:#4A4A4F;margin:0}
h3{font-size:18px;font-weight:600;color:#6F2D23;margin:24px 0 4px}
ul.c{list-style:none;margin:0;padding:0}
ul.c li{display:grid;grid-template-columns:26px 40px 1fr;gap:8px;padding:9px 0;border-bottom:1px solid #D4D4D8;align-items:start}
ul.c input{appearance:none;width:24px;height:24px;margin:0;border:1.5px solid #1B1B1D;border-radius:50%;background:#fff;cursor:pointer}
ul.c input:checked{background:#6F2D23;border-color:#6F2D23;box-shadow:inset 0 0 0 4px #fff}
@media(forced-colors:active){ul.c input{appearance:auto}}
.n{font-weight:700}label{font-weight:700;cursor:pointer}.can{display:block}
.top{display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap}
.tags{display:flex;gap:6px;align-items:center;flex-wrap:wrap;font-size:14px;color:#4A4A4F}
.tag{border:1px solid #55555A;border-radius:20px;padding:1px 10px;color:#1B1B1D}
@page{size:letter;margin:.55in .6in .6in;@bottom-left{content:"BIO 004 Human Anatomy \\00B7  Competency List";font:8pt sans-serif}@bottom-right{content:"Dr. Sharilyn Rennie \\00B7  " counter(page) " of " counter(pages);font:8pt sans-serif}}
@media print{
 body{font-size:9.4pt;line-height:1.28}main{max-width:none;padding:0}.skip,.pdf,.web{display:none}
 h1{font-size:28pt}.by{margin:4pt 0 8pt}.how li{margin:1pt 0}
 h2{font-size:15pt;margin:16pt 0 0;border-top:1.2px solid #1B1B1D;padding-top:7pt}
 h3{font-size:10.6pt;color:#1B1B1D;margin:8pt 0 0}
 h2,.when,h3{break-after:avoid}
 ul.c li{grid-template-columns:13pt 21pt 1fr;gap:4pt;padding:2.6pt 0;break-inside:avoid;border-color:#A0A0A5}
 ul.c input{width:10pt;height:10pt;border-width:1px;margin-top:1.5pt}
 .top{flex-wrap:nowrap}.tags{font-size:8.2pt;color:#1B1B1D;flex:none;gap:4pt;align-items:flex-start}.tag{padding:0 5pt;border-width:.8px;line-height:1.25}
 .when,.by{color:#1B1B1D}
}
"""

SAVE = """<script>
(function(){var K='bio004-competency-list',d={};try{d=JSON.parse(localStorage.getItem(K))||{}}catch(x){}
document.querySelectorAll('ul.c input').forEach(function(b){b.checked=!!d[b.id];b.addEventListener('change',function(){d[b.id]=b.checked;try{localStorage.setItem(K,JSON.stringify(d))}catch(x){}})})})();
</script>"""


def items(rows):
    out, last = [], None
    for r in rows:
        if r["Topic"] != last:
            out.append(("</ul>" if last else "") + f'<h3>{e(topic(r["Topic"]))}</h3><ul class="c">')
            last = r["Topic"]
        n, p = r["Number"], r["Practical exam"].replace("Practical Exam", "Practical")
        tags = "".join(f'<span class="tag">{t}</span>' for k, t in (("LEC", "Lecture"), ("LAB", "Lab")) if k in r["Type"])
        out.append(f'<li><input type="checkbox" id="c{n}"><span class="n">{n}</span>'
                   f'<div><div class="top"><label for="c{n}">{e(r["Competency"])}</label> <span class="tags">{e(p)} {tags}</span></div>'
                   f'<span class="can">{e(r["You should be able to"])}</span></div></li>')
    return "".join(out) + "</ul>"


def main():
    rows = list(csv.DictReader(open(ROOT / "bio004-solano-competencies-master.csv", encoding="utf-8-sig")))
    body, used, before = [], 0, None
    for r in rows:  # a lecture competency without an exam date belongs to the module of the one before it
        r["module"] = r["Lecture exam"] or (before if "LEC" in r["Type"] else "")
        before = r["module"] or before
    for n, exam, date, _ in MODULES:
        part = [r for r in rows if r["module"] == exam]
        used += len(part)
        bones = [r["Number"] for r in part if not r["Lecture exam"]]
        extra = f'. Bones ({bones[0]} to {bones[-1]}) are on Practical II, {PRACTICALS["II"]}.' if bones else ""
        body.append(f'<h2>Module {n}</h2><p class="when">{exam}, {date} · {len(part)} competencies{extra}</p>{items(part)}')
    only = [r for r in rows if not r["module"]]
    body.append(f'<h2>Lab practicals</h2><p class="when">Muscles, vessels and nerves you learn in lab · {len(only)} competencies</p>{items(only)}')
    assert used + len(only) == len(rows), "a competency was left out"
    dates = ", ".join(f"Practical {k} {v}" for k, v in PRACTICALS.items())
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>BIO 004 Competency List, Spring 2027</title>
{HEAD}
<style>{CSS}</style></head><body>
<a class="skip" href="#main">Skip to the list</a>
<main id="main"><h1>Competency List</h1>
<p class="by">BIO 004 Human Anatomy, Spring 2027 · Dr. Sharilyn Rennie · {len(rows)} competencies</p>
<ul class="how">
<li>Every lecture exam and lab practical is written from this list. Each competency is one thing you should be able to do.</li>
<li>The numbers match your brain dump sheets, notes and study tools.</li>
<li>The tags say where you learn it: Lecture, Lab, or both. If it is on a lab practical, the practical is named beside the tags. {dates}.</li>
<li>Fill in a circle only when you can do it from memory, without your notes.<span class="web"> Your circles save on this device.</span></li>
</ul>
<a class="pdf" href="BIO004-Competency-List.pdf" target="_blank" rel="noopener">Print this list (PDF)</a>
{"".join(body)}
</main>{SAVE}{HEIGHT_SENDER}</body></html>"""
    src = ROOT / "competency-list.html"
    src.write_text(page, "utf8")
    out = str(ROOT / "BIO004-Competency-List.pdf")
    print_pdf.main([str(src), out])
    pdf_footer_artifacts.mark_footers(out)  # page numbers are decoration, not content


if __name__ == "__main__":
    main()
