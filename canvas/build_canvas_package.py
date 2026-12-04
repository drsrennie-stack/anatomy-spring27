#!/usr/bin/env python3
"""Build a Canvas import package (.imscc) for BIO 004 Human Anatomy, Spring 2027.

Reads the day-by-day data baked into course-map.html (same data students see on the
course map) and writes Canvas pages and modules:

  Start Here            welcome (home page embed), course map, Learning Guide,
                        syllabus, weekly rhythm, exam dates, office hours (placeholders)
  Week 1 .. Week 18     one page per class day, plus text headers for holidays
  Spring break          text header only
  Study materials       notes packets, lab packets, study guides, videos

Everything imports UNPUBLISHED so it can be reviewed in Canvas first.
No answer keys are linked anywhere.

Run from the repo root:  python3 canvas/build_canvas_package.py
Output: canvas/BIO004-Spring2027-Canvas-Modules.imscc and canvas/preview/*.html
"""
import hashlib, html, json, os, re, zipfile
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "canvas")
SP = "https://drsrennie-stack.github.io/anatomy-spring27/"
FALL = "https://drsrennie-stack.github.io/new-build-bio4-solano/"

# ---------- palette (PRIMARY, dark navy override) ----------
NAVY, GOLD, TERRA_D, MAROON, TINT = "#0B1530", "#B8924A", "#A0522D", "#8B3A2E", "#ECEFF4"
GRAY = "#4A5160"

# ---------- data ----------
cm = open(os.path.join(ROOT, "course-map.html"), encoding="utf-8").read()
D = json.loads(re.search(r'<script[^>]*id="data"[^>]*>(.*?)</script>', cm, re.S).group(1))
DAYS, EXAMS = D["days"], D["exams"]

def spring_url(u):
    """Prefer the Spring copy of a Fall page when the Spring repo has the same file."""
    if u.startswith(FALL):
        fn = u[len(FALL):]
        if os.path.exists(os.path.join(ROOT, fn)):
            return SP + fn
        return u
    if u.startswith("http"):
        return u
    return SP + u

# Spring notes pages that add content beyond the Fall PDFs
SPRING_NOTES = {
    "BIO004-M1-Cavities-Notes.pdf": ("m1-cavities-notes.html", "Body cavities notes (updated for Spring)"),
    "BIO004-M1-Tissues-Notes.pdf": ("m1-tissues-notes.html", "Tissues notes (updated for Spring)"),
    "BIO004-M1-Integumentary-Notes.pdf": ("m1-integumentary-notes.html", "Integumentary notes (updated for Spring)"),
    "BIO004-M2-Bone-Notes.pdf": ("m2-bone-notes.html", "Bone notes (updated for Spring)"),
}
UNIT = {"Midterm Exam I": 1, "Midterm Exam II": 2, "Midterm Exam III": 3, "Midterm Exam IV": 4, "Final Lecture Exam": 5}
PRAC = {"Practical Exam I": "i", "Practical Exam II": "ii", "Practical Exam III": "iii", "Practical Exam IV": "iv", "Practical Exam V": "v"}
EXAM_CH = {"Midterm Exam I": "Chapters 1, 2, 4, 5 and 6", "Midterm Exam II": "Chapters 9, 10, 11, 18 and 19",
           "Midterm Exam III": "Chapters 20, 21, 22 and 23", "Midterm Exam IV": "Chapters 17, 24 and 25",
           "Final Lecture Exam": "Chapters 12, 13, 14 and 15 (nervous system)"}

def is_key(u):
    return bool(re.search(r"KEY|answers|answer-key", u, re.I))

MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
def nice(dstr, short=False):
    y, m, d = map(int, dstr.split("-"))
    wd = date(y, m, d).strftime("%A")
    return (wd[:3] + " " + MON[m-1][:3] + " " + str(d)) if short else (wd + ", " + MON[m-1] + " " + str(d))

def mid(*parts):
    return "g" + hashlib.md5("|".join(map(str, parts)).encode()).hexdigest()

def slug(t):
    s = re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
    return s[:80]

e = html.escape

# ---------- HTML building blocks (inline styles only: Canvas strips <style> and <script>) ----------
def eyebrow(t):
    return f'<p style="margin:0 0 6px;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:{TERRA_D};font-weight:700;">{e(t)}</p>'

def h2(t):
    return f'<h2 style="color:{NAVY};font-weight:800;margin:0 0 8px;">{e(t)}</h2>'

def h3(t):
    return f'<h3 style="color:{TERRA_D};font-weight:600;margin:28px 0 8px;padding-top:12px;border-top:1px solid {GOLD};">{e(t)}</h3>'

def p(t, italic=False, raw=False):
    body = t if raw else e(t)
    st = "font-style:italic;" if italic else ""
    return f'<p style="color:{NAVY};line-height:1.6;{st}">{body}</p>'

def a(url, text):
    return f'<a href="{e(url)}" target="_blank" rel="noopener">{e(text)}</a>'

def ul(items):
    if not items:
        return ""
    return f'<ul style="color:{NAVY};line-height:1.7;">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def button(url, text):
    return (f'<p><a href="{e(url)}" target="_blank" rel="noopener" style="display:inline-block;background:{MAROON};'
            f'color:#FFFFFF;padding:10px 18px;border-radius:6px;text-decoration:none;font-weight:600;">{e(text)}</a></p>')

def note_box(inner):
    return f'<div style="border:1px solid {NAVY};border-radius:8px;padding:12px 16px;margin:16px 0;">{inner}</div>'

def placeholder(t):
    return f'<strong style="color:{MAROON};">[TO CONFIRM: {e(t)}]</strong>'

NEW_TAB = p("Links on this page open in a new tab.", italic=True)
BYLINE = p("Dr. Sharilyn Rennie", italic=True)

def embed(url, title, frame_id, height):
    return (button(url, "Open " + title + " in a new tab") +
            f'<p><iframe id="{e(frame_id)}" src="{e(url)}" title="{e(title)}" '
            f'style="width:100%;height:{height}px;border:0;" loading="lazy" allowfullscreen="allowfullscreen"></iframe></p>')

# ---------- page and module registry ----------
pages = []    # dict(id, title, file, body)
modules = []  # dict(id, title, items=[(type, title, ref)])

def add_page(title, body, key):
    pid = mid("page", key)
    fn = slug(title) or pid
    # keep file names unique
    used = {pg["file"] for pg in pages}
    base, n = fn, 2
    while fn in used:
        fn = f"{base}-{n}"; n += 1
    pages.append(dict(id=pid, title=title, file=fn, body=body))
    return pid

# ---------- Start Here ----------
start = dict(id=mid("mod", "start"), title="Start Here", items=[])
modules.append(start)

body = (eyebrow("BIO 004 · Human Anatomy · Spring 2027") + h2("Welcome to Human Anatomy") +
        p("This is the home page for our course. Start here at the beginning of the semester, then use the course map each week to see what to do before class, what happens in lecture and lab, and what is coming up.") +
        p("Each week has its own module below. Inside, you will find one page for Monday and one page for Wednesday. Every page lists the worksheet, slides, notes and videos for that day.") +
        embed(SP, "the BIO 004 home page", "bio004-home-sp27", 1100) + BYLINE)
start["items"].append(("WikiPage", "Start here: Welcome to BIO 004", add_page("Start here: Welcome to BIO 004", body, "welcome")))

body = (eyebrow("BIO 004 · Human Anatomy · Spring 2027") + h2("Course map") +
        p("The course map shows this week and what is coming up next. Use it to plan your week and to check exam dates.") +
        embed(SP + "course-map.html", "the course map", "bio004-course-map-sp27", 1600))
start["items"].append(("WikiPage", "Course map", add_page("Course map", body, "coursemap")))

body = (eyebrow("BIO 004 · Human Anatomy · Spring 2027") + h2("Learning Guide") +
        p("The Learning Guide collects everything in one place: notes, note sheets, lab packets, walkthroughs, games and study tools. Start here when you are not sure where something is.") +
        embed(SP + "learning-guide.html", "the Learning Guide", "bio004-learning-guide-sp27", 1600))
start["items"].append(("WikiPage", "Learning Guide", add_page("Learning Guide", body, "guide")))

body = (eyebrow("BIO 004 · Human Anatomy · Spring 2027") + h2("Syllabus") +
        p("The syllabus explains how the course works: grading, attendance, Team-Based Learning (TBL), exams and the rules for each.") +
        button(SP + "syllabus/syllabus.html", "Read the syllabus online") +
        p(a(SP + "syllabus/BIO004-Spring2027-Syllabus.pdf", "Download the syllabus (PDF)"), raw=True) + NEW_TAB)
start["items"].append(("WikiPage", "Syllabus", add_page("Syllabus", body, "syllabus")))

body = (eyebrow("BIO 004 · Human Anatomy · Spring 2027") + h2("How each week works") +
        p("Every week follows the same pattern, so you always know what is next.") +
        f'<table style="width:100%;border-collapse:collapse;color:{NAVY};">' +
        '<caption style="text-align:left;font-weight:600;padding-bottom:6px;">Weekly pattern</caption>'
        '<thead><tr>' + "".join(f'<th scope="col" style="text-align:left;border-bottom:1px solid {NAVY};padding:8px;">{h}</th>' for h in ["Day", "Before class", "Lecture", "Lab"]) + '</tr></thead><tbody>'
        f'<tr><th scope="row" style="text-align:left;padding:8px;border-bottom:1px solid {TINT};">Monday</th><td style="padding:8px;border-bottom:1px solid {TINT};">Work through the worksheet, slides and concept videos for the topic.</td><td style="padding:8px;border-bottom:1px solid {TINT};">TBL: individual quiz (iRAT), then team quiz (tRAT), then application.</td><td style="padding:8px;border-bottom:1px solid {TINT};">Models, slides and structures for the week.</td></tr>'
        f'<tr><th scope="row" style="text-align:left;padding:8px;">Wednesday</th><td style="padding:8px;">Start the worksheet for the new topic.</td><td style="padding:8px;">Walkthrough: we build the topic together with slides and drawings.</td><td style="padding:8px;">Lab, often with a lab quiz.</td></tr>'
        '</tbody></table>' +
        h3("Reminders for TBL and exam days") +
        ul(["Be on time. Arriving late to a TBL means no credit for that TBL, including the team score. You still work with your team.",
            "You need at least 70% on the iRAT to receive the team (tRAT) boost.",
            "During TBLs, lecture exams and lab practicals, all cell phones sit on top of backpacks at the front of the room, where they can be seen."]) +
        p("The syllabus has the full rules.", italic=True))
start["items"].append(("WikiPage", "How each week works", add_page("How each week works", body, "rhythm")))

rows = "".join(
    f'<tr><td style="padding:8px;border-bottom:1px solid {TINT};">{e(nice(x["date"]))}</td>'
    f'<td style="padding:8px;border-bottom:1px solid {TINT};">{e(x["name"])}</td>'
    f'<td style="padding:8px;border-bottom:1px solid {TINT};">{e(EXAM_CH.get(x["name"], "Lab structures for this practical (see the lab packet)"))}</td></tr>'
    for x in EXAMS)
body = (eyebrow("BIO 004 · Human Anatomy · Spring 2027") + h2("Exam dates") +
        p("There are four midterm lecture exams, five lab practicals and a final lecture exam.") +
        f'<table style="width:100%;border-collapse:collapse;color:{NAVY};"><caption style="text-align:left;font-weight:600;padding-bottom:6px;">Spring 2027 exams</caption><thead><tr>' +
        "".join(f'<th scope="col" style="text-align:left;border-bottom:1px solid {NAVY};padding:8px;">{h}</th>' for h in ["Date", "Exam", "What it covers"]) +
        f"</tr></thead><tbody>{rows}</tbody></table>" +
        p(a(SP + "lab-packets/BIO004-Lab-Structure-List-All-Practicals.pdf", "All lab structures for all five practicals (PDF)"), raw=True) + NEW_TAB)
start["items"].append(("WikiPage", "Exam dates", add_page("Exam dates", body, "exams")))

body = (eyebrow("BIO 004 · Human Anatomy · Spring 2027") + h2("Office hours and contact") +
        ul(["Instructor: Dr. Sharilyn Rennie",
            "Office hours: " + placeholder("Spring days, times and location"),
            "Lecture room: " + placeholder("room"),
            "Lab room: " + placeholder("room"),
            "Class times: " + placeholder("Monday and Wednesday times"),
            "CRN: " + placeholder("Spring CRN"),
            "Best way to reach me: " + placeholder("Canvas Inbox, email or Discord")]))
start["items"].append(("WikiPage", "Office hours and contact", add_page("Office hours and contact", body, "contact")))

# ---------- weekly modules ----------
def lab_packet(prac):
    k = PRAC.get(prac)
    return (SP + f"lab-packets/practical-{k}.html", f"{prac} lab packet") if k else None

def day_page(d, wk):
    T = []
    mode = d.get("mode")
    lec_title = d["lecture"]
    if d.get("exl"):
        kind = d["exl"]
    elif mode == "tbl":
        kind = f"TBL {d.get('tbl')}: {lec_title}"
    elif mode == "walk":
        kind = f"Walkthrough: {lec_title}"
    else:
        kind = lec_title
    title = f"{nice(d['date'], True)} · {kind}"
    final = d.get("exb") == "Final Lecture Exam"
    if final:
        title += " · Final Lecture Exam"
    elif d.get("exb"):
        title += f" · {d['exb']} in lab"
    T.append(eyebrow(f"BIO 004 · Human Anatomy · Week {wk}"))
    if d.get("ch"):
        T.append(p(f"Chapter {d['ch']}. This topic is on {d.get('lecExam')}." if d.get("lecExam") else f"Chapter {d['ch']}."))

    # Before class
    if not d.get("exl"):
        before = []
        if d.get("ws"):
            before.append(a(spring_url(d["ws"][0]), "Worksheet: " + d["ws"][1]))
        for u, t in d.get("slides", []):
            before.append(a(spring_url(u), "Slides: " + t))
        if d.get("cv"):
            before.append(a(spring_url(d["cv"]), "Concept videos"))
        for u, t in d.get("res", []):
            fn = u.split("/")[-1]
            if fn in SPRING_NOTES:
                sfn, st = SPRING_NOTES[fn]
                before.append(a(SP + sfn, st))
            if not is_key(u):
                before.append(a(spring_url(u), t + " (PDF)"))
        if before:
            T.append(h3("Before class"))
            if mode == "tbl":
                T.append(p("Monday is a TBL day. Come ready for the individual quiz (iRAT): work through the worksheet and the slides and videos below before class."))
            elif mode == "walk":
                T.append(p("Wednesday is a walkthrough day. Bring the worksheet; we will build the topic together."))
            T.append(ul(before))

    # Lecture
    T.append(h3("In lecture"))
    if d.get("exl"):
        x = d["exl"]
        T.append(p(f"{x} covers {EXAM_CH.get(x, 'the material listed on the Exam dates page')}."))
        T.append(p("Your phone goes on top of your backpack at the front of the room, where it can be seen, for the whole exam."))
    elif mode == "walk" and d.get("wp"):
        T.append(p(lec_title))
        T.append(button(SP + d["wp"], "Open today's walkthrough"))
    else:
        T.append(p(lec_title))
    if d.get("lec"):
        T.append(p("What you should be able to do after today (competency numbers match your Competency Packet):"))
        T.append(ul([f"{n}. {e(t)}" for n, t in d["lec"]]))

    # Lab
    if final:
        T.append(h3("Final Lecture Exam"))
        T.append(p(f"The Final Lecture Exam is today, in our lab time block. It covers {EXAM_CH['Final Lecture Exam']}."))
        T.append(p("Your phone goes on top of your backpack at the front of the room, where it can be seen, for the whole exam."))
    elif d.get("lab"):
        T.append(h3("In lab"))
        if d.get("exb"):
            T.append(p(f"{d['exb']} is in lab today. Your phone goes on top of your backpack at the front of the room."))
        T.append(p(d["lab"]))
        if d.get("labc"):
            T.append(ul([f"{n}. {e(t)}" for n, t in d["labc"]]))
        lp = lab_packet(d.get("prac"))
        links = []
        if lp and not d.get("exb"):
            links.append(a(*lp))
        links.append(a(SP + "lab-packets/BIO004-Lab-Structure-List-All-Practicals.pdf", "All-practicals structure list (PDF)"))
        T.append(ul(links))
        if d.get("quiz"):
            T.append(p(f"Lab quiz {d['quiz']} is today."))

    # Notes packets for the unit
    u = UNIT.get(d.get("lecExam") or "")
    if u and not d.get("exl"):
        T.append(h3(f"Unit {u} packets"))
        T.append(ul([a(SP + f"packets/BIO004-Unit{u}-Lecture-Notes-Packet.pdf", f"Unit {u} lecture notes packet (PDF)"),
                     a(SP + f"packets/BIO004-Unit{u}-Note-Sheet-Packet.pdf", f"Unit {u} note sheet packet (PDF)")]))

    T.append(NEW_TAB)
    return title, "".join(T)

WEEK_LABEL = {1: "Introduction to anatomy", 2: "Cells and tissues", 3: "Tissues and skin",
    4: "Bone · Practical I · Midterm I", 5: "Joints", 6: "Muscles", 7: "Blood and heart · Practical II",
    8: "Heart · Midterm II", 9: "Blood vessels and lymphatics", 10: "Respiratory system",
    11: "Digestive system · Practical III", 12: "Midterm III · Endocrine system", 13: "Endocrine and urinary systems",
    14: "Reproductive systems · Practical IV", 15: "Midterm IV · Nervous tissue", 16: "Meninges, CSF and the brain",
    17: "Spinal cord and PNS", 18: "Autonomic nervous system · Practical V · Final exam"}

weeks = {}
order = []
for d in DAYS:
    key = d["week"] if d["week"] is not None else "break"
    if key not in weeks:
        weeks[key] = []; order.append(key)
    weeks[key].append(d)

for key in order:
    ds = weeks[key]
    first, last = ds[0]["date"], ds[-1]["date"]
    if key == "break":
        m = dict(id=mid("mod", "break"), title="Spring break · April 5 to 9", items=[])
        m["items"].append(("ContextModuleSubHeader", "Spring break. No classes April 5 to 9. Rest up.", None))
        modules.append(m); continue
    topics = []
    for d in ds:
        if d["kind"] == "class" and not d.get("exl") and d["lecture"] not in topics and d["lecture"] != "Lecture review":
            topics.append(d["lecture"])
    label = WEEK_LABEL.get(key) or ("; ".join(topics) if topics else "Exams")
    y, mo, dd = map(int, first.split("-"))
    y2, mo2, dd2 = map(int, last.split("-"))
    rng = f"{MON[mo-1][:3]} {dd} to {dd2}" if mo == mo2 else f"{MON[mo-1][:3]} {dd} to {MON[mo2-1][:3]} {dd2}"
    m = dict(id=mid("mod", key), title=f"Week {key} · {rng} · {label}"[:250], items=[])
    for d in ds:
        if d["kind"] == "holiday":
            m["items"].append(("ContextModuleSubHeader", f"{nice(d['date'], True)}: {d['lecture']}", None))
            continue
        title, body = day_page(d, key)
        m["items"].append(("WikiPage", title, add_page(title, body, d["date"])))
    modules.append(m)

# ---------- Study materials ----------
sm = dict(id=mid("mod", "study"), title="Study materials", items=[])
lst = []
for u in range(1, 6):
    lst.append(f"Unit {u}: " + a(SP + f"packets/BIO004-Unit{u}-Lecture-Notes-Packet.pdf", "lecture notes packet") + " · " +
               a(SP + f"packets/BIO004-Unit{u}-Note-Sheet-Packet.pdf", "note sheet packet"))
body = (eyebrow("BIO 004 · Study materials") + h2("Lecture notes and note sheet packets") +
        p("Each unit matches one lecture exam. Unit 1 is Midterm Exam I, Unit 2 is Midterm Exam II, and so on. Unit 5 is the nervous system and the final lecture exam.") +
        ul(lst) + p(a(SP + "bio004-notes.html", "All course notes online"), raw=True) + NEW_TAB)
sm["items"].append(("WikiPage", "Lecture notes and note sheet packets", add_page("Lecture notes and note sheet packets", body, "packets")))

roman = ["I", "II", "III", "IV", "V"]
lst = [a(SP + f"lab-packets/practical-{r.lower()}.html", f"Practical {r} lab packet (web)") + " · " +
       a(SP + f"lab-packets/BIO004-Practical-{r}-Lab-Packet.pdf", "PDF") for r in roman]
body = (eyebrow("BIO 004 · Study materials") + h2("Lab packets and structure lists") +
        p("Each lab packet lists every structure you need to find on the models for that practical, with checkboxes to track your progress.") +
        ul(lst) + p(a(SP + "lab-packets/BIO004-Lab-Structure-List-All-Practicals.pdf", "All five practicals on one list (PDF)"), raw=True) + NEW_TAB)
sm["items"].append(("WikiPage", "Lab packets and structure lists", add_page("Lab packets and structure lists", body, "labpackets")))

body = (eyebrow("BIO 004 · Study materials") + h2("Study guides") +
        p("Study guides help you check your understanding before each lecture exam. More study guides will be added as the semester goes on.") +
        ul([a(SP + "study-guide-unit-1.html", "Unit 1 study guide (web)") + " · " + a(SP + "study-guide-unit-1.pdf", "PDF")]) + NEW_TAB)
sm["items"].append(("WikiPage", "Study guides", add_page("Study guides", body, "studyguides")))

body = (eyebrow("BIO 004 · Study materials") + h2("Videos") +
        ul([a(SP + "week-in-anatomy.html", "A week in our anatomy class (short video)"),
            a(SP + "bio004-walkthrough-videos.html", "Walkthrough videos")]) +
        p("Concept videos for each topic are linked on that day's page.") + NEW_TAB)
sm["items"].append(("WikiPage", "Videos", add_page("Videos", body, "videos")))
modules.append(sm)

# ---------- safety checks ----------
allhtml = "".join(pg["body"] for pg in pages)
assert not re.search(r"KEY\.|answers\.|-answers", allhtml), "answer key link found"
assert "—" not in allhtml and "—" not in "".join(m["title"] for m in modules), "em dash found"

# ---------- write package ----------
def page_html(pg):
    return ('<html>\n<head>\n<meta http-equiv="Content-Type" content="text/html; charset=utf-8"/>\n'
            f'<title>{e(pg["title"])}</title>\n<meta name="identifier" content="{pg["id"]}"/>\n'
            '<meta name="editing_roles" content="teachers"/>\n<meta name="workflow_state" content="unpublished"/>\n'
            f'</head>\n<body>\n{pg["body"]}\n</body>\n</html>')

X = lambda s: html.escape(str(s), quote=True)
course_id = mid("course", "bio004-sp27")

mm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<modules xmlns="http://canvas.instructure.com/xsd/cccv1p0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
      'xsi:schemaLocation="http://canvas.instructure.com/xsd/cccv1p0 https://canvas.instructure.com/xsd/cccv1p0.xsd">']
for i, m in enumerate(modules, 1):
    mm += [f'  <module identifier="{m["id"]}">', f'    <title>{X(m["title"])}</title>', '    <workflow_state>unpublished</workflow_state>',
           f'    <position>{i}</position>', '    <require_sequential_progress>false</require_sequential_progress>', '    <locked>false</locked>', '    <items>']
    for j, (typ, title, ref) in enumerate(m["items"], 1):
        mm += [f'      <item identifier="{mid("item", m["id"], j)}">', f'        <content_type>{typ}</content_type>',
               '        <workflow_state>unpublished</workflow_state>' if typ == "WikiPage" else '        <workflow_state>active</workflow_state>',
               f'        <title>{X(title)}</title>']
        if ref:
            mm.append(f'        <identifierref>{ref}</identifierref>')
        mm += [f'        <position>{j}</position>', '        <new_tab/>', '        <indent>0</indent>', '        <link_settings_json>null</link_settings_json>', '      </item>']
    mm += ['    </items>', '  </module>']
mm.append('</modules>')
module_meta = "\n".join(mm) + "\n"

man = ['<?xml version="1.0" encoding="UTF-8"?>',
       f'<manifest identifier="{mid("manifest")}" xmlns="http://www.imsglobal.org/xsd/imsccv1p1/imscp_v1p1" '
       'xmlns:lom="http://ltsc.ieee.org/xsd/imsccv1p1/LOM/resource" xmlns:lomimscc="http://ltsc.ieee.org/xsd/imsccv1p1/LOM/manifest" '
       'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.imsglobal.org/xsd/imsccv1p1/imscp_v1p1 '
       'http://www.imsglobal.org/profile/cc/ccv1p1/ccv1p1_imscp_v1p2_v1p0.xsd http://ltsc.ieee.org/xsd/imsccv1p1/LOM/resource '
       'http://www.imsglobal.org/profile/cc/ccv1p1/LOM/ccv1p1_lomresource_v1p0.xsd http://ltsc.ieee.org/xsd/imsccv1p1/LOM/manifest '
       'http://www.imsglobal.org/profile/cc/ccv1p1/LOM/ccv1p1_lommanifest_v1p0.xsd">',
       '  <metadata>', '    <schema>IMS Common Cartridge</schema>', '    <schemaversion>1.1.0</schemaversion>',
       '    <lomimscc:lom><lomimscc:general><lomimscc:title><lomimscc:string>BIO 004 Human Anatomy, Spring 2027</lomimscc:string></lomimscc:title></lomimscc:general></lomimscc:lom>',
       '  </metadata>',
       '  <organizations>', '    <organization identifier="org_1" structure="rooted-hierarchy">', '      <item identifier="LearningModules">']
for m in modules:
    man += [f'        <item identifier="{m["id"]}">', f'          <title>{X(m["title"])}</title>']
    for j, (typ, title, ref) in enumerate(m["items"], 1):
        attrs = f'identifier="{mid("item", m["id"], j)}"' + (f' identifierref="{ref}"' if ref else "")
        man += [f'          <item {attrs}>', f'            <title>{X(title)}</title>', '          </item>']
    man.append('        </item>')
man += ['      </item>', '    </organization>', '  </organizations>', '  <resources>',
        f'    <resource identifier="{course_id}" type="associatedcontent/imscc_xmlv1p1/learning-application-resource" href="course_settings/canvas_export.txt">',
        '      <file href="course_settings/module_meta.xml"/>', '      <file href="course_settings/canvas_export.txt"/>', '    </resource>']
for pg in pages:
    href = f"wiki_content/{pg['file']}.html"
    man += [f'    <resource identifier="{pg["id"]}" type="webcontent" href="{href}">', f'      <file href="{href}"/>', '    </resource>']
man += ['  </resources>', '</manifest>']
manifest = "\n".join(man) + "\n"

pkg = os.path.join(OUT_DIR, "BIO004-Spring2027-Canvas-Modules.imscc")
with zipfile.ZipFile(pkg, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("imsmanifest.xml", manifest)
    z.writestr("course_settings/module_meta.xml", module_meta)
    z.writestr("course_settings/canvas_export.txt", "BIO 004 Spring 2027 module build. Canvas flavored Common Cartridge.\n")
    for pg in pages:
        z.writestr(f"wiki_content/{pg['file']}.html", page_html(pg))

# ---------- preview (for looking at pages outside Canvas) ----------
import shutil
prev = os.path.join(OUT_DIR, "preview"); shutil.rmtree(prev, ignore_errors=True); os.makedirs(prev)
toc = []
for m in modules:
    toc.append(f"<h2>{e(m['title'])}</h2><ul>")
    for typ, title, ref in m["items"]:
        if typ == "WikiPage":
            pg = next(x for x in pages if x["id"] == ref)
            toc.append(f'<li><a href="{pg["file"]}.html">{e(title)}</a></li>')
        else:
            toc.append(f"<li><em>{e(title)}</em> (text header)</li>")
    toc.append("</ul>")
wrap = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t}</title></head>'
        '<body style="font-family:Lato,Helvetica,Arial,sans-serif;max-width:900px;margin:24px auto;padding:0 20px;">'
        '<p style="font-size:13px;color:#4A5160;">Canvas page preview · <a href="index.html">all modules</a></p><h1 style="color:#0B1530;">{t}</h1>{b}</body></html>')
for pg in pages:
    open(os.path.join(prev, pg["file"] + ".html"), "w", encoding="utf-8").write(wrap.format(t=e(pg["title"]), b=pg["body"]))
open(os.path.join(prev, "index.html"), "w", encoding="utf-8").write(
    wrap.format(t="BIO 004 Spring 2027 · Canvas modules", b="".join(toc)).replace('<p style="font-size:13px;color:#4A5160;">Canvas page preview · <a href="index.html">all modules</a></p>', ""))

print(f"{len(modules)} modules, {len(pages)} pages -> {pkg}")
for m in modules:
    print(" ", m["title"], f"({len(m['items'])} items)")
