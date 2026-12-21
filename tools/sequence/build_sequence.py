"""Build the course sequence pages from bio004-solano-spring2027-schedule.csv.

Usage (from the repo root): python3 tools/sequence/build_sequence.py
Writes course-sequence.html (students) and instructor-sequence.html (Dr. Rennie only).
Rhythm: Monday is the TBL day, Wednesday is the image walkthrough day, lab follows lecture.
"""
import csv
import datetime as dt
import html
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
CSV = os.path.join(ROOT, "bio004-solano-spring2027-schedule.csv")

LOOPS = "Loops"
# Image sources for each walkthrough (her Loops image sets and slide images), and gaps.
WALK = {
    "L01": ("Next to build", "Loops: Intro (44 stations); slide images m1-foundations-bodyplan", ""),
    "L03": ("Next to build", "Loops: Tissues and Tissues II (61 stations); slide images m1-tissues", ""),
    "L05": ("Sample built", "Slide images m1-integumentary (7); Loops: Skin (12 stations)", "No nail image yet"),
    "L07": ("Planned", "Loops: Appendicular, Bone and Axial II (partial)", "Need joint model or cadaver images (synovial joint, ligaments, menisci)"),
    "L09": ("Planned", "Loops: Muscles upper, lower, head; cadaver UE, forearm, upper leg, lower leg; abdominal muscles", ""),
    "L11": ("Planned", "Loops: Heart (78 stations)", ""),
    "L14": ("Planned", "None found", "Need lymph node, spleen, thymus, tonsil images"),
    "L16": ("Planned", "Loops: Respiratory (72) and Pharynx (13)", ""),
    "L18": ("Planned", "Loops: Esophagus, Stomach, Colon, Liver, Pancreas, Parotid", ""),
    "L19": ("Planned", "Loops: adrenal (Urinary set) and pancreas only", "Need pituitary, thyroid, parathyroid, pineal, thymus images"),
    "L21": ("Planned", "Loops: Urinary (21) and Renal model (34)", ""),
    "L23": ("Planned", "Loops: Female reproductive (10) and Reproductive cadaver (24)", ""),
    "L24": ("Planned", "Loops: Spinal cord (meninges) and Tissues (neuron); CNS atlas slides in project files", "Need CSF and ventricle images beyond the midsagittal brain"),
    "L26": ("Planned", "Loops: Brain lateral, midsagittal, inferior, Circle of Willis; CNS atlas slides", ""),
    "L28": ("Planned", "Loops: Cranial nerves (12) and Spinal cord and nerves (47)", ""),
}
BUILT = {"L05": "walkthroughs/walk-l05-integumentary.html"}

CSS = """
:root{color-scheme:light;--ink:#1B1B1D;--ox:#8B3A2E;--oxd:#6F2D23;--gold:#C9A14A;--gray:#4A4A4F;--line:#E5E5E7;--tint:#F4F4F5}
*{box-sizing:border-box;min-width:0}
[hidden]{display:none!important}
body{margin:0;background:#fff;color:var(--ink);font:16px/1.55 'Atkinson Hyperlegible',system-ui,sans-serif}
em,i{font-style:normal;font-weight:600}
h1,h2,h3,.eyebrow,.stopname,.num,.mark,.btn,.count,summary,.wk,.tag,.rhythm b,.bn,.m{font-family:'Plus Jakarta Sans',system-ui,sans-serif}
a{color:var(--ox)}
.skip{position:absolute;left:-999px;top:8px}.skip:focus{left:12px;background:var(--ink);color:#fff;padding:10px 14px;z-index:9}
.wrap{max-width:980px;margin:0 auto;padding:22px max(16px,3vw) 48px}
.eyebrow{font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--ox);margin:0 0 4px}
h1{font-size:clamp(28px,4vw,40px);line-height:1.05;font-weight:800;letter-spacing:-.02em;margin:0 0 10px}
h1 .acc{font-family:'Outfit',system-ui,sans-serif;font-weight:200;color:var(--ox);letter-spacing:0}
.intro{max-width:680px;margin:0 0 16px;color:var(--gray)}
.rule{height:1px;background:var(--gold);margin:16px 0 18px}
.rhythm{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin:0 0 22px}
@media(max-width:700px){.rhythm{grid-template-columns:minmax(0,1fr)}}
.rhythm div{border-top:1px solid var(--gold);padding-top:10px}
.rhythm b{display:block;font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--ox)}
.rhythm h3{margin:2px 0 4px;font-size:19px}
.rhythm p{margin:0;font-size:14.5px;color:var(--gray)}
h2{font-size:22px;font-weight:800;margin:26px 0 8px}
details{border-top:1px solid var(--line)}
details:last-of-type{border-bottom:1px solid var(--line)}
summary{cursor:pointer;list-style:none;display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 14px;padding:12px 4px;min-height:48px}
summary::-webkit-details-marker{display:none}
summary::before{content:'+';font-weight:800;color:var(--ox);width:14px}
details[open] summary::before{content:'\\2212'}
summary .wk{font-weight:800;min-width:76px}
summary .dates{color:var(--gray);font-size:14px;min-width:120px}
summary .what{font-weight:600}
summary .now{font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#fff;background:var(--ox);padding:2px 8px}
.day{display:grid;grid-template-columns:110px minmax(0,1fr);gap:4px 18px;padding:12px 4px 14px 32px;border-top:1px solid var(--line)}
@media(max-width:600px){.day{grid-template-columns:minmax(0,1fr);padding-left:8px}}
.day .when{font-weight:800}
.day .when span{display:block;font-size:13px;font-weight:700;color:var(--ox);letter-spacing:.06em;text-transform:uppercase}
.day h3{margin:0 0 6px;font-size:17px}
.day dl{margin:0;display:grid;grid-template-columns:minmax(0,max-content) minmax(0,1fr);gap:2px 12px;font-size:15px}
.day dt{font-weight:700;color:var(--ox)}
.day dd{margin:0}
.day ol{margin:0;padding-left:20px}
.inst{margin-top:8px;padding:8px 10px;background:var(--tint);font-size:14.5px}
.inst dt{color:var(--ink)}
.tag{display:inline-block;font-size:12px;font-weight:800;padding:1px 7px;border:1px solid var(--ox);color:var(--ox);margin-left:6px;vertical-align:2px}
.tag.built{background:var(--ox);color:#fff}
.tag.gap{border-color:var(--gray);color:var(--gray)}
.legend{font-size:14px;color:var(--gray)}
.morebtn{font:inherit;font-weight:700;font-size:15px;min-height:44px;padding:10px 18px;margin-top:14px;background:#fff;color:var(--ox);border:1px solid var(--ox);cursor:pointer}
.morebtn:hover{background:var(--tint)}
.links{margin-top:28px;padding-top:12px;border-top:1px solid var(--line);display:flex;flex-wrap:wrap;gap:8px 22px}
.links a{font-weight:700;text-decoration:none;min-height:44px;display:inline-flex;align-items:center}
:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
@media print{details{break-inside:avoid}.links,.skip{display:none}}
body.calm{line-height:1.85;letter-spacing:.01em;word-spacing:.04em}
body.calm *{transition:none!important;animation:none!important}
body.calm .optional{display:none!important}
.calmsw{display:inline-flex;align-items:center;gap:8px;min-height:44px;cursor:pointer;font-size:14px;color:#4A4A4F}
.calmsw input{width:20px;height:20px;accent-color:#8B3A2E}
"""

FONTS = ("<link rel=\"preconnect\" href=\"https://fonts.googleapis.com\">\n"
         "<link rel=\"stylesheet\" href=\"https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Outfit:wght@200&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap\">")

IN_CLASS = {
    "TBL": ["Quiz on the prep (iRAT), on your own", "Same quiz with your team (tRAT)", "Appeals", "Team application problems"],
    "Walkthrough": ["Entry ticket: finished worksheet and drawing packet on your desk", "Warm-up: a short drawing from memory",
                    "Image walkthrough: fill your note packet as each number lights up", "Close: draw it from memory, then check it"],
}
BEFORE_STUDENT = {
    "TBL": "Come ready for the quiz. Your prep is the whole quiz.",
    "Walkthrough": "Print the walkthrough note packet and bring it.",
}
INST_RUN = {
    "TBL": "Phones on backpacks at the front. Late = no TBL credit. iRAT (70% needed for the team boost), tRAT, appeals, 4S application.",
    "Walkthrough": "Check entry tickets for completion points. 3-minute draw-from-memory warm-up. Run the walkthrough page in teaching-notes mode. End with the two draw-from-memory prompts.",
}


def fmt(d):
    return d.strftime("%a %b ") + str(d.day)


def kind(r):
    f = r["Lecture format"]
    if f.startswith("TBL"):
        return "TBL"
    if f == "Walkthrough":
        return "Walkthrough"
    lec = r["Lecture"]
    if lec.startswith("MIDTERM") or lec.startswith("FINAL"):
        return "Exam"
    if "No classes" in lec:
        return "Off"
    return "Other"


def rows():
    with open(CSV, newline="") as f:
        return list(csv.DictReader(f))


def esc(s):
    return html.escape(s or "", quote=False)


def day_html(r, instructor):
    d = dt.date.fromisoformat(r["Date"])
    k = kind(r)
    label = {"TBL": r["Lecture format"], "Walkthrough": "Walkthrough", "Exam": "Exam", "Off": "No class", "Other": "Class"}[k]
    topic = r["Lecture"]
    if k == "Exam":
        topic = topic.split("(")[0].strip().title().replace("Iv", "IV").replace("Iii", "III").replace("Ii", "II").replace("Midterm Exam I", "Midterm Exam I")
    h = [f'<div class="day"><div class="when">{fmt(d)}<span>{esc(label)}</span></div><div>']
    title = esc(topic)
    if instructor and k == "Walkthrough":
        st, src, gap = WALK.get(r["Lesson"], ("Planned", "", ""))
        cls = "built" if st == "Sample built" else ""
        title += f' <span class="tag {cls}">{esc(st)}</span>'
        if gap:
            title += ' <span class="tag gap">Images needed</span>'
    h.append(f"<h3>{title}</h3>")
    dl = []
    if k in ("TBL", "Walkthrough"):
        prep = [p.strip() for p in r["Before class"].split(";") if p.strip()]
        prep.append(BEFORE_STUDENT[k])
        dl.append(("Before class", "<ol>" + "".join(f"<li>{esc(p)}</li>" for p in prep) + "</ol>"))
        dl.append(("In class", "<ol>" + "".join(f"<li>{esc(p)}</li>" for p in IN_CLASS[k]) + "</ol>"))
        if k == "Walkthrough" and r["Lesson"] in BUILT and not instructor:
            dl.append(("Walkthrough", f'<a href="{BUILT[r["Lesson"]]}" target="_top">Open the image walkthrough</a>'))
    if r["Lab"]:
        dl.append(("Lab", esc(r["Lab"])))
    tests = r["Test"]
    if tests:
        dl.append(("Due or tested", esc(tests)))
    if dl:
        h.append("<dl>" + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in dl) + "</dl>")
    if instructor and k in ("TBL", "Walkthrough"):
        idl = [("Lesson", f'{esc(r["Lesson"])} · Chapter {esc(r["Chapter"])} · {esc(r["Lecture exam block"])}'),
               ("Competencies", esc(r["Lecture competencies"])),
               ("Run it", esc(INST_RUN[k]))]
        if k == "Walkthrough":
            st, src, gap = WALK.get(r["Lesson"], ("Planned", "", ""))
            idl.append(("Images", esc(src)))
            if gap:
                idl.append(("Still need", esc(gap)))
            if r["Lesson"] in BUILT:
                idl.append(("Files", f'<a href="{BUILT[r["Lesson"]]}" target="_top">walkthrough</a> · '
                                     f'<a href="{BUILT[r["Lesson"]].replace(".html", "-packet.html")}" target="_top">note packet</a>'))
            idl.append(("Build", "Image walkthrough page + printable note packet (same numbers)"))
        else:
            idl.append(("Build", "iRAT and tRAT, appeals form, 4S application problems"))
        if r["Lab competencies"]:
            idl.append(("Lab competencies", esc(r["Lab competencies"])))
        h.append('<dl class="inst">' + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in idl) + "</dl>")
    h.append("</div></div>")
    return "".join(h)


def week_summary(days):
    parts = []
    for r in days:
        k = kind(r)
        if k == "TBL":
            parts.append(f'TBL: {r["Lecture"]}')
        elif k == "Walkthrough":
            parts.append(f'Walkthrough: {r["Lecture"]}')
        elif k == "Exam":
            parts.append(r["Lecture"].split("(")[0].strip().title().replace("Iv", "IV").replace("Iii", "III").replace("Ii", "II"))
        elif k == "Off":
            parts.append("No class " + fmt(dt.date.fromisoformat(r["Date"])).split(" ", 1)[1])
    return " · ".join(parts)


def build(instructor):
    data = rows()
    weeks = []
    for r in data:
        key = r["Week"] or "Break"
        if not weeks or weeks[-1][0] != key:
            weeks.append((key, []))
        weeks[-1][1].append(r)
    out = []
    for key, days in weeks:
        d0 = dt.date.fromisoformat(days[0]["Date"])
        d1 = dt.date.fromisoformat(days[-1]["Date"])
        name = "Spring break" if key == "Break" else f"Week {key}"
        dates = f"{fmt(d0)} to {fmt(d1)}" if d0 != d1 else fmt(d0)
        out.append(f'<details data-start="{d0.isoformat()}" data-end="{(d1 + dt.timedelta(days=4)).isoformat()}">'
                   f'<summary><span class="wk">{name}</span><span class="dates">{dates}</span>'
                   f'<span class="what">{esc(week_summary(days))}</span></summary>'
                   + "".join(day_html(r, instructor) for r in days) + "</details>")
    who = "Instructor" if instructor else "Student"
    title = "Course sequence" + (" (instructor)" if instructor else "")
    intro = ("The same sequence students see, plus what to build and how to run each day. Tags show the walkthrough build status. "
             "Gray tags mark walkthroughs that still need images.") if instructor else \
        ("The whole semester in one place. Open a week to see what to do before class, what happens in class, and what is tested. "
         "Only this week shows. The button under it opens the whole semester.")
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · BIO 004 Spring 2027</title>
<meta name="claude:search" content="A week-by-week course sequence for a human anatomy class. Each week opens to show the Monday team-based learning day, the Wednesday image walkthrough day and the lab, with what to do before class and what happens in class. White page with dark red accents.">
{FONTS}
<style>{CSS}</style>
</head>
<body data-view="{'instructor' if instructor else 'student'}">
<a class="skip" href="#weeks">Skip to the weeks</a>
<div class="wrap">
<div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px"><p class="eyebrow">BIO 004 Human Anatomy · Spring 2027 · {who}</p><label class="calmsw" for="calm"><input type="checkbox" id="calm"> Calm mode</label></div>
<h1>Course <span class="acc">sequence</span></h1>
<p class="intro">{intro}</p>
<div class="rule" aria-hidden="true"></div>
<div class="rhythm optional">
<div><b>Monday</b><h3>TBL day</h3><p>Prep first: worksheet, slides and lecture videos. In class: quiz alone, quiz with your team, then team problems.</p></div>
<div><b>Wednesday</b><h3>Walkthrough day</h3><p>Model, cadaver and slide images, one structure at a time. You fill your note packet as each number lights up.</p></div>
<div><b>Lab</b><h3>Work time</h3><p>Hands on the models and specimens. Lab is for practice, so come having watched the videos.</p></div>
</div>
<h2 id="weeks">Week by week</h2>
<p class="legend optional">Holidays and exam days are listed in their week.</p>
{''.join(out)}
<p><button type="button" class="morebtn" id="allweeks" aria-expanded="false" hidden>Show the whole semester</button></p>
<nav class="links" aria-label="Related pages"><a href="learning-guide.html" target="_top">Learning Guide</a><a href="course-map.html" target="_top">Course map</a><a href="syllabus.html" target="_top">Syllabus</a></nav>
<p class="legend">Dr. Sharilyn Rennie · BIO 004 Human Anatomy · Solano Community College</p>
</div>
<script>
{{const t=new Date(),pad=n=>String(n).padStart(2,'0'),today=`${{t.getFullYear()}}-${{pad(t.getMonth()+1)}}-${{pad(t.getDate())}}`;
const ds=[...document.querySelectorAll('details')];let hit=ds.find(d=>today>=d.dataset.start&&today<=d.dataset.end);
if(!hit&&today<ds[0].dataset.start)hit=ds[0];
if(document.body.dataset.view==='student'){{const btn=document.getElementById('allweeks');ds.forEach(d=>{{if(d!==hit)d.hidden=true;}});btn.hidden=false;btn.addEventListener('click',()=>{{const show=btn.getAttribute('aria-expanded')!=='true';ds.forEach(d=>{{if(d!==hit)d.hidden=!show;}});btn.setAttribute('aria-expanded',String(show));btn.textContent=show?'Show this week only':'Show the whole semester';}});}}
if(hit){{hit.open=true;const s=hit.querySelector('summary');const n=document.createElement('span');n.className='now';n.textContent=today<ds[0].dataset.start?'First week':'This week';s.appendChild(n);}}}}
</script>
<script>
{{const k='bio004-calm',c=document.getElementById('calm');let on=false;try{{on=localStorage.getItem(k)==='1';}}catch(e){{}}
const set=v=>{{document.body.classList.toggle('calm',v);c.checked=v;try{{localStorage.setItem(k,v?'1':'0');}}catch(e){{}}}};set(on);c.addEventListener('change',()=>set(c.checked));}}
</script>
<script>
(function(){{var ID='{"instructor-sequence" if instructor else "course-sequence"}';function s(){{try{{parent.postMessage({{type:'resize',id:ID,height:document.documentElement.scrollHeight}},'*');}}catch(e){{}}}}
window.addEventListener('load',s);window.addEventListener('resize',s);if(window.ResizeObserver)new ResizeObserver(s).observe(document.body);}})();
</script>
</body>
</html>
"""
    path = os.path.join(ROOT, "instructor-sequence.html" if instructor else "course-sequence.html")
    open(path, "w").write(page)
    return path


if __name__ == "__main__":
    print(build(False))
    print(build(True))
