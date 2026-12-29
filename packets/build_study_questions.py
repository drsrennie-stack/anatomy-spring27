#!/usr/bin/env python3
"""Question study guide: every lecture competency as a question, with smaller questions under it. No answers.

Reads packets/study-questions.json (questions only: this repo is public, never add answers here) and
bio004-solano-competencies-master.csv, which decides the module. Writes
  study-questions.html                 accessible web page, all five modules
  BIO004-Study-Questions.pdf           the whole course, tagged, for printing

Run: python3 packets/build_study_questions.py     then check the PDF with veraPDF (PDF/UA-1)
"""
import csv
import html
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "packets"))
import pdf_footer_artifacts  # noqa: E402
import print_pdf  # noqa: E402
from build_note_sheets_spring import HEAD, HEIGHT_SENDER, MODULES, topic  # noqa: E402

e = html.escape

CSS = """
*{box-sizing:border-box}
body{margin:0;background:#fff;color:#1B1B1D;font:17px/1.5 'Plain Digits','Atkinson Hyperlegible',sans-serif}
h1,h2,h3,h4{font-family:'Plain Digits','Plus Jakarta Sans',sans-serif;margin:0;text-wrap:balance;word-spacing:.08em}
a{color:#6F2D23}a:focus-visible{outline:3px solid #1B1B1D;outline-offset:3px}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;background:#fff;padding:10px 14px;z-index:9}
main{max-width:820px;margin:0 auto;padding:40px 22px 60px}
h1{font-weight:300;font-size:clamp(34px,6vw,50px);line-height:1.1;letter-spacing:-.02em}
.by,.when{color:#4A4A4F;margin:8px 0 14px}.when{margin:0}
.how{padding-left:22px;margin:0}.how li{margin:4px 0}
.jump{display:flex;flex-wrap:wrap;gap:8px 20px;list-style:none;padding:0;margin:18px 0 0}.jump a{display:inline-block;padding:6px 0}
.pdf{display:inline-block;margin:14px 0 0;padding:11px 18px;border:1.5px solid #1B1B1D;border-radius:8px;color:#1B1B1D;text-decoration:none;font-weight:700}
.pdf:hover{background:#1B1B1D;color:#fff}
h2{font-size:28px;font-weight:600;margin:54px 0 2px}
h3{font-size:18px;font-weight:600;color:#6F2D23;margin:30px 0 0}
.comp{margin:20px 0 0}.name{font-size:14px;color:#4A4A4F;margin:0}
h4{font-size:19px;line-height:1.3;font-weight:600}
.comp ol{list-style:none;margin:8px 0 0;padding:0}.comp li{display:grid;grid-template-columns:64px 1fr;padding:4px 0}
@page{size:letter;margin:.55in .6in .6in;@bottom-left{content:"BIO 004 Human Anatomy \\00B7  Study Questions";font:8pt sans-serif}@bottom-right{content:"Dr. Sharilyn Rennie \\00B7  " counter(page) " of " counter(pages);font:8pt sans-serif}}
@media print{
 body{font-size:9.2pt;line-height:1.3}main{max-width:none;padding:0}.skip,.pdf,.jump{display:none}
 h1{font-size:28pt}.by{margin:4pt 0 8pt}.by,.when,.name{color:#1B1B1D}
 .mod{break-before:page}.mod.first{break-before:auto}
 h2{font-size:17pt;margin:0}.mod.first h2{margin-top:14pt;border-top:1.2px solid #1B1B1D;padding-top:8pt}
 .two{columns:2;column-gap:.32in;margin-top:7pt}
 h3{font-size:10.6pt;color:#1B1B1D;margin:9pt 0 0;border-bottom:1px solid #1B1B1D;padding-bottom:2pt}.two>h3:first-child{margin-top:0}
 h2,.when,h3,.name,h4{break-after:avoid}
 .comp{margin:7pt 0 0}.name{font-size:8.2pt}h4{font-size:9.8pt;font-weight:700;break-inside:avoid;word-spacing:.12em}
 .comp ol{margin:2pt 0 0}.comp li{grid-template-columns:31pt 1fr;padding:1.1pt 0;break-inside:avoid}
 .comp li:first-child,.comp li:nth-last-child(2){break-after:avoid}
}
"""


def main():
    qs = json.loads((ROOT / "packets/study-questions.json").read_text("utf8"))
    rows = list(csv.DictReader(open(ROOT / "bio004-solano-competencies-master.csv", encoding="utf-8-sig")))
    body, jump, used, total = [], [], set(), 0
    for n, exam, date, _ in MODULES:
        part, last, out = [r for r in rows if r["Lecture exam"] == exam], None, []
        for r in part:
            k, name = r["Number"], topic(r["Topic"])
            q = qs[k]
            used.add(k)
            total += len(q["questions"])
            if name != last:
                out.append(f"<h3>{e(name)}</h3>")
                last = name
            li = "".join(f"<li><span>{k}.{i}</span><span>{e(t)}</span></li>" for i, t in enumerate(q["questions"], 1))
            out.append(f'<div class="comp" id="c{k}"><p class="name">Competency {k} · {e(r["Competency"])}</p><h4>{e(q["ask"])}</h4><ol>{li}</ol></div>')
        jump.append(f'<li><a href="#m{n}">Module {n}</a></li>')
        body.append(f'<section class="mod{" first" if n == 1 else ""}" aria-labelledby="m{n}"><h2 id="m{n}">Module {n}</h2>'
                    f'<p class="when">{exam}, {date} · {len(part)} competencies</p><div class="two">{"".join(out)}</div></section>')
    assert used == set(qs), "a competency has questions but no lecture exam, or the other way round"
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>BIO 004 Study Questions, Spring 2027</title>
{HEAD}
<style>{CSS}</style></head><body>
<a class="skip" href="#m1">Skip to Module 1</a>
<main><h1>Study Questions</h1>
<p class="by">BIO 004 Human Anatomy, Spring 2027 · Dr. Sharilyn Rennie · {len(used)} lecture competencies, {total:,} questions</p>
<ul class="how">
<li>Every lecture competency is written as a question. The smaller questions under it cover what you need to know to answer it.</li>
<li>Answer on your own paper as you watch the videos and read the notes. Then try again without looking.</li>
<li>The numbers match your competency list and brain dump sheets.</li>
</ul>
<ul class="jump">{"".join(jump)}</ul>
<a class="pdf" href="BIO004-Study-Questions.pdf" target="_blank" rel="noopener">Print the questions (PDF)</a>
{"".join(body)}
</main>{HEIGHT_SENDER}</body></html>"""
    src, out = ROOT / "study-questions.html", str(ROOT / "BIO004-Study-Questions.pdf")
    src.write_text(page, "utf8")
    print_pdf.main([str(src), out])
    pdf_footer_artifacts.mark_footers(out)


if __name__ == "__main__":
    main()
