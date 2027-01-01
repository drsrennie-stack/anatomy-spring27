"""Canvas page "All lecture videos": every video for the semester, by module, each linking straight to its video page.
Video list copied from tools/build_videos_page.py (VIDEOS) on the lab packet branch. Dates from the schedule CSV.
Output: canvas/weekly/videos-page.json
"""
import csv, json, os, re
from datetime import date
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = "https://drsrennie-stack.github.io/anatomy-spring27/"
P = "-concept-videos.html"
HER = "Dr. Rennie's lecture"
VIDEOS = {
    1: [("week1", "Introduction to anatomy", HER, ["L01"]), ("cell", "The cell", HER, ["L02"]),
        ("tissues", "Tissues", HER, ["L03"]), ("muscle-tissue", "Muscle tissue", HER, ["L04"]),
        ("nervous-tissue", "Nervous tissue", HER, ["L04", "L24", "L25"]), ("integumentary", "Skin", HER, ["L05"])],
    2: [("bone", "Bone tissue", "39 short videos", ["L06"]), ("joints", "Joints", "36 short videos", ["L07"]),
        ("appendicular", "Limb bones and girdles", "18 short videos", "lab"), ("axial", "Skull, spine and ribs", "35 short videos", "lab"),
        ("blood", "Blood", HER, ["L10"]), ("heart", "The heart", HER, ["L11", "L12"]),
        ("cardiac-conduction", "Heart conduction system", HER, ["L11", "L12"])],
    3: [("muscular-system", "Muscle structure and the muscular system", HER + ", same recording as Muscle tissue", ["L08", "L09"]),
        ("blood-vessels", "Blood vessels", HER, ["L13"]), ("lymphatic", "Lymphatic system", HER, ["L14"]),
        ("respiratory", "Respiratory system", HER, ["L15", "L16"]), ("gi", "Digestive system", HER, ["L17", "L18"])],
    4: [("endocrine", "Endocrine system", HER, ["L19", "L20"]), ("urinary", "Urinary system", "19 short videos", ["L21"]),
        ("reproductive-male", "Male reproductive system", HER, ["L22"]), ("reproductive-female", "Female reproductive system", HER, ["L23"])],
    5: [("nervous-tissue", "Nervous tissue", HER + ", also in Module 1", ["L24", "L25"]), ("brain-meninges", "Brain, meninges and CSF", HER, ["L24", "L25", "L26"]),
        ("spinal-pns", "Spinal cord and peripheral nerves", HER, ["L27", "L28"]), ("cranial-nerves", "Cranial nerves", HER, ["L28"]),
        ("ans", "Autonomic nervous system", HER, ["L29"])],
}
# Her recorded walkthroughs (memory note anatomy-spring27-narrated-walkthroughs-live). Each gets a row above its
# full concept lecture row. Add a topic here when the next walkthrough is in her voice.
WALK = {"week1": "Introduction to anatomy", "cell": "The cell", "muscle-tissue": "Muscle and nervous tissue"}
LECANCHOR = {"week1": "#lecvid-h", "cell": "#lecvid-h", "muscle-tissue": "#video"}
LABDAYS = {"appendicular": ["2027-02-10", "2027-02-17"], "axial": ["2027-02-22", "2027-02-24"]}
EXAM = {1: "Midterm Exam I", 2: "Midterm Exam II", 3: "Midterm Exam III", 4: "Midterm Exam IV", 5: "Final Lecture Exam"}
TOPIC = {1: "Introduction, cells, tissues and skin", 2: "Bones, joints, blood and the heart",
         3: "Muscles, vessels, lymphatics, respiratory and digestive systems", 4: "Endocrine, urinary and reproductive systems",
         5: "The nervous system"}

rows = {r["Date"]: r for r in csv.DictReader(open(os.path.join(ROOT, "bio004-solano-spring2027-schedule.csv")))}
block = {v: k for k, v in EXAM.items()}
nice = lambda d: date.fromisoformat(d).strftime("%a %b ") + str(date.fromisoformat(d).day)
join = lambda x: x[0] if len(x) == 1 else ", ".join(x[:-1]) + " and " + x[-1]
exam_day = {}
for d, r in rows.items():
    txt = " ".join(str(v) for k, v in r.items() if k != "Lecture exam block")
    for e in EXAM.values():
        if e not in exam_day and re.search(re.escape(e) + r"(?![IV])", txt, re.I):
            exam_day[e] = d

C = "#1b1b1d"
OX = "#8b3a2e"
G = "#4a4a4f"
body = (f'<div style="max-width: 860px; color: {C};">'
        f'<p style="color: {OX}; font-size: 13px; letter-spacing: 1px; text-transform: uppercase; margin: 0 0 4px 0;">BIO 004 · Lecture videos</p>'
        f'<h2 style="color: {C}; margin: 0 0 8px 0;">All lecture videos for the semester</h2>'
        f'<p style="margin: 0 0 8px 0;">Every video is here, sorted by module. Each link opens that video directly. '
        f'Your week page tells you which video to watch before each class.</p>'
        f'<p style="margin: 0 0 16px 0; color: {G};">Links open in a new tab.</p>')
for m, vids in VIDEOS.items():
    e = EXAM[m]
    body += (f'<h3 style="color: {C}; border-bottom: 1px solid #c9a14a; padding-bottom: 4px; margin: 24px 0 4px 0;">Module {m}: {escape(TOPIC[m])}</h3>'
             f'<p style="margin: 0 0 8px 0; color: {G};">Tested on {e}, {nice(exam_day[e])}.</p><ul style="list-style: none; padding: 0; margin: 0;">')
    for f, n, kind, ls in vids:
        days = LABDAYS[f] if ls == "lab" else [d for d, r in rows.items() if r["Lesson"] in ls and block.get(r["Lecture exam block"]) == m]
        when = ("For lab on " if ls == "lab" else "For class on ") + join([nice(d) for d in days])
        if f in WALK and m == 1:
            body += (f'<li style="border-bottom: 1px solid #e3e3e3; padding: 10px 0;">'
                     f'<a href="{SP}{f}{P}#tv-h" target="_blank" rel="noopener" style="color: {C}; font-weight: bold;">{escape(WALK[f])} walkthrough video</a>'
                     f'<br><span style="color: {G};">Dr. Rennie\'s walkthrough. Fill in your printed packet as you watch. {when}.</span></li>')
        body += (f'<li style="border-bottom: 1px solid #e3e3e3; padding: 10px 0;">'
                 f'<a href="{SP}{f}{P}{LECANCHOR.get(f, "") if m == 1 else ""}" target="_blank" rel="noopener" style="color: {C}; font-weight: bold;">{escape(n) if f not in WALK or m != 1 else 'Full concept lecture: ' + escape(n)}</a>'
                 f'<br><span style="color: {G};">{escape(kind)}. {when}.</span></li>')
    body += '</ul>'
body += '</div>'
out = {"title": "All lecture videos", "body": body,
       "urls": sorted({SP + f + P for v in VIDEOS.values() for f, *_ in v})}
json.dump(out, open(os.path.join(ROOT, "canvas/weekly/videos-page.json"), "w"), ensure_ascii=False)
print("ok", sum(len(v) for v in VIDEOS.values()), "videos", exam_day)
