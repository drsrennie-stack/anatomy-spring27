"""Build one Canvas page per week (Weeks 1 to 18) in the Learning Guide order.

For every class day, in this order:
  Pre-work (numbered, in the order to do it, each lecture video next to its packet),
  In class, In lab.
Then: Need help, More practice (optional, folded), what you can do, class times.

Data:
  canvas/weekly/guide-days.json   the Learning Guide's day data (PR 10)
  bio004-solano-spring2027-schedule.csv  lesson numbers and lecture exam blocks
  canvas/weekly/competencies.csv  competency names with lecture and lab dates
Unsettled items (missing packet, missing video, due date not confirmed) are
gold [TO CONFIRM] boxes, never guesses.

Run: python3 canvas/build_weeks.py  -> canvas/weekly/weeks.json (+ preview/week-NN.html)
"""
import csv, json, os, re, html, datetime as dt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(HERE, "weekly")
SP = "https://drsrennie-stack.github.io/anatomy-spring27/"
INK, OX, GRAY, LINE, GOLD = "#1b1b1d", "#8b3a2e", "#4a4a4f", "#D4D4D8", "#C9A14A"
esc = html.escape

SHELLS = {"1398057": {"crn": "10378", "lab": "2:00 to 4:50 pm", "lab_start": "2:00 pm", "lab_first": True},
          "1398060": {"crn": "10379", "lab": "7:00 to 9:50 pm", "lab_start": "7:00 pm", "lab_first": False}}
LEC_TIME = "5:30 pm"
# One printed lab packet for all five practicals (PR 11). Flip to True once PR 11 is merged.
SEMESTER_PACKET = True
# competency-list.html and study-questions.html are on PR 12. Until it merges, link the old competency packet and leave out study questions.
PR12_LIVE = True
COMP = "competency-list.html" if PR12_LIVE else "bio004-competency-packet.html"
SEM = "lab-packets/semester-lab-packet.html"
# Packet days (her plan, Dec 29): walkthrough first (fill in the printed packet as you go), then the packet
# itself for anyone who lost theirs, then the full lecture as an optional extra. When a walkthrough recording
# is posted, put its page in WVID and that row becomes the video.
WVID = {}
# Module 1 topic pages (PR 14): walkthrough first, full concept lecture under it on the same page.
TOPIC = {"walk-l01": "week1-concept-videos.html", "walk-l02": "cell-concept-videos.html", "walk-l03": "tissues-concept-videos.html",
         "walk-l04": "muscle-tissue-concept-videos.html", "walk-l05": "integumentary-concept-videos.html"}
RECORDED = {"walk-l01", "walk-l02", "walk-l04"}  # her walkthrough recording is live
EXTRA_LECTURE = {"walk-l04": [("Nervous tissue", "nervous-tissue-concept-videos.html")]}
def packet_rows(pp, nm, vids):
    key = pp.split("/")[-1][:8]
    page = TOPIC.get(key)
    if page:
        rows = [(f"{nm} walkthrough" + (" video" if key in RECORDED else ""),
                 "Fill in your printed packet as you go. The numbers match. The full concept lecture is on the same page if you want it.", SP + page)]
    else:
        w = WVID.get(pp)
        rows = [(f"{nm} walkthrough" + (" video" if w else ""), "Fill in your printed packet as you go. The numbers match.", SP + (w or pp.replace("-packet.html", ".html")))]
    rows.append((f"{nm} packet, blank PDF", "Lost it? Open and print.", SP + pp[:-5] + ".pdf"))
    extra = EXTRA_LECTURE.get(key, []) if page else vids
    rows += [(f"Full concept lecture video: {vn}", "Optional. This is the traditional lecture. It does not follow the packet numbers.", SP + vh) for vn, vh in extra]
    return rows

def lab_page(roman=None):
    if SEMESTER_PACKET: return SP + SEM + (f"#p{roman}" if roman else "")
    return SP + (f"lab-packets/practical-{roman.lower()}.html" if roman else "BIO004-Structure-List.html")

WEEK_LABEL = {1: "Introduction to anatomy", 2: "Cells and tissues", 3: "Tissues and skin",
    4: "Bone · Practical I · Midterm I", 5: "Joints", 6: "Muscles", 7: "Blood and heart · Practical II",
    8: "Heart · Midterm II", 9: "Blood vessels and lymphatics", 10: "Respiratory system",
    11: "Digestive system · Practical III", 12: "Midterm III · Endocrine system", 13: "Endocrine and urinary systems",
    14: "Reproductive systems · Practical IV", 15: "Midterm IV · Nervous tissue", 16: "Meninges, CSF and the brain",
    17: "Spinal cord and PNS", 18: "Autonomic nervous system · Practical V · Final exam"}

# Her lecture videos (Loom, on the concept video pages). None = no video of hers yet.
VIDEOS = {
    "L01": [("Introduction lecture video", "week1-concept-videos.html")],
    "L02": [("Cell lecture video", "cell-concept-videos.html")],
    "L03": [("Tissues lecture video", "tissues-concept-videos.html")],
    "L04": [("Muscle tissue lecture video", "muscle-tissue-concept-videos.html"),
            ("Nervous tissue lecture video", "nervous-tissue-concept-videos.html")],
    "L05": [("Integumentary lecture video", "integumentary-concept-videos.html")],
    "L06": None, "L07": None,
    "L08": [("Muscular system lecture video", "muscular-system-concept-videos.html")],
    "L09": [("Muscular system lecture video", "muscular-system-concept-videos.html")],
    "L10": [("Blood lecture video", "blood-concept-videos.html")],
    "L11": [("Heart lecture video", "heart-concept-videos.html"),
            ("Cardiac conduction lecture video", "cardiac-conduction-concept-videos.html")],
    "L12": [("Heart lecture video", "heart-concept-videos.html"),
            ("Cardiac conduction lecture video", "cardiac-conduction-concept-videos.html")],
    "L13": [("Blood vessels lecture video", "blood-vessels-concept-videos.html")],
    "L14": [("Lymphatic system lecture video", "lymphatic-concept-videos.html")],
    "L15": [("Respiratory system lecture video", "respiratory-concept-videos.html")],
    "L16": [("Respiratory system lecture video", "respiratory-concept-videos.html")],
    "L17": [("Digestive system lecture video", "gi-concept-videos.html")],
    "L18": [("Digestive system lecture video", "gi-concept-videos.html")],
    "L19": [("Endocrine system lecture video", "endocrine-concept-videos.html")],
    "L20": [("Endocrine system lecture video", "endocrine-concept-videos.html")],
    "L21": None,
    "L22": [("Male reproductive lecture video", "reproductive-male-concept-videos.html")],
    "L23": [("Female reproductive lecture video", "reproductive-female-concept-videos.html")],
    "L24": [("Nervous tissue lecture video", "nervous-tissue-concept-videos.html"),
            ("Brain, CSF and meninges lecture video", "brain-meninges-concept-videos.html")],
    "L25": [("Nervous tissue lecture video", "nervous-tissue-concept-videos.html"),
            ("Brain, CSF and meninges lecture video", "brain-meninges-concept-videos.html")],
    "L26": [("Brain, CSF and meninges lecture video", "brain-meninges-concept-videos.html")],
    "L27": [("Spinal cord and peripheral nerves lecture video", "spinal-pns-concept-videos.html")],
    "L28": [("Spinal cord and peripheral nerves lecture video", "spinal-pns-concept-videos.html"),
            ("Cranial nerves lecture video", "cranial-nerves-concept-videos.html")],
    "L29": [("Autonomic nervous system lecture video", "ans-concept-videos.html")],
}
# Same topic as an earlier lesson: say so instead of repeating the packet ask.
SECOND_DAY = {"L09": "L08", "L12": "L11", "L16": "L15", "L18": "L17", "L20": "L19", "L25": "L24"}
UNIT_OF = {"Midterm Exam I": 1, "Midterm Exam II": 2, "Midterm Exam III": 3, "Midterm Exam IV": 4, "Final Lecture Exam": 5}
ROM = ["I", "II", "III", "IV", "V"]
PRAC_DATES = ["2027-02-08", "2027-03-03", "2027-03-29", "2027-04-28", "2027-05-24"]
UNCONFIRMED_DUE = {}  # her answer Dec 29: Tissues packet is due Wed Jan 27
DAY = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MONTH = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def D(s): return dt.date.fromisoformat(s)
def short(s): d = D(s); return f"{DAY[d.weekday()][:3]} {MON[d.month-1]} {d.day}"
def longd(s): d = D(s); return f"{DAY[d.weekday()]}, {MONTH[d.month-1]} {d.day}"
def mid(s): d = D(s); return f"{DAY[d.weekday()]}, {MON[d.month-1]} {d.day}"


def practical_for(date):
    for i, p in enumerate(PRAC_DATES):
        if date <= p: return i
    return 4


# ---------- HTML pieces (inline styles only; Canvas strips <style>, <script>, <svg>) ----------
def eyebrow(text, color=OX):
    return (f'<p style="margin: 0 0 6px; font-size: 12px; font-weight: bold; letter-spacing: 2px; '
            f'text-transform: uppercase; color: {color};">{esc(text)}</p>')


def todo_li(text):
    return (f'<li style="list-style: none; margin: 10px 0; padding: 10px 12px; border: 1px dashed {GOLD}; '
            f'font-size: 15px; color: {INK};"><strong>[TO CONFIRM]</strong> {esc(text)}</li>')


# Colored circle icons, same colors and icons as the Learning Guide (canvas/build_circle_icons.py).
# src="ICON:<type>-<icon>.svg" is swapped for the Canvas file URL when the page is posted.
def kind_for(title, href=None):
    t = title.lower()
    rules = [("watch", "vid-cam"), ("rewatch", "vid-cam"), ("brain dump", "rec-pen"),
             ("study for practical", "exm-list"), ("study for", "exm-target"), ("practical exam", "exm-list"),
             ("midterm", "exm-target"), ("final lecture exam", "exm-target"), ("come to class", "rd-cal"),
             ("bring your finished packet", "cls-clip"), ("finish the", "cls-clip"), ("start the", "cls-clip"),
             ("quiz at the start of class", "rd-people"), ("walkthrough:", "rd-screen"),
             ("get your lab packet", "lab-clip"), ("bring your lab packet", "lab-clip"), ("microscopes", "lab-lens"),
             ("intro concepts", "lab-task"), ("lab quiz", "lab-check"),
             ("email", "hlp-mail"), ("study with me", "hlp-people"), ("tutoring", "hlp-help"),
             ("recall cards", "rec-cards"), ("brain dumps", "rec-pen"), ("games", "rec-game"),
             ("walkthrough, practice", "rd-screen"), ("study guide", "rd-book"), ("study questions", "rec-pen"),
             ("structure list", "lab-list"), ("atlas", "lab-map"), ("loops", "lab-loop"), ("histology", "lab-lens"),
             ("muscle charts", "lab-table"), ("competency", "exm-list"), ("mastery check", "exm-clip"),
             ("how to study", "exm-steps")]
    for k, v in rules:
        if k in t: return v
    return "rd-book"


def circle(kind):
    return (f'<img src="ICON:{kind}.svg" alt="" width="40" height="40" '
            f'style="flex: 0 0 auto; width: 40px; height: 40px; margin: 0 14px 0 0;">')


def print_pdf(href):
    """The accessible web page is the main link. Its tagged PDF is a separate Print (PDF) link."""
    import re
    if not href or not href.startswith(SP): return None
    path = href[len(SP):].split("#")[0]
    m = re.fullmatch(r"note-sheets-module-(\d)\.html", path)
    if m: return SP + f"packets/BIO004-Unit{m.group(1)}-Note-Sheet-Packet.pdf"
    if re.fullmatch(r"walkthroughs/walk-l0[1-5]-[a-z-]+-packet\.html", path): return SP + path[:-5] + ".pdf"
    if path == "competency-list.html": return SP + "BIO004-Competency-List.pdf"
    if path == "study-questions.html": return SP + "BIO004-Study-Questions.pdf"
    if path == SEM: return SP + "lab-packets/BIO004-Lab-Packet-All-Semester.pdf"
    if path == "BIO004-Structure-List.html": return SP + "lab-packets/BIO004-Lab-Structure-List-All-Practicals.pdf"
    m = re.fullmatch(r"lab-packets/practical-([iv]+)\.html", path)
    if m: return SP + f"lab-packets/BIO004-Practical-{m.group(1).upper()}-Lab-Packet.pdf"
    if path == "study-guide-unit-1.html": return SP + "study-guide-unit-1.pdf"
    return None


def step(title, hint="", href=None):
    h = f'<span style="display: block; color: {GRAY}; font-size: 14px; font-weight: normal; margin-top: 2px;">{hint}</span>' if hint else ""
    body = f'<span style="flex: 1 1 auto;"><strong style="font-size: 16px; color: {INK};">{title}</strong>{h}</span>'
    base = f"list-style: none; margin: 0 28px 0 0; padding: 0; border-bottom: 1px solid {LINE}; flex: 1 1 280px;"
    row = "display: flex; align-items: center; padding: 10px 0; min-height: 56px;"
    ic = circle(kind_for(re_strip(title), href))
    if href:
        ext = not href.startswith(SP) and not href.startswith("mailto:")
        tgt = "" if href.startswith("mailto:") else ' target="_blank" rel="noopener"'
        return (f'<li style="{base}"><a href="{href}"{tgt} style="{row} color: {INK}; text-decoration: none;">'
                f'{ic}{body}<span aria-hidden="true" style="color: {OX}; font-size: 18px; padding-left: 12px;">{"&#8599;" if ext else "&#8594;"}</span></a>'
                + (f'<p style="margin: -6px 0 10px 54px; font-size: 14px;"><a href="{pdf}" target="_blank" rel="noopener" aria-label="Print (PDF): {esc(re_strip(title), quote=True)}, opens in a new tab" style="color: {OX};">Print (PDF)</a></p>' if (pdf := print_pdf(href)) else "")
                + '</li>')
    return f'<li style="{base}"><div style="{row}">{ic}{body}</div></li>'


def re_strip(t):
    import re
    return re.sub(r"<[^>]+>", "", t)


def todo_list(items, empty):
    """items: ("todo", text) or (title, hint, href). Rows sit two across, like the Learning Guide."""
    if not items:
        return f'<p style="margin: 14px 0; color: {INK}; font-size: 15px;">{empty}</p>'
    out = []
    for it in items:
        if it[0] == "todo":
            out.append(todo_li(it[1]).replace("list-style: none;", "list-style: none; flex: 1 1 100%; margin-right: 28px;", 1))
        else:
            out.append(step(*it))
    return f'<ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-wrap: wrap;">{"".join(out)}</ul>'


def block(n, title, sub, inner, note=""):
    nt = f'<p style="margin: 0 0 10px; color: {INK}; font-size: 15px;">{note}</p>' if note else ""
    return (f'<section style="display: flex; flex-wrap: wrap; border-top: 1px solid {LINE}; padding: 28px 0 22px;">'
            f'<div style="flex: 1 1 260px; padding: 0 28px 14px 0;">'
            f'<p style="margin: 0;"><span aria-hidden="true" style="color: {OX}; font-size: 48px; font-weight: 300; line-height: 1; margin-right: 12px; vertical-align: -6px;">{n}</span>'
            f'<span style="font-size: 22px; font-weight: 800; color: {INK};">{esc(title)}</span></p>'
            f'<p style="margin: 8px 0 0; color: {INK}; font-size: 15px; line-height: 1.5;">{sub}</p></div>'
            f'<div style="flex: 2 1 380px;">{nt}{inner}</div></section>')


def stats(cells):
    out = ''.join(
        f'<div style="flex: 1 1 170px; border-top: 1px solid {LINE}; padding: 14px 16px 0 0; margin: 0 16px 18px 0;">'
        f'{eyebrow(e)}<p style="margin: 0; font-size: 24px; color: {INK};">{esc(big)}</p>'
        f'<p style="margin: 4px 0 0; font-size: 14px; color: {GRAY};">{esc(small)}</p></div>' for e, big, small in cells)
    return f'<div style="display: flex; flex-wrap: wrap; margin: 4px 0 14px;">{out}</div>'


def rows_links(items):
    return todo_list([(esc(n), esc(hint), h) for n, hint, h in items], "")


# ---------- data ----------
def load():
    g = json.load(open(os.path.join(OUT, "guide-days.json")))
    days = g["days"]
    # her calls Dec 28: bone (Ch 6) on Midterm II, muscle (Ch 10, 11) on Midterm III. Exam names from the schedule CSV.
    ex = {r["Date"]: r for r in csv.DictReader(open(os.path.join(ROOT, "bio004-solano-spring2027-schedule.csv")))}
    for d in days:
        r = ex.get(d["date"], {})
        for col in r:
            v = r[col] or ""
            if v.startswith("MIDTERM EXAM") and (d.get("lec") or "").startswith("MIDTERM EXAM"):
                # her answer Dec 29: Chapters 7 and 8 (skeleton, competencies 33 to 49) are on Midterm II and Practical II
                d["lec"] = v.replace("Chapters 6, 9, 18 and 19", "Chapters 6, 7, 8, 9, 18 and 19")
    sched = {r["Date"]: r for r in csv.DictReader(open(os.path.join(ROOT, "bio004-solano-spring2027-schedule.csv")))}
    comps = list(csv.DictReader(open(os.path.join(OUT, "competencies.csv"))))
    for d in days:
        r = sched.get(d["date"], {})
        d["lesson"] = r.get("Lesson", "")
        d["block"] = r.get("Lecture exam block", "")
        d["lec_comps"] = [(int(c["Number"]), c["Competency"]) for c in comps if c["Lecture date"] == d["date"]]
        d["lab_comps"] = [(int(c["Number"]), c["Competency"]) for c in comps if c["Lab date"] == d["date"]]
    return days


def exam_names(d):
    return [t.strip() for t in (d.get("test") or "").split(";") if t.strip()]


def unit_of_day(d):
    # her call Dec 28: bone tissue in detail is Module 2 and on Midterm II
    if d.get("lesson") == "L06": return 2
    if d["block"] in UNIT_OF: return UNIT_OF[d["block"]]
    for t_ in exam_names(d):
        if t_ in UNIT_OF: return UNIT_OF[t_]
    for name, u in UNIT_OF.items():
        if name.upper() in (d.get("lec") or "").upper() or name.upper() in (d.get("lab") or "").upper(): return u
    return None


# ---------- one class day ----------
def class_day(d, n0, shell, first, carry, show_todo=True):
    """Returns (html, new_carry). carry = lessons whose video was optional before (Intro)."""
    date = d["date"]
    lec, lab, fmt = d.get("lec") or "", d.get("lab") or "", d.get("fmt") or ""
    tests = exam_names(d)
    is_tbl = fmt.startswith("TBL")
    final_in_lab = "FINAL LECTURE EXAM" in lab.upper()
    lec_exam = any(t.startswith("Midterm") for t in tests) and "MIDTERM" in lec.upper()
    prac = "PRACTICAL EXAM" in lab.upper()
    unit = unit_of_day(d) or 1
    pk = d.get("pk") or []
    lesson = d["lesson"]

    # ----- 1 pre-work, in the order to do it: video, then its packet; brain dumps last -----
    pre = []
    if first:
        note = ("<strong>Optional head start.</strong> Nothing is due before the first class. "
                "The Intro and Cell packets are due Monday, Jan 25. The lecture videos are optional. Start early if you want to.")
        pre = []
        for pp, nm, vids in (("walkthroughs/walk-l01-introduction-packet.html", "Intro to Anatomy", [("Introduction to anatomy", "week1-concept-videos.html")]),
                             ("walkthroughs/walk-l02-cell-packet.html", "Cell", [("Cell", "cell-concept-videos.html")])):
            pre += packet_rows(pp, nm, vids)
        pre_html = block(n0, "Pre-work", "Nothing is due before the first class.", todo_list(pre, ""), note)
    else:
        lessons = carry + ([lesson] if lesson else [])
        dumps = [c for c in d["lec_comps"]]
        for L in carry:  # lectures taught earlier whose packet is due now
            pass
        if lesson and lesson not in SECOND_DAY:
            # each lesson: video then its packet
            pk_by = {p[0].split("/")[-1][:8]: p for p in pk}
            for L in lessons:
                vids = VIDEOS.get(L)
                p_for = [p for p in pk if p[0].split("/")[-1].startswith("walk-" + L.lower())]
                if p_for:
                    for p in p_for:
                        nm = re.sub(r" packet$", "", p[1].replace("The ", ""))
                        pre += packet_rows(p[0], nm, [(vn.replace(" lecture video", ""), vh) for vn, vh in (vids or [])])
                    continue
                if vids is None:
                    pre.append(("todo", f"No lecture video of yours yet for {L} ({lec}). Record one, or tell me what to link."))
                else:
                    for vn, vh in vids:
                        pre.append((f"Watch the {vn}", "The TBL quiz is on this" if is_tbl else "Watch it before class", SP + vh))
                if L not in ("L01",):
                    pre.append(("todo", f"Packet for {L} is not built yet. Students have no packet for this lesson until it is."))
        elif lesson in SECOND_DAY:
            first_L = SECOND_DAY[lesson]
            vids = VIDEOS.get(lesson) or []
            for vn, vh in vids:
                pre.append((f"Rewatch the {vn} if you need to", "Same topic as last class" + (". The TBL quiz is on this." if is_tbl else "."), SP + vh))
            pre.append(("todo", f"Say what is due for this second {lec.lower()} class (a second packet, or the same one)."))
        if date in UNCONFIRMED_DUE:
            pre.insert(0, ("todo", UNCONFIRMED_DUE[date]))
        # brain dumps: lecture competencies taught in the lessons above
        bd = sorted({n for n, _ in d["lec_comps"]} | {n for L in carry for n in CARRY_COMPS.get(L, [])})
        if bd and not lec_exam:
            pre.append(("Draw your brain dump note sheets from memory", f"Sheets {rng(bd)}. Do these last, without looking.",
                        SP + f"note-sheets-module-{unit}.html"))
        if prac:
            pi = practical_for(date)
            pre.append((f"Study for Practical Exam {ROM[pi]}", "Name every structure on the list for this practical", lab_page(ROM[pi])))
        if lec_exam or final_in_lab:
            name = "the Final Lecture Exam" if final_in_lab else [t for t in tests if t.startswith("Midterm")][0]
            pre.append((f"Study for {name}", "The competency list shows everything it covers", SP + COMP))
            if PR12_LIVE:
                pre.append(("Answer the study questions for this exam", "Use your own paper, then try again without looking", SP + "study-questions.html"))
        pre_html = block(n0, "Pre-work", f"Do these at home, in order, before {mid(date)}.", todo_list(pre, "Nothing to turn in before this class."))
    pre_html += ref_line(unit, show_todo, (CARRY.get(date, []) + [lesson]) if lesson else ())

    # ----- 2 in class -----
    cls = []
    if first:
        cls.append(("Come to class. The first day is required.", "If you miss it, you will be dropped."))
    if lec_exam:
        name = [t for t in tests if t.startswith("Midterm")][0]
        cls.append((name, esc(lec.title().replace("Ii", "II").replace("Iii", "III").replace("Iv", "IV")) if False else ("Lecture exam. " + (BONE_NOTE_M1 if name == "Midterm Exam I" else "") + "Phones go on top of your backpack at the front of the room.")))
    elif final_in_lab:
        cls.append((esc(lec or "Lecture review"), "Review before the final"))
    else:
        if pk:
            cls.append((f"Bring your finished packet{'s' if len(pk) > 1 else ''}", ""))
        if is_tbl:
            cls.append((f"{fmt} quiz at the start of class",
                        f"A short quiz alone (iRAT), then with your team (tRAT). Topic: {esc(lec)}. Be on time: arrive after it starts and you get no credit for it. Phones go on top of your backpack at the front of the room."))
        elif d.get("wp"):
            cls.append((f"Short lecture and active learning: {esc(lec)}", "You practice it with your team in class", SP + d["wp"]))
        elif lec:
            cls.append((esc(lec), "Lecture topic"))
    cls_html = block(n0 + 1, "In class", f"{short(date)} · {LEC_TIME}, Room 118", todo_list(cls, "Come to class."))

    # ----- 3 in lab -----
    labs = []
    pi = practical_for(date)
    lp = lab_page(ROM[pi])
    if final_in_lab:
        labs.append(("Final Lecture Exam", "Held in the lab period. Covers the whole course. Phones go on top of your backpack at the front of the room.", SP + COMP))
    elif prac:
        labs.append((f"Practical Exam {ROM[pi]}", "Study from the structure list. Bring a pen: pencils are not allowed. Phones go on top of your backpack at the front of the room.",
                     lab_page(ROM[pi])))
        for t in tests:
            if t.lower().startswith("lab quiz"): labs.append((t, "At the start of lab"))
    elif first:
        labs.append(("Get your lab packet", "You get a printed copy today. It covers all five practicals. Bring it to every class after this."))
        labs.append(("Introduction to the course and microscopes", "Then we start on tissues"))
        labs.append(("Do the intro concepts in your lab packet at home", "Part of your study time this week, not done in lab", lp))
    elif lab:
        labs.append(("Bring your lab packet", f"Lab topic: {esc(lab)}", lp))
        for t in tests:
            if t.lower().startswith("lab quiz"): labs.append((t, "At the start of lab"))
    lab_html = block(n0 + 2, "In lab", f"{short(date)} · {shell['lab_start']}, Room 1137", todo_list(labs, "No lab this day."))

    day_head = (f'<h2 style="margin: 34px 0 4px; font-size: 26px; font-weight: 800; color: {INK};">{esc(longd(date))}</h2>'
                f'<p style="margin: 0 0 6px; color: {GRAY}; font-size: 15px;">{esc(("Short lecture and active learning" if fmt == "Walkthrough" else fmt) + ": " if fmt else "")}{esc(lec)}</p>')
    if lesson in ("L08", "L09"):
        day_head += (f'<p style="margin: 8px 0 6px; padding: 12px 14px; border: 1px solid {INK}; color: {INK}; font-size: 15px;">'
                     f'<strong>Muscle is Module 3.</strong> It is tested on Midterm III, not Midterm II.</p>')
    if lesson == "L06":
        day_head += (f'<p style="margin: 8px 0 6px; padding: 12px 14px; border: 1px solid {INK}; color: {INK}; font-size: 15px;">'
                     f'<strong>Bone today is Module 2.</strong> {BONE_NOTE_L06}</p>')
    if shell["lab_first"]:
        return day_head + pre_html + lab_html.replace(f">{n0 + 2}</span>", f">{n0 + 1}</span>", 1) + cls_html.replace(f">{n0 + 1}</span>", f">{n0 + 2}</span>", 1)
    return day_head + pre_html + cls_html + lab_html


BONE_NOTE_L06 = ("Bone in detail is on Midterm II, not Midterm I. "
                 "Midterm I on Wednesday tests only the basics of bone and cartilage that you learned with tissues.")
BONE_NOTE_M1 = "Covers Module 1. Bone and cartilage only at the basic level you learned with tissues. Bone in detail is on Midterm II. "

CARRY_COMPS = {}


# Each class day's notes chapter (notes/module-N.html lists them; live since PR 10).
NOTES = {"L01": [("m1-intro", "The Language of Anatomy"), ("m1-cavities", "Body Cavities and Regions")],
         "L02": [("m1-cell-anatomy", "Anatomy of the Cell")], "L03": [("m1-tissues", "Histology: The Four Tissue Types")],
         "L04": [("m1-tissues", "Histology: The Four Tissue Types")], "L05": [("m1-integumentary", "The Integumentary System")],
         "L06": [("m2-bone", "Bone Tissue and Microanatomy")], "L07": [("m2-joints", "Articulations and Joints")],
         "L08": [("m3-muscle", "Muscle Structure and Sarcomeres")], "L09": [("m3-fascicles", "Fascicle Arrangement and Lever Systems")],
         "L10": [("m3-blood", "Blood")], "L11": [("m3-heart", "The Heart")], "L12": [("m3-conduction", "The Cardiac Conduction System")],
         "L13": [("m3-vessels", "Blood Vessels, Structure and Types"), ("m3-vessel-disorders", "Blood Vessel Disorders and Fetal Circulation")],
         "L14": [("bio004-m4-lymphatic", "The lymphatic system")], "L15": [("bio004-m4-respiratory", "The respiratory system")],
         "L16": [("bio004-m4-respiratory", "The respiratory system")],
         "L17": [("bio004-m4-gi-part-1", "The digestive system, part I"), ("bio004-m4-gi-part-2", "The digestive system, part II")],
         "L18": [("bio004-m4-gi-part-3", "The digestive system, part III"), ("bio004-m4-blood-flow", "Blood flow of the abdomen and lower limb")],
         "L19": [("bio004-m4-endocrine", "Endocrine anatomy")], "L20": [("bio004-m4-endocrine", "Endocrine anatomy")],
         "L21": [("bio004-m5-urinary", "The urinary system")], "L22": [("bio004-m5-male-reproductive", "The male reproductive system")],
         "L23": [("bio004-m5-female-reproductive", "The female reproductive system"), ("m4-pregnancy", "Pregnancy and Birth")],
         "L24": [("bio004-m5-nervous-tissue", "Functional organization and nervous tissue"), ("bio004-m5-meninges-csf", "The meninges and cerebrospinal fluid")],
         "L25": [("bio004-m5-nervous-tissue", "Functional organization and nervous tissue"), ("bio004-m5-meninges-csf", "The meninges and cerebrospinal fluid")],
         "L26": [("bio004-m5-brain", "The brain"), ("bio004-m5-brainstem", "The brainstem"), ("bio004-m5-integration", "Gross anatomy and neuronal integration")],
         "L27": [("bio004-m5-cord-pns-cranial-nerves", "The spinal cord, the peripheral nervous system, and the cranial nerves")],
         "L28": [("bio004-m5-cord-pns-cranial-nerves", "The spinal cord, the peripheral nervous system, and the cranial nerves")],
         "L29": [("bio004-m5-plexuses-ans", "The nerve plexuses and the autonomic nervous system")]}


def ref_line(unit, show_todo=True, lessons=()):
    ch = []
    for L in lessons:
        for c in NOTES.get(L, []):
            if c not in ch: ch.append(c)
    if ch:
        parts = [f'<a href="{SP}notes/{f}.html" target="_blank" rel="noopener" style="color: {INK};">{esc(t)}</a>' for f, t in ch]
        links = parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]
        return (f'<p style="margin: 0 0 4px; padding: 0 0 14px; color: {GRAY}; font-size: 14px;">Reference, if you need it: '
                f'{links} (Module {unit} lecture notes). Not required. {print_note(unit)} '
                f'<a href="{SP}notes/module-{unit}.html" target="_blank" rel="noopener" style="color: {INK};">All Module {unit} notes</a></p>')
    return _ref_module(unit, show_todo)


def print_note(unit):
    return ("You do not need to print them. Dr. Rennie gives you a printed copy on the first day of class." if unit == 1
            else "You do not need to print them. Dr. Rennie gives you a printed copy at the start of the module.")


def _ref_module(unit, show_todo=True):
    """Learning Guide wording: lecture notes are reference, not a step."""
    tc = (f' <span style="border: 1px dashed {GOLD}; padding: 2px 6px; font-size: 13px;"><strong>[TO CONFIRM]</strong> '
          f'Unit 1 notes still include cell physiology that moved to BIO 005. Which file should this link to?</span>') if False else ""
    return (f'<p style="margin: 0 0 4px; padding: 0 0 14px; color: {GRAY}; font-size: 14px;">Reference, if you need it: '
            f'<a href="{SP}notes/module-{unit}.html" target="_blank" rel="noopener" style="color: {INK};">Module {unit} lecture notes</a>. Not required. {print_note(unit)}{tc}</p>')


def rng(nums):
    nums = sorted(nums); out = []; s = p = nums[0]
    for x in nums[1:]:
        if x == p + 1: p = x; continue
        out.append((s, p)); s = p = x
    out.append((s, p))
    parts = [f"{a} to {b}" if b > a + 1 else (f"{a} and {b}" if b == a + 1 else f"{a}") for a, b in out]
    return ", ".join(parts[:-1]) + (" and " if len(parts) > 1 else "") + parts[-1]


MORE = [
    ("Recall cards", "Answer first, then flip to check", SP + "mastery-os.html#s-recall"),
    ("Brain dumps", "Write all you remember, then check", SP + "mastery-os.html#s-dumps"),
    ("Anatomy games", "Recall practice you can play", SP + "games.html"),
    ("Structure list", "Every structure you need to name, sorted by practical", lab_page()),
    ("Digital Atlas", "Labeled images to study from", "https://drsrennie-stack.github.io/new-digital-atlas/"),
    ("Loops", "Repeat ID practice until it sticks", SP + "mastery-os.html#s-loops"),
    ("Histology help", "Tissues under the microscope, with chart practice", SP + "histology-help.html"),
    ("Muscle charts: I, O, A", "Insertion, origin and action", "https://www.medmasterscollaborative.com/muscle-charts-i-o-a-inn"),
    ("Competency list", "Everything the exam can ask", SP + COMP),
] + ([("Study questions", "Every competency as a question. Answer on your own paper, then try again without looking.", SP + "study-questions.html")] if PR12_LIVE else []) + [
    ("Mastery Check", "Practice exams built like the real one. Score yourself.", SP + "bio004-mastery-check.html"),
    ("How to study", "A step-by-step study plan", SP + "bio004-study-process.html"),
]
HELP = [("Email Dr. Rennie", "srennie@solano.edu", "mailto:srennie@solano.edu"),
        ("Study With Me", "Join or host a study session", SP + "study-session-signup.html"),
        ("Free tutoring", "Free, in person or on Zoom", "https://solano.edu/centers/astc/index.php")]
WALK_PRACTICE = {1: [("Introduction walkthrough, practice mode", "Turn on Practice to hide the names", SP + "walkthroughs/walk-l01-introduction.html"),
                     ("Module 1 study guide, Part 1", "Foundations and body cavities", SP + "study-guide-unit-1.html#part1")],
                 2: [("Cell walkthrough, practice mode", "Turn on Practice to hide the names", SP + "walkthroughs/walk-l02-cell.html"),
                     ("Tissues walkthrough, practice mode", "Turn on Practice to hide the names", SP + "walkthroughs/walk-l03-tissues.html"),
                     ("Module 1 study guide, Parts 2 and 3", "The cell and tissues", SP + "study-guide-unit-1.html#part2")],
                 3: [("Muscle and nervous tissue walkthrough, practice mode", "Turn on Practice to hide the names", SP + "walkthroughs/walk-l04-muscle-nervous.html"),
                     ("Integumentary walkthrough, practice mode", "Turn on Practice to hide the names", SP + "walkthroughs/walk-l05-integumentary.html"),
                     ("Module 1 study guide, Parts 3 and 4", "Tissues and the skin", SP + "study-guide-unit-1.html#part3")],
                 4: [("Module 1 study guide, Part 6", "Blood, for Practical I", SP + "study-guide-unit-1.html#part6")]}


def week_page(wk, ds, all_days, shell):
    cls_days = [d for d in ds if d["kind"] == "class"]
    hol = [d for d in ds if d["kind"] != "class"]
    units = sorted({u for u in (unit_of_day(d) for d in cls_days) if u})
    ulabel = "Module " + " and ".join(str(u) for u in units) if units else ""
    label = WEEK_LABEL[wk]
    tests = [t for d in cls_days for t in exam_names(d)]
    later = [d for d in all_days if d["date"] > ds[-1]["date"] and any(
        t.startswith(("Practical", "Midterm", "Final")) for t in exam_names(d))]
    big_tests = [(d, t) for d in cls_days for t in exam_names(d) if t.startswith(("Practical", "Midterm", "Final"))]
    if big_tests:
        nx = ("This week", ", ".join(t for _, t in big_tests))
    elif later:
        d0 = later[0]; t0 = [t for t in exam_names(d0) if t.startswith(("Practical", "Midterm", "Final"))][0]
        nx = (short(d0["date"]), t0)
    else:
        nx = ("None", "")
    quizzes = [t for t in tests if t.startswith(("TBL", "Lab quiz"))]
    strip = stats([("Class days", " and ".join(short(d["date"]).split(" ", 1)[1] for d in cls_days) or "None",
                    " and ".join(DAY[D(d["date"]).weekday()] for d in cls_days)),
                   ("Quizzes", ", ".join(q.replace(" iRAT and tRAT", "") for q in quizzes) or "None", " and ".join(x for x, ok in (("TBL quiz in class", any(q.startswith("TBL") for q in quizzes)), ("Lab quiz in lab" if not any(q.startswith("TBL") for q in quizzes) else "lab quiz in lab", any(q.startswith("Lab") for q in quizzes))) if ok)),
                   ("Exams", nx[0] if big_tests else "None this week", nx[1] if big_tests else ""),
                   ("Next exam", nx[0] if not big_tests else (short(later[0]["date"]) if later else "None"),
                    nx[1] if not big_tests else ([t for t in exam_names(later[0]) if t.startswith(("Practical", "Midterm", "Final"))][0] if later else ""))])
    head = (eyebrow(f"Week {wk}" + (f" · {ulabel}" if ulabel else ""))
            + f'<p style="margin: 0 0 8px; font-size: 44px; line-height: 1.1; font-weight: 800; color: {INK};">Week {wk} '
              f'<span style="font-weight: 300; color: {OX};">{esc(label)}</span></p>'
            + f'<p style="margin: 0 0 18px; font-size: 20px; color: {INK};">Start at <strong>1</strong>. Work your way down.</p>')
    hl = "".join(f'<p style="margin: 0 0 6px; color: {INK}; font-size: 15px;"><strong>No class {esc(short(h["date"]))}.</strong> '
                 f'{esc((h.get("lec") or "Holiday").replace("Holiday: ", "").replace(" No classes.", ""))}</p>' for h in hol)
    body, n = "", 1
    first_class = all_days_first(all_days)
    for d in cls_days:
        body += class_day(d, n, shell, d["date"] == first_class, CARRY.get(d["date"], []), show_todo=(n == 1))
        n += 3
    nxt = [d for d in all_days if d["date"] > ds[-1]["date"] and d["kind"] == "class"]
    done = (f'<p style="margin: 26px 0 0; padding: 18px 0; border-top: 2px solid {INK}; font-size: 19px; color: {INK};">'
            f'<strong>You are done with Week {wk}</strong> when everything in 1 to {n - 1} is done.'
            + (f' Next class: <strong>{esc(longd(nxt[0]["date"]))}</strong>.' if nxt else "") + '</p>')
    help_ = block(n, "Need help?", "<strong>Office hours</strong> are in your syllabus.", rows_links(HELP))
    more_items = WALK_PRACTICE.get(wk, []) + MORE
    more = (f'<details style="border-top: 1px solid {LINE}; padding: 20px 0;"><summary style="cursor: pointer; font-size: 18px; font-weight: bold; color: {OX};">'
            f'More practice (optional)</summary><p style="margin: 8px 0 6px; color: {GRAY}; font-size: 14px;">Optional and extra. Open it after everything in 1 to {n - 1} is done.</p>'
            f'{rows_links(more_items)}</details>')
    groups = []
    for d in cls_days:
        if d["lec_comps"]: groups.append((f"{mid(d['date'])}, lecture", d["lec_comps"]))
        if d["lab_comps"]: groups.append((f"{mid(d['date'])}, lab", d["lab_comps"]))
    comps = "".join(f'<p style="margin: 14px 0 6px; font-weight: bold; color: {INK};">{esc(h)}</p>' +
                    "".join(f'<p style="margin: 0 0 4px; color: {INK};"><span style="color: {OX}; font-weight: bold; display: inline-block; min-width: 34px;">{n_}</span>{esc(t)}</p>' for n_, t in items)
                    for h, items in groups)
    cdet = (f'<details style="border-top: 1px solid {LINE}; padding: 20px 0;"><summary style="cursor: pointer; font-size: 18px; font-weight: bold; color: {INK};">'
            f'What you should be able to do this week</summary><p style="margin: 8px 0 0; color: {GRAY}; font-size: 14px;">The numbers match your Competency Packet.</p>{comps}</details>') if groups else ""
    times = (f'<div style="border-top: 1px solid {LINE}; padding: 20px 0 0;">{eyebrow("When and where")}'
             f'<p style="margin: 0 0 4px; color: {INK};">Lecture: Monday and Wednesday, 5:30 to 6:45 pm, Room 118</p>'
             f'<p style="margin: 0 0 4px; color: {INK};">Lab (section {shell["crn"]}): Monday and Wednesday, {shell["lab"]}, Room 1137</p>'
             f'<p style="margin: 0; color: {INK};">Vacaville Center. Links open in a new tab.</p></div>')
    module = f"Week {wk} · {ulabel} · {label}" if ulabel else f"Week {wk} · {label}"
    title = f"Week {wk} · {label}"
    return module, title, f'<div style="max-width: 1080px;">{head}{strip}{hl}{body}{done}{help_}{more}{cdet}{times}</div>'


def all_days_first(days):
    return [d for d in days if d["kind"] == "class"][0]["date"]


CARRY = {}


def main():
    days = load()
    first = all_days_first(days)
    # Intro (L01) is taught on the first day; its video and packet are due with the Cell packet on Jan 25.
    nxt = [d for d in days if d["kind"] == "class" and d["date"] > first][0]
    CARRY[nxt["date"]] = ["L01"]
    CARRY_COMPS["L01"] = [n for d in days if d["date"] == first for n, _ in d["lec_comps"]]
    weeks = {}
    for d in days:
        if d["week"] is None: continue
        weeks.setdefault(d["week"], []).append(d)
    data = {}
    os.makedirs(os.path.join(OUT, "preview"), exist_ok=True)
    for course, shell in SHELLS.items():
        data[course] = []
        for wk in sorted(weeks):
            module, title, body = week_page(wk, weeks[wk], days, shell)
            assert "\u2014" not in body, wk
            assert "KEY" not in body and "answers.html" not in body, wk
            data[course].append({"week": wk, "module": module, "title": title, "body": body})
            if course == "1398057":
                open(os.path.join(OUT, "preview", f"week-{wk:02d}.html"), "w").write(
                    f"<!doctype html><html lang=en><meta charset=utf-8><title>{esc(title)}</title>"
                    f"<body style='font-family: Lato, Arial, sans-serif; margin: 32px;'>{body}</body></html>")
    json.dump(data, open(os.path.join(OUT, "weeks.json"), "w"))
    todos = sum(w["body"].count("[TO CONFIRM]") for w in data["1398057"])
    print("ok", len(data["1398057"]), "weeks,", todos, "to-confirm boxes")


if __name__ == "__main__":
    main()
