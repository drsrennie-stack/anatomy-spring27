#!/usr/bin/env python3
"""Print versions of the schedule, from the schedule and competency CSVs.

  BIO004-Course-Map-Student.pdf    for students (the web version is course-map.html)
  BIO004-Instructor-Guide.pdf      same days plus a Ready checklist (web version: instructor-sequence.html)

Run after any change to the CSVs:  python3 tools/sequence/build_course_map_pdf.py
The PDFs are tagged by tools/print_pdf.py. Check them with veraPDF (PDF/UA-1).
"""
import csv
import datetime as dt
import html
import pathlib
import re
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import print_pdf  # noqa: E402

e = html.escape
read = lambda n: list(csv.DictReader(open(ROOT / n, encoding="utf8", newline="")))
DAYS, COMPS = read("bio004-solano-spring2027-schedule.csv"), read("bio004-solano-competencies-master.csv")
NAME = {int(c["Number"]): c["Competency"] for c in COMPS}
TOPICS = {
    "Midterm Exam I": "Foundations, cell, tissues (with the basics of bone and cartilage), skin",
    "Midterm Exam II": "Bone in detail, joints, blood, heart",
    "Midterm Exam III": "Muscle, vessels, lymphatic, respiratory, digestive",
    "Midterm Exam IV": "Endocrine, urinary, reproductive",
    "Final Lecture Exam": "Nervous system",
}
EXAMS = list(TOPICS)
CSS = """
@page{size:letter landscape;margin:.5in .55in}
*{box-sizing:border-box}
body{margin:0;color:#1B1B1D;font:8.6pt/1.36 'Plain Digits','Atkinson Hyperlegible',sans-serif}
h1,h2{font-family:'Plus Jakarta Sans',sans-serif;margin:0}
h1{font-weight:300;font-size:34pt;letter-spacing:-.02em;line-height:1.1}
h2{font-weight:600;font-size:13pt;margin:0 0 5pt}
.eb{font-weight:700;margin:0 0 6pt}.sub{color:#4A4A4F;margin:4pt 0 0;font-size:10pt}
.key{display:grid;grid-template-columns:repeat(4,1fr);gap:.22in;margin:.24in 0 .26in}
.key h2{font-size:11pt;margin:0 0 3pt}.key p{margin:0}
table{border-collapse:collapse;width:100%}
th,td{text-align:left;vertical-align:top;padding:4.5pt 7pt 5pt 0;border-bottom:.7px solid #B9B9BE}
thead th{border-bottom:1.4px solid #1B1B1D;font-weight:700}
tr{break-inside:avoid}tbody tr:last-child{break-before:avoid}tbody th{font-weight:700}
.front{break-after:page}.two{display:grid;grid-template-columns:2.1fr 1fr;gap:.35in}
.part{break-before:page}.part:first-of-type{break-before:auto}
.t{font-weight:700;margin:0 0 2pt}.w{margin:0 0 2pt;color:#4A4A4F}
ul{list-style:none;margin:2pt 0 0;padding:0}li{margin:0}
.off td,.off th{color:#4A4A4F;font-weight:400}
.ex td,.ex th{border-top:1.4px solid #1B1B1D;border-bottom:1.4px solid #1B1B1D}
.bx::before{content:"";display:inline-block;width:7pt;height:7pt;border:.9px solid #1B1B1D;border-radius:1.5pt;margin-right:4pt;vertical-align:-1pt}
.nw,.two th{white-space:nowrap}
.foot{margin:10pt 0 0;color:#4A4A4F}
"""
FONTS = f"""<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Plus+Jakarta+Sans:wght@300;600&display=swap" rel="stylesheet">
<style>@font-face{{font-family:'Plain Digits';src:url({(ROOT / 'fonts/plain-digits-400.ttf').as_uri()});font-weight:100 599;unicode-range:U+30-39;size-adjust:94%}}
@font-face{{font-family:'Plain Digits';src:url({(ROOT / 'fonts/plain-digits-700.ttf').as_uri()});font-weight:600 900;unicode-range:U+30-39;size-adjust:94%}}</style>"""


def nice(d):
    x = dt.date.fromisoformat(d)
    return f"{x:%a} {x:%b} {x.day}"


def exam_title(t):
    t = re.sub(r"\b(MIDTERM|PRACTICAL|FINAL|LECTURE|EXAM)\b", lambda m: m[0].title(), t)
    return t


def comps(text):
    ns = sorted(int(n) for n in re.findall(r"\d+", text))
    return "<ul>" + "".join(f"<li><b>{n}</b> {e(NAME[n])}</li>" for n in ns) + "</ul>" if ns else ""


def prep(text):
    return "".join(f'<p class="w" style="color:inherit">{e(p.strip())}</p>' for p in text.split(";") if p.strip())


def ready(r):
    out, lab, test = [], r["Lab"], r["Test"]
    if r["Lecture"].startswith("MIDTERM") or lab == "FINAL LECTURE EXAM":
        out.append("Exam printed")
    if r["Lecture format"].startswith("TBL"):
        out += ["iRAT and tRAT", "Application activity"]
    if r["Lecture format"] == "Walkthrough":
        out += ["Walkthrough or slides open", "Next pre-work posted"]
    if lab.startswith("PRACTICAL"):
        out += ["Stations tagged", "Timer and answer sheets"]
    elif r["Lab competencies"]:
        out += ["Models set out", "Structure list"]
    out += re.findall(r"Lab quiz \d+", test)
    return "<ul>" + "".join(f'<li class="bx">{e(x)}</li>' for x in out) + "</ul>"


def row(r, guide):
    day = f'<th scope="row">{nice(r["Date"])}</th>'
    wk = f'<td>{r["Week"] or "Off"}</td>'
    lec, lab = r["Lecture"], r["Lab"]
    cols = 5 if guide else 4
    if lec.startswith(("Holiday", "Spring break")):
        return f'<tr class="off">{wk}{day}<td colspan="{cols}">{e(lec)}</td></tr>'
    is_exam = lec.startswith("MIDTERM") or lab.startswith("PRACTICAL") or lab == "FINAL LECTURE EXAM"
    fmt = r["Lecture format"]
    head = f'<p class="t">{e(fmt + ": " if fmt else "")}{e(exam_title(lec))}</p>'
    if r["Lesson"]:
        head += f'<p class="w">Chapter {e(r["Chapter"])}, {r["Lesson"]}. Tested on {e(r["Lecture exam block"])}.</p>'
    cells = [prep(r["Before class"]) or "None", head + comps(r["Lecture competencies"]),
             (f'<p class="t">{e(exam_title(lab))}</p>' if lab else "") + comps(r["Lab competencies"]),
             prep(r["Test"]) or "None"]
    if guide:
        cells.append(ready(r))
    return f'<tr class="{"ex" if is_exam else ""}">{wk}{day}' + "".join(f"<td>{c}</td>" for c in cells) + "</tr>"


def runs(ds):
    """Lessons as ranges, because an exam block can skip days: "L08 to L09, L13 to L18"."""
    out = []
    for n in (int(r["Lesson"][1:]) for r in ds):
        if out and n == out[-1][1] + 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return ", ".join(f"L{a:02d}" + (f" to L{b:02d}" if b > a else "") for a, b in out)


def page(guide):
    # Days run in date order. Each part ends on the day of its lecture exam.
    parts, now = [], []
    for r in DAYS:
        now.append(r)
        if any(x in r["Test"].split("; ") for x in EXAMS):
            parts.append(now)
            now = []
    assert not now and len(parts) == 5
    heads = ["Week", "Date", "Do before class", "Lecture", "Lab", "Quiz or test"] + (["Ready"] if guide else [])
    widths = [4.5, 8.5, 17, 28, 24, 18] if not guide else [4.5, 8, 15, 25.5, 22, 12, 13]
    body = ""
    for x, rows in zip(EXAMS, parts):
        ws = [r["Week"] for r in rows if r["Week"]]
        cg = "".join(f'<col style="width:{w}%">' for w in widths)
        body += (f'<section class="part"><h2>Weeks {ws[0]} to {ws[-1]}, up to {'the ' if x.startswith('Final') else ''}{x}</h2><table><colgroup>{cg}</colgroup><thead><tr>'
                 + "".join(f'<th scope="col">{h}</th>' for h in heads) + "</tr></thead><tbody>"
                 + "".join(row(r, guide) for r in rows) + "</tbody></table></section>")
    lec = ""
    for x in EXAMS:
        ds = [r for r in DAYS if r["Lecture exam block"] == x]
        when = next(r["Date"] for r in DAYS if x in r["Test"].split("; "))
        ch = sorted({int(r["Chapter"]) for r in ds})
        lec += (f'<tr><th scope="row">{x}</th><td class="nw">{nice(when)}</td><td>{", ".join(map(str, ch))}</td><td>{TOPICS[x]}</td>'
                f'<td class="nw">{runs(ds)}</td></tr>')
        # The chapter list printed on the exam day must agree with the lessons.
        shown = next((r["Lecture"] for r in DAYS if r["Lecture"] == r["Lecture"] and r["Lecture"].startswith("MIDTERM") and x in r["Test"].split("; ")), "")
        assert not shown or sorted(map(int, re.findall(r"\d+", shown))) == ch, (x, shown, ch)
    prac = "".join(f'<tr><th scope="row">{t}</th><td>{nice(r["Date"])}</td></tr>'
                   for r in DAYS for t in r["Test"].split("; ") if t.startswith("Practical"))
    n_tbl = sum(r["Lecture format"].startswith("TBL") for r in DAYS)
    n_wt = sum(r["Lecture format"] == "Walkthrough" for r in DAYS)
    if guide:
        key = [("Monday: TBL", f"{n_tbl} sessions: iRAT, tRAT, appeals, application. Lab ends with a lab brain dump."),
               ("Wednesday: Walkthrough or active learning", f"{n_wt} walkthroughs, one part of the picture at a time, or an active learning activity. Class ends with a lecture brain dump."),
               ("Lab: hands on", "Models first, tagged structures second. No TBL in lab."),
               ("Tests", "The Ready column lists what to have printed, posted or set out for each day.")]
    else:
        key = [("Monday: TBL", "Finish the pre-work first. In class: iRAT alone, tRAT with your team, then the application activity."),
               ("Wednesday: Walkthrough or active learning", "We go through the topic together, one part at a time, or do an active learning activity. Class ends with a brain dump from memory."),
               ("Lab: hands on", "Models first, many structures tagged. Then you tag them yourself. No TBL in lab."),
               ("Tests", "TBL tests every TBL Monday, lab quizzes, four midterms, five lab practicals and a Final Lecture Exam.")]
    title = "Instructor Guide" if guide else "Course Map"
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>BIO 004 {title} · Spring 2027</title>{FONTS}<style>{CSS}</style></head><body>
<section class="front"><p class="eb">BIO 004 · Human Anatomy · Solano Community College · Spring 2027, Monday and Wednesday</p>
<h1>{title}</h1><p class="sub">{"Every class day with a checklist of what to have ready." if guide else "Same rhythm every week. Prepare, retrieve, draw it from memory."} Dr. Sharilyn Rennie</p>
<div class="key">{"".join(f"<div><h2>{a}</h2><p>{b}</p></div>" for a, b in key)}</div>
<div class="two"><div><h2>Lecture exams</h2><table><thead><tr><th scope="col">Exam</th><th scope="col">Date</th><th scope="col">Chapters</th><th scope="col">Topics</th><th scope="col">Lessons</th></tr></thead><tbody>{lec}</tbody></table></div>
<div><h2>Lab practicals</h2><table><thead><tr><th scope="col">Exam</th><th scope="col">Date</th></tr></thead><tbody>{prac}</tbody></table></div></div>
<p class="foot">Bone (Chapter 6) is taught Mon Feb 8, before Midterm Exam I, and is tested in detail on Midterm Exam II. Muscle (Chapters 10 and 11) is taught Feb 22 and 24, before Midterm Exam II, and is tested on Midterm Exam III. The numbers beside each topic are competency numbers.</p></section>
{body}</body></html>"""


def main():
    with tempfile.TemporaryDirectory() as t:
        pairs = []
        for guide, name in ((False, "BIO004-Course-Map-Student"), (True, "BIO004-Instructor-Guide")):
            src = pathlib.Path(t) / f"{name}.html"
            src.write_text(page(guide), "utf8")
            pairs += [str(src), str(ROOT / f"{name}.pdf")]
        print_pdf.main(pairs)


if __name__ == "__main__":
    main()
