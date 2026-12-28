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
    "L01": ("Built", "Slide images m1-foundations-bodyplan (8), pins and facts from her Foundations deck", "No pinned images for comps 1, 2, 6, 8 (hierarchy, anatomical position, cavities, mediastinum)"),
    "L03": ("Built", "Slide images m1-tissues (4), pins and facts from her Tissues deck", "No dense CT, adipose or blood images in the deck"),
    "L05": ("Built", "Slide images m1-integumentary (7); Loops: Skin (12 stations)", "No nail image yet"),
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
BUILT = {"L01": "walkthroughs/walk-l01-introduction.html", "L02": "walkthroughs/walk-l02-cell.html", "L03": "walkthroughs/walk-l03-tissues.html", "L04": "walkthroughs/walk-l04-muscle-nervous.html", "L05": "walkthroughs/walk-l05-integumentary.html"}

CSS = """
:root{color-scheme:light;--ink:#1B1B1D;--ox:#8B3A2E;--oxd:#6F2D23;--gold:#C9A14A;--gray:#4A4A4F;--line:#E5E5E7;--tint:#F4F4F5}
*{box-sizing:border-box;min-width:0}
[hidden]{display:none!important}
body{margin:0;background:#fff;color:var(--ink);font:16px/1.55 'Plain Digits','Atkinson Hyperlegible',system-ui,sans-serif}
em,i{font-style:normal;font-weight:600}
h1,h2,h3,.eyebrow,.stopname,.num,.mark,.btn,.count,summary,.wk,.tag,.rhythm b,.bn,.m{font-family:'Plus Jakarta Sans',system-ui,sans-serif}
a{color:var(--ox)}
.skip{position:absolute;left:-999px;top:8px}.skip:focus{left:12px;background:var(--ink);color:#fff;padding:10px 14px;z-index:9}
.wrap{max-width:980px;margin:0 auto;padding:22px max(16px,3vw) 48px}
.hero{text-align:center;margin:0 auto 48px;max-width:760px}
.hero .mk{width:84px;height:84px;margin:0 auto 28px;background:var(--ink);border-radius:6px;display:grid;place-items:center}
.hero h1{font-weight:300;font-size:clamp(44px,8vw,84px);line-height:1;letter-spacing:-.02em;margin:0 0 14px}
.hero .tagline{font-size:clamp(18px,2.4vw,24px);font-weight:400;margin:0 0 8px;color:var(--ink)}
.hero .meta{font-size:15px;color:var(--gray);margin:0}
.hero hr{width:min(400px,60%);border:0;border-top:3px solid var(--ink);margin:36px auto 0}
.eyebrow{font-size:12px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:var(--ox);margin:0 0 4px}
h1{font-size:clamp(32px,4.4vw,46px);line-height:1.05;font-weight:300;letter-spacing:-.03em;margin:0 0 12px}
h1 .acc{font-family:'Outfit',system-ui,sans-serif;font-weight:200;color:var(--ox);letter-spacing:0}
.intro{max-width:680px;margin:0 0 16px;color:var(--gray)}
.rule{width:48px;height:1px;background:var(--gold);margin:18px 0 26px}
.rhythm{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin:0 0 22px}
@media(max-width:700px){.rhythm{grid-template-columns:minmax(0,1fr)}}
.rhythm div{border-top:1px solid var(--line);padding-top:10px}
.rhythm b{display:block;font-weight:500;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--ox)}
.rhythm h3{margin:2px 0 4px;font-size:19px;font-weight:400}
.rhythm p{margin:0;font-size:14.5px;color:var(--gray)}
h2{font-size:22px;font-weight:500;margin:30px 0 10px}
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
.legend2{display:flex;flex-wrap:wrap;gap:10px 22px;margin:0 0 18px;font-size:15px}
.legend2 span{display:inline-flex;align-items:center;gap:8px}
.legend2 i{width:12px;height:12px;display:inline-block;border-radius:50%}
.week{border-top:1px solid var(--line);padding:16px 0 18px}
.week h3.wkh{font-family:'Plain Digits','Atkinson Hyperlegible',Verdana,system-ui,sans-serif!important;font-size:clamp(34px,5vw,48px);font-weight:300!important;line-height:1;letter-spacing:normal;margin:0 0 12px;display:flex;flex-wrap:wrap;gap:4px 12px;align-items:baseline}
.week h3.wkh .dates{font-size:17px;letter-spacing:normal;font-weight:400;color:var(--gray);font-family:'Plain Digits','Atkinson Hyperlegible',system-ui,sans-serif}
.flow{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;align-items:stretch;row-gap:14px}
.flow li{display:flex;align-items:center}
.flow li+li::before{content:'';width:24px;height:1px;background:#C8C8CC;flex:none}
.dayrow{display:grid;grid-template-columns:70px minmax(0,1fr);gap:12px;align-items:center;margin:0 0 12px}
.dlabel{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:500;font-size:12px;color:var(--ox);text-transform:uppercase;letter-spacing:.06em}
.dlabel b{display:block;color:var(--ink);text-transform:none;letter-spacing:0;font-size:15px;font-weight:400}
.flow{flex-wrap:nowrap}
.node{font:inherit;text-align:left;cursor:pointer;background:#fff;color:var(--ink);border:1px solid var(--line);padding:8px 12px;min-height:60px;width:210px;display:flex;flex-direction:column;justify-content:center;gap:2px}
.node .k{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-size:11.5px;font-weight:500;letter-spacing:.08em;text-transform:uppercase;color:var(--gray);display:flex;align-items:center;gap:8px}
.node .k::before{content:'';width:12px;height:12px;flex:none;border-radius:50%;background:var(--sw)}
.node .t{font-size:14px;line-height:1.25}
.node.prep{--sw:#C9A14A;border-color:#C9A14A}
.node.lec{--sw:#8B3A2E;border-color:#8B3A2E}
.node.lab{--sw:#1B1B1D;border-color:#1B1B1D}
.node.exam{--sw:#fff;background:#8B3A2E;border-color:#8B3A2E;color:#fff}.node.exam .k{color:#fff}.node.exam:hover{background:#6F2D23}
.node.prac{--sw:#1B1B1D;background:#C9A14A;border-color:#C9A14A;color:#1B1B1D}.node.prac .k{color:#1B1B1D}.node.prac:hover{background:#D9BC82}
.node.exam[aria-expanded="true"],.node.prac[aria-expanded="true"]{box-shadow:0 0 0 2px #fff,0 0 0 4px var(--ink)}
.node.off{color:#4A4A4F;border:1px dashed #B5B5BA;cursor:default}.node.off .k::before{display:none}
.node[aria-expanded="true"]{box-shadow:inset 0 0 0 2px var(--sw),0 0 0 2px #fff,0 0 0 3px var(--ink)}

.node:hover:not(.off){background:var(--tint)}
.panel{margin:4px 0 0 82px;border-left:1px solid var(--ox);padding:4px 0 4px 16px}
.panel.prep{border-left-color:#C9A14A}.panel.lab{border-left-color:#1B1B1D}
.panel h4{margin:0 0 6px;font-size:17px;font-weight:500;font-family:'Plus Jakarta Sans',system-ui,sans-serif}
.panel dl{margin:0;display:grid;grid-template-columns:minmax(0,max-content) minmax(0,1fr);gap:4px 12px;font-size:15px}
.panel dt{font-weight:400;color:var(--ox)}
.panel dd{margin:0}.panel ol{margin:0;padding-left:20px}
.hint{font-size:14px;color:var(--gray);margin:10px 0 0}
.nowtag{font-size:11.5px;font-weight:500;letter-spacing:.08em;text-transform:uppercase;color:var(--ox);border:1px solid var(--ox);padding:1px 8px;font-family:'Plus Jakarta Sans',system-ui,sans-serif}
@media(max-width:760px){.panel{margin-left:0}.dayrow{grid-template-columns:minmax(0,1fr)}.flow{flex-direction:column;align-items:stretch}.flow li{flex-direction:column;align-items:stretch}.flow li+li::before{width:2px;height:12px;margin-left:20px}.node{width:100%}}

.morebtn{font:inherit;font-weight:400;font-size:15px;min-height:44px;padding:10px 18px;margin-top:14px;background:#fff;color:var(--ox);border:1px solid var(--ox);cursor:pointer}
.morebtn:hover{background:var(--tint)}
.links{margin-top:28px;padding-top:12px;border-top:1px solid var(--line);display:flex;flex-wrap:wrap;gap:8px 22px}
.links a{font-weight:400;text-decoration:none;min-height:44px;display:inline-flex;align-items:center}
:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
@media print{details{break-inside:avoid}.links,.skip{display:none}}
html.ls-calm .optional{display:none!important}
.calmsw{display:inline-flex;align-items:center;gap:8px;min-height:44px;cursor:pointer;font-size:14px;color:#4A4A4F}
.calmsw input{width:20px;height:20px;accent-color:#8B3A2E}
"""

FONTS = ("<link rel=\"preconnect\" href=\"https://fonts.googleapis.com\">\n"
         "<link rel=\"stylesheet\" href=\"https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Outfit:wght@200;300&family=Plus+Jakarta+Sans:wght@200;300;400;500;600;700;800&display=swap\">")

HERE = os.path.dirname(os.path.abspath(__file__))
LS_HEAD = open(os.path.join(HERE, "ls_brand_head.html")).read()  # same brand block as course-map.html
LS_BAR = open(os.path.join(HERE, "ls_brand_bar.html")).read()  # Calm mode button, key ls-calm

FIRST_DAY = "2027-01-20"  # first class meeting: no entry ticket, no warm-up
FIRST_LAB_NOTE = "You get your lab packet in class today. Bring it to every class after this. Do the intro concepts in it at home, as part of your studying."
FIRST_PREP = ["Nothing due. This is the first class.",
              "Optional: start the Intro and Cell lecture videos early. You need to watch both before Monday, January 25."]


def in_class(k, r):
    items = IN_CLASS[k]
    if r["Date"] == FIRST_DAY:
        items = ["Image walkthrough", "Get your Intro to Anatomy packet and Cell packet. Both are due Monday, January 25."]
    return items


def run_note(k, r):
    if r["Date"] == FIRST_DAY and k == "Walkthrough":
        return "First day: no entry ticket and no warm-up. Run the walkthrough page in teaching-notes mode. Assign the Intro and Cell packets, both due Monday, January 25."
    return INST_RUN[k]


IN_CLASS = {
    "TBL": ["Quiz on the prep (iRAT), on your own", "Same quiz with your team (tRAT)", "Appeals", "Team application problems"],
    "Walkthrough": ["Entry ticket: your finished pre-work on your desk", "Warm-up: a short drawing from memory",
                    "Image walkthrough: check your pre-work against each structure and fix what you missed", "Close: draw it from memory, then check it"],
}
BEFORE_STUDENT = {
    "TBL": "Come ready for the quiz. Your prep is the whole quiz.",
    "Walkthrough": "",
}
INST_RUN = {
    "TBL": "Phones on backpacks at the front. Late = no TBL credit. iRAT (70% needed for the team boost), tRAT, appeals, 4S application.",
    "Walkthrough": "Check entry tickets (the finished pre-work) for completion points. Hand out the packet for the next class if there is one. 3-minute draw-from-memory warm-up. Run the walkthrough page in teaching-notes mode. End with the two draw-from-memory prompts.",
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


def files(r):
    """Links to the packet and the walkthrough students use at home. The first class has nothing due."""
    if r["Lesson"] not in BUILT or r["Date"] == FIRST_DAY:
        return ""
    lessons = ["L01", "L02"] if r["Lesson"] == "L02" else [r["Lesson"]]  # the Intro packet is due with the Cell packet
    names = {"L01": "Intro", "L02": "Cell", "L03": "Tissues", "L04": "Muscle and nervous tissue", "L05": "Integumentary"}
    return "<br>".join(f'<a href="{BUILT[x].replace(".html", "-packet.html")}" target="_top">{names[x]} packet</a> · '
                       f'<a href="{BUILT[x]}" target="_top">{names[x]} walkthrough</a>' for x in lessons)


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
        cls = "built" if st == "Built" else ""
        title += f' <span class="tag {cls}">{esc(st)}</span>'
        if gap:
            title += ' <span class="tag gap">Images needed</span>'
    h.append(f"<h3>{title}</h3>")
    dl = []
    if k in ("TBL", "Walkthrough"):
        prep = [p.strip() for p in r["Before class"].split(";") if p.strip()] or list(FIRST_PREP)
        if BEFORE_STUDENT[k]: prep.append(BEFORE_STUDENT[k])
        dl.append(("Before class", "<ol>" + "".join(f"<li>{esc(p)}</li>" for p in prep) + "</ol>"))
        dl.append(("In class", "<ol>" + "".join(f"<li>{esc(p)}</li>" for p in in_class(k, r)) + "</ol>"))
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
               ("Run it", esc(run_note(k, r)))]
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


def short(t, n=46):
    t = t.split(";")[0].strip()
    return t if len(t) <= n else t[:n - 1].rsplit(" ", 1)[0] + "…"


def nodes_for_day(r, instructor, uid):
    """Return [(cls, kicker, text, panel_html)] for one class day: prep, lecture, lab."""
    d = dt.date.fromisoformat(r["Date"])
    day = d.strftime("%a")
    k = kind(r)
    out = []
    if k == "Off":
        return [("off", f"{day} {d.strftime('%b')} {d.day}", "No class", "")]
    if k in ("TBL", "Walkthrough"):
        prep = [p.strip() for p in r["Before class"].split(";") if p.strip()] or list(FIRST_PREP)
        if BEFORE_STUDENT[k]: prep.append(BEFORE_STUDENT[k])
        panel = "<dl><dt>Do before " + fmt(d) + "</dt><dd><ol>" + "".join(f"<li>{esc(p)}</li>" for p in prep) + "</ol></dd>"
        if files(r):
            panel += "<dt>Open</dt><dd>" + files(r) + "</dd>"
        panel += "</dl>"
        out.append(("prep", "Pre-work", short(prep[0], 40) + (f" + {len(prep) - 2} more" if len(prep) > 2 else ""), panel))
        dl = [("In class", "<ol>" + "".join(f"<li>{esc(p)}</li>" for p in in_class(k, r)) + "</ol>")]
        if k == "Walkthrough" and r["Lesson"] in BUILT and not instructor:
            dl.append(("Walkthrough", f'<a href="{BUILT[r["Lesson"]]}" target="_top">Open the image walkthrough</a>'))
        if instructor:
            dl += [("Lesson", f'{esc(r["Lesson"])} · Chapter {esc(r["Chapter"])} · {esc(r["Lecture exam block"])}'),
                   ("Competencies", esc(r["Lecture competencies"])), ("Run it", esc(run_note(k, r)))]
            if k == "Walkthrough":
                st, src, gap = WALK.get(r["Lesson"], ("Planned", "", ""))
                dl += [("Status", esc(st)), ("Images", esc(src))]
                if gap:
                    dl.append(("Still need", esc(gap)))
                dl.append(("Build", "Image walkthrough page + printable note packet (same numbers)"))
            else:
                dl.append(("Build", "iRAT and tRAT, appeals form, 4S application problems"))
        label = r["Lecture format"] if k == "TBL" else "Walkthrough"
        panel = f"<h4>{esc(r['Lecture'])}</h4><dl>" + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in dl) + "</dl>"
        out.append(("lec", f"Lecture · {label}", short(r["Lecture"]), panel))
    elif k == "Exam":
        name = r["Lecture"].split("(")[0].strip().title().replace("Iv", "IV").replace("Iii", "III").replace("Ii", "II")
        covers = r["Lecture"][r["Lecture"].find("("):] if "(" in r["Lecture"] else ""
        out.append(("exam", "Lecture · Exam", name, f"<h4>{esc(name)}</h4><p>{esc(covers.strip('()'))}</p>"))
    else:
        out.append(("lec", "Lecture", short(r["Lecture"]), f"<h4>{esc(r['Lecture'])}</h4>"))
    if r["Lab"]:
        lab_is_exam = "EXAM" in r["Lab"].upper()
        dl = [("Lab", esc(r["Lab"]))]
        if r["Date"] == FIRST_DAY:
            dl.append(("Lab packet", esc(FIRST_LAB_NOTE)))
        if r["Test"]:
            dl.append(("Due or tested", esc(r["Test"])))
        if instructor and r["Lab competencies"]:
            dl.append(("Lab competencies", esc(r["Lab competencies"])))
        out.append(("prac" if lab_is_exam else "lab", "Lab" + (" · Practical" if lab_is_exam else ""),
                     short(re.sub(r"\b(Iii|Ii|Iv|Vi)\b", lambda m: m.group(1).upper(), r["Lab"].title()) if lab_is_exam else r["Lab"]),
                     f"<h4>{esc(r['Lab'])}</h4><dl>" + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in dl) + "</dl>"))
    return out


def week_html(key, days, instructor):
    d0 = dt.date.fromisoformat(days[0]["Date"])
    d1 = dt.date.fromisoformat(days[-1]["Date"])
    name = "Spring break" if key == "Break" else f"Week {key}"
    # same wording as course-map.html: "January 18 to 20"
    dates = (f"{d0:%B} {d0.day} to {d1.day}" if d0.month == d1.month else f"{d0:%B} {d0.day} to {d1:%B} {d1.day}") if d0 != d1 else f"{d0:%B} {d0.day}"
    wid = "wk-" + key.lower()
    items, panels = [], []
    for di, r in enumerate(days):
        d = dt.date.fromisoformat(r["Date"])
        row = []
        for ni, (cls, kick, text, panel) in enumerate(nodes_for_day(r, instructor, wid)):
            nid = f"{wid}-{di}-{ni}"
            if cls == "off":
                row.append(f'<li><div class="node off"><span class="k">No class</span><span class="t">{esc(r["Lecture"].split(".")[0].replace("Holiday: ", ""))}</span></div></li>')
                continue
            row.append(f'<li><button type="button" class="node {cls}" aria-expanded="false" aria-controls="p-{nid}">'
                       f'<span class="k">{esc(kick)}</span><span class="t">{esc(text)}</span></button></li>')
            panels.append(f'<div class="panel {cls}" id="p-{nid}" hidden>{panel}</div>')
        items.append(f'<div class="dayrow"><span class="dlabel">{d.strftime("%a")}<b>{d.strftime("%b")} {d.day}</b></span><ol class="flow">{"".join(row)}</ol></div>')
    return (f'<section class="week" id="{wid}" data-start="{d0.isoformat()}" data-end="{(d1 + dt.timedelta(days=4)).isoformat()}" aria-labelledby="{wid}-h">'
            f'<h3 class="wkh" id="{wid}-h">{name} <span class="dates">{dates}</span></h3>'
            f'{"".join(items)}{"".join(panels)}'
            f'<p class="hint optional">Select a box to see what to do.</p></section>')


def build(instructor):
    data = rows()
    weeks = []
    for r in data:
        key = r["Week"] or "Break"
        if not weeks or weeks[-1][0] != key:
            weeks.append((key, []))
        weeks[-1][1].append(r)
    out = [week_html(key, days, instructor) for key, days in weeks]
    who = "Instructor" if instructor else "Student"
    title = "Course sequence" + (" (instructor)" if instructor else "")
    intro = ("The same sequence students see, plus what to build and how to run each day. Tags show the walkthrough build status. "
             "Gray tags mark walkthroughs that still need images.") if instructor else \
        ("Select any box to see exactly what to do. Only this week shows. The button under it opens the whole semester.")
    tagline = "Every class day reads left to right: before class, in class, in lab."
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · BIO 004 Spring 2027</title>
<meta name="claude:search" content="A week-by-week course sequence for a human anatomy class. Each week opens to show the Monday team-based learning day, the Wednesday walkthrough or active learning activity day and the lab, with what to do before class and what happens in class. White page with dark red accents.">
{FONTS}
{LS_HEAD}
<style>{CSS}</style>
</head>
<body data-view="{'instructor' if instructor else 'student'}">
<a class="skip" href="#weeks">Skip to the weeks</a>
{LS_BAR}
<div class="wrap">
<header class="hero">
  <div class="mk" aria-hidden="true"><svg width="40" height="40" viewBox="0 0 40 40" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="14" width="10" height="12"/><rect x="27" y="14" width="10" height="12"/><rect x="15" y="14" width="10" height="12"/></svg></div>
  <h1>Course <span class="ls-acc">Sequence</span></h1>
  <p class="tagline">{tagline}</p>
  <p class="meta">BIO 004 Human Anatomy · Spring 2027, Monday and Wednesday · Dr. Sharilyn Rennie{" · Instructor view" if instructor else ""}</p>
  <hr>
</header>
<p class="intro">{intro}</p>
<div class="rhythm optional">
<div><b>Monday</b><h3>TBL day</h3><p>Prep first: packet or worksheet, slides and lecture videos. In class: quiz alone, quiz with your team, then team problems.</p></div>
<div><b>Wednesday</b><h3>Walkthrough or active learning activity</h3><p>Model, cadaver and slide images, one structure at a time. Finish your pre-work first, then check it as we go.</p></div>
<div><b>Lab</b><h3>Work time</h3><p>Hands on the models and specimens. Bring your lab packet to every class, and watch the videos first.</p></div>
</div>
<h2 id="weeks">Week by week</h2>
<div class="legend2" aria-label="Color key"><span><i style="background:#C9A14A"></i>Pre-work</span><span><i style="background:#8B3A2E"></i>Lecture (TBL or walkthrough)</span><span><i style="background:#1B1B1D"></i>Lab</span><span><i style="background:#8B3A2E;width:14px;height:14px;border-radius:2px"></i>Midterm or final</span><span><i style="background:#C9A14A;width:14px;height:14px;border-radius:2px"></i>Lab practical</span></div>
{''.join(out)}
<p><button type="button" class="morebtn" id="allweeks" aria-expanded="false" hidden>Show the whole semester</button></p>
<nav class="links" aria-label="Related pages"><a href="learning-guide.html" target="_top">Learning Guide</a><a href="course-map.html" target="_top">Course map</a><a href="syllabus.html" target="_top">Syllabus</a></nav>
<p class="legend">Dr. Sharilyn Rennie · BIO 004 Human Anatomy · Solano Community College</p>
</div>
<script>
{{const t=new Date(),pad=n=>String(n).padStart(2,'0'),today=`${{t.getFullYear()}}-${{pad(t.getMonth()+1)}}-${{pad(t.getDate())}}`;
const ws=[...document.querySelectorAll('section.week')];let hit=ws.find(w=>today>=w.dataset.start&&today<=w.dataset.end);
const before=today<ws[0].dataset.start;if(!hit&&before)hit=ws[0];
if(hit){{const n=document.createElement('span');n.className='nowtag';n.textContent=before?'First week':'This week';hit.querySelector('h3').appendChild(n);}}
if(document.body.dataset.view==='student'&&hit){{const btn=document.getElementById('allweeks');ws.forEach(w=>{{if(w!==hit)w.hidden=true;}});btn.hidden=false;btn.addEventListener('click',()=>{{const show=btn.getAttribute('aria-expanded')!=='true';ws.forEach(w=>{{if(w!==hit)w.hidden=!show;}});btn.setAttribute('aria-expanded',String(show));btn.textContent=show?'Show this week only':'Show the whole semester';}});}}
document.addEventListener('click',e=>{{const b=e.target.closest('button.node');if(!b)return;const wk=b.closest('section.week'),open=b.getAttribute('aria-expanded')!=='true';
wk.querySelectorAll('button.node').forEach(x=>x.setAttribute('aria-expanded','false'));wk.querySelectorAll('.panel').forEach(p=>p.hidden=true);
if(open){{b.setAttribute('aria-expanded','true');document.getElementById(b.getAttribute('aria-controls')).hidden=false;}}}});}}
</script>
{"" if instructor else '<script src="js/view-choice.js" data-view="seq"></script>\n'}<script>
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
