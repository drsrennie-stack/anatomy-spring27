"""Build bio004-videos.html (every lecture video, one click each) and give the Learning Guide direct video links.

python3 tools/build_videos_page.py
Dates, modules and exam chapters come from bio004-solano-spring2027-schedule.csv. To add or change a video, edit VIDEOS.
"""
import csv, json, re
from datetime import date
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = "-concept-videos.html"
HER = "Dr. Rennie's lecture"
# module: [(page, name, kind of video, lessons it is for)]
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
# walkthrough recordings: topic page: (name, length, when). They sit at the top of the topic page; the old lecture is under them.
WALK = {"week1": ("Introduction to anatomy", "36 minutes", "Finish it before class Mon Jan 25"), "cell": ("The cell", "26 minutes", "Finish it before class Mon Jan 25"), "muscle-tissue": ("Muscle and nervous tissue", "16 minutes", "Finish it before class Mon Feb 1")}
LABDAYS = {"appendicular": ["2027-02-10", "2027-02-17"], "axial": ["2027-02-22", "2027-02-24"]}
EXAM = {1: "Midterm Exam I", 2: "Midterm Exam II", 3: "Midterm Exam III", 4: "Midterm Exam IV", 5: "Final Lecture Exam"}
TOPIC = {1: "Introduction, cells, tissues and skin", 2: "Bones, joints, blood and the heart",
         3: "Muscles, vessels, lymphatics, respiratory and digestive systems", 4: "Endocrine, urinary and reproductive systems",
         5: "The nervous system"}

rows = {r["Date"]: r for r in csv.DictReader(open(ROOT / "bio004-solano-spring2027-schedule.csv"))}
nice = lambda d: date.fromisoformat(d).strftime("%a %b ") + str(date.fromisoformat(d).day)
join = lambda x: x[0] if len(x) == 1 else ", ".join(x[:-1]) + " and " + x[-1]
exam_day = {e: d for d, r in rows.items() for e in EXAM.values()
            if re.search(re.escape(e) + r"(?![IV])", " ".join(str(v) for k, v in r.items() if k != "Lecture exam block"), re.I)}

for m in VIDEOS.values():
    for f, *_ in m:
        assert (ROOT / (f + P)).exists(), f

g = (ROOT / "learning-guide.html").read_text()

# 1. Learning Guide data: direct video links for each class day, and exam chapters from the schedule
blob = re.search(r'(<script id="data" type="application/json">)(.*?)(</script>)', g, re.S)
data = json.loads(blob.group(2))
block = {v: k for k, v in EXAM.items()}
for d in data["days"]:
    r = rows[d["date"]]
    d.pop("v", None)
    if d["kind"] != "class":
        continue
    d["lec"] = r["Lecture"]
    if r["Lesson"]:
        d["mod"] = block[r["Lecture exam block"]]
        seen = []
        for m in VIDEOS.values():
            for f, n, k, ls in m:
                if ls != "lab" and r["Lesson"] in ls and f not in [x[0][:-len(P)] for x in seen]:
                    seen.append([f + P, n])
        d["v"] = seen
        assert seen, r["Lesson"]
g = g[:blob.start(2)] + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + g[blob.end(2):]
(ROOT / "learning-guide.html").write_text(g)

# 2. The page with every video, in the Learning Guide's look
CAM = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="6" width="12" height="12" rx="2"/><path d="M15 10.5l6-3.5v10l-6-3.5z"/></svg>'
steps = ""
for m, vids in VIDEOS.items():
    lis = ""
    for f, n, kind, ls in vids:
        days = LABDAYS[f] if ls == "lab" else [d for d, r in rows.items() if r["Lesson"] in ls and block[r["Lecture exam block"]] == m]
        when = ("Lab " if ls == "lab" else "Class ") + join([nice(d) for d in days])
        if f in WALK and m == 1:
            lis += (f'<li class="k-vid"><a href="{f + P}#tv-h" target="_top"><span class="c">{CAM}</span><span class="tx">{escape(WALK[f][0])}: walkthrough video'
                    f'<span class="hint">{WALK[f][1]}. Fill in your packet as you watch. {WALK[f][2]}</span></span><span class="ar" aria-hidden="true">&#8594;</span></a></li>')
        full = m == 1 and (f in WALK or f == "nervous-tissue")
        anchor = ("#video" if f == "muscle-tissue" else "#lecvid-h") if full else ""
        if full: n, kind = n + ": full concept lecture", "Optional. " + kind
        lis += (f'<li class="k-vid"><a href="{f + P}{anchor}" target="_top"><span class="c">{CAM}</span><span class="tx">{escape(n)}'
                f'<span class="hint">{escape(kind)}. {when}</span></span><span class="ar" aria-hidden="true">&#8594;</span></a></li>')
    steps += (f'<section class="step" id="m{m}" aria-labelledby="h{m}"><div><div class="shd"><span class="sn" aria-hidden="true">{m}</span><div>'
              f'<span class="eb">{EXAM[m]}, {nice(exam_day[EXAM[m]])}</span><h2 id="h{m}">Module {m}</h2></div></div><p class="why">{TOPIC[m]}</p></div>'
              f'<div><ul class="rows">{lis}</ul></div></section>')
nav = "".join(f'<li><a href="#m{m}"><span class="pn" aria-hidden="true">{m}</span><span class="pl">Module {m}</span></a></li>' for m in VIDEOS)

head = g[:g.index("</head>")]
head = re.sub(r"<title>.*?</title>", "<title>All lecture videos · BIO 004 Human Anatomy · Spring 2027</title>", head)
head = re.sub(r'(<meta name="description" content=")[^"]*', r"\1Every BIO 004 lecture video for the semester, by module. Each link opens that video.", head)
calm = re.search(r'<div id="ls-calm-bar">.*?</script>', g, re.S).group(0)
send = re.search(r"<script>\n/\* iframe height sender.*?</script>", g, re.S).group(0).replace("bio004-learning-guide-sp27", "bio004-videos-sp27")
page = f"""{head}<style>
.path ol{{grid-template-columns:repeat(5,1fr)}}.path li:not(:last-child)::after{{content:none}}
@media (max-width:640px){{.path ol{{grid-template-columns:repeat(5,1fr)}}.path a{{padding:0 2px 6px}}.path .pl{{font-size:12.5px}}}}
</style>
</head>
<body>
<a class="skip" href="#main">Skip to the videos</a>
{calm}
<div class="wrap">
<header class="hero">
  <div class="mark" aria-hidden="true"><svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="6" width="12" height="12" rx="2"/><path d="M15 10.5l6-3.5v10l-6-3.5z"/></svg></div>
  <h1>Lecture <span class="ls-acc">Videos</span></h1>
  <p class="tagline">Walkthrough videos for filling in your packet, and the full concept lectures. Pick one and it opens.</p>
  <p class="meta">BIO 004 Human Anatomy · Spring 2027 · Dr. Sharilyn Rennie</p>
  <hr>
</header>
<nav class="path" aria-label="Jump to a module"><ol>{nav}</ol></nav>
<main id="main">
<div class="steps">{steps}</div>
<p class="afterline">Not sure what to watch next? <a href="learning-guide.html" target="_top">Open the Learning Guide</a>. It shows what is due for your next class.</p>
</main>
<footer>
  <p>Dr. Sharilyn Rennie · BIO 004 Human Anatomy · Solano Community College · Spring 2027</p>
</footer>
</div>
{send}
</body>
</html>
"""
(ROOT / "bio004-videos.html").write_text(page)
print("videos page:", {m: len(v) for m, v in VIDEOS.items()}, exam_day)
