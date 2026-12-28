"""Build the repeating six-item weekly pages for Canvas (Weeks 1 and 2 first).

Every week has the same six items in the same order:
  1 This week, 2 Before Monday, 3 Monday, 4 Before Wednesday,
  5 Wednesday, 6 More practice (optional).
Holidays and exam days keep their slot and say so.

Output: canvas/weekly/weekly-pages.json (one entry per shell) and
canvas/weekly/preview/*.html. Pages use inline styles only (Canvas strips
<style> and <script>). Run: python3 canvas/build_weekly.py
"""
import json, os, re, html

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "weekly")
SP = "https://drsrennie-stack.github.io/anatomy-spring27/"
W = SP + "walkthroughs/"

SHELLS = {
    "1398057": {"crn": "10378", "lab": "2:00 to 4:50 pm"},
    "1398060": {"crn": "10379", "lab": "7:00 to 9:50 pm"},
}

INK, OX, GRAY, LINE, GOLD = "#1b1b1d", "#8b3a2e", "#4a4a4f", "#D4D4D8", "#C9A14A"
STEPS = ["This week", "Before Monday", "Monday", "Before Wednesday",
         "Wednesday", "More practice (optional)"]

esc = html.escape


IC = {
    "play": '<circle cx="12" cy="12" r="9"/><path d="M10 8.5v7l5.5-3.5z"/>',
    "doc": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
    "cal": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4M8 14h3"/>',
    "cards": '<rect x="3" y="7" width="13" height="13" rx="2"/><path d="M8 4h11a2 2 0 0 1 2 2v11"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l3 3 5-6"/>',
    "game": '<rect x="3" y="8" width="18" height="10" rx="4"/><path d="M8 11v4M6 13h4M15.5 12h.01M18 14h.01"/>',
    "pen": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13 7l4 4"/>',
}
# fill color, stroke color, ring color for each icon kind (Learning Guide look)
IC_COL = {"doc": (OX, "#FFFFFF", OX), "play": (INK, "#FFFFFF", INK), "cal": (GOLD, INK, GOLD),
          "cards": ("#FFFFFF", INK, INK), "check": ("#FFFFFF", INK, INK), "game": ("#FFFFFF", INK, INK),
          "pen": ("#FFFFFF", INK, INK)}


def icon_for(text):
    t = text.lower()
    if "video" in t: return "play"
    if "walkthrough" in t: return "cal"
    if "brain dump" in t: return "pen"
    if "loops" in t: return "cards"
    if "mastery" in t: return "check"
    if "word dx" in t or "game" in t: return "game"
    return "doc"


def circ(kind):
    fill, stroke, ring = IC_COL[kind]
    return (f'<span aria-hidden="true" style="display: inline-block; flex: 0 0 auto; width: 40px; height: 40px; border-radius: 50%; '
            f'background: {fill}; border: 3px solid #FFFFFF; outline: 1px solid {ring}; text-align: center; margin: 2px 16px 0 2px;">'
            f'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="{stroke}" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round" style="margin-top: 9px;">{IC[kind]}</svg></span>')


ROW = f"list-style: none; margin: 0; padding: 14px 0; border-bottom: 1px solid {LINE};"


def link(text, href, note="", kind=None):
    kind = kind or icon_for(text)
    n = f'<br><span style="color: {GRAY}; font-size: 14px;">{esc(note)}</span>' if note else ""
    return (f'<li style="{ROW}"><a href="{href}" target="_blank" rel="noopener" '
            f'style="display: flex; align-items: flex-start; color: {INK}; text-decoration: none;">{circ(kind)}'
            f'<span style="flex: 1 1 auto;"><strong style="font-size: 16px; text-decoration: underline; text-decoration-color: {LINE};">{esc(text)}</strong>{n}</span>'
            f'<span aria-hidden="true" style="color: {OX}; font-size: 18px; padding-left: 12px;">&rarr;</span></a></li>')


def item(text, note=""):
    n = f'<br><span style="color: {GRAY}; font-size: 14px;">{esc(note)}</span>' if note else ""
    return f'<li style="{ROW}"><span style="color: {INK}; font-size: 16px; line-height: 1.6;">{text}</span>{n}</li>'


def todo(text):
    """Placeholder only Dr. Rennie should see before publishing."""
    return (f'<li style="list-style: none; margin: 10px 0; padding: 10px 12px; border: 1px dashed {GOLD};">'
            f'<span style="color: {INK}; font-size: 15px;"><strong>[TO CONFIRM]</strong> {esc(text)}</span></li>')


def ul(*lis):
    return f'<ul style="margin: 0; padding: 0; list-style: none;">{"".join(lis)}</ul>'


def p(text, size=16, color=INK, mb=10):
    return f'<p style="margin: 0 0 {mb}px; color: {color}; font-size: {size}px; line-height: 1.6;">{text}</p>'


def eyebrow(text, color=OX):
    return (f'<p style="margin: 0 0 4px; font-size: 12px; font-weight: bold; letter-spacing: 2px; '
            f'text-transform: uppercase; color: {color};">{esc(text)}</p>')


def row(num, label, title, left_text, right):
    lt = p(left_text, size=15, mb=0) if left_text else ""
    return (f'<div style="display: flex; flex-wrap: wrap; border-top: 1px solid {LINE}; padding: 30px 0 26px; margin: 0;">'
            f'<div style="flex: 1 1 280px; display: flex; padding: 0 32px 16px 0;">'
            f'<span style="color: {OX}; font-size: 52px; font-weight: 300; line-height: 0.9; margin-right: 18px;">{num}</span>'
            f'<div>{eyebrow(label)}<h2 style="margin: 0 0 10px; font-size: 24px; font-weight: 800; color: {INK};">{esc(title)}</h2>{lt}</div></div>'
            f'<div style="flex: 2 1 360px;">{right}</div></div>')


def stats(cells):
    """Learning Guide strip: eyebrow, big value, small caption, thin rule above."""
    out = ''.join(
        f'<div style="flex: 1 1 180px; border-top: 1px solid {LINE}; padding: 14px 18px 0 0; margin: 0 18px 18px 0;">'
        f'{eyebrow(e)}<p style="margin: 0; font-size: 28px; color: {INK};">{esc(big)}</p>'
        f'<p style="margin: 4px 0 0; font-size: 14px; color: {GRAY};">{small}</p></div>' for e, big, small in cells)
    return f'<div style="display: flex; flex-wrap: wrap; margin: 6px 0 24px;">{out}</div>'


def comps(nums_names):
    return ul(*[f'<li style="{ROW}"><span style="color: {OX}; font-weight: bold; display: inline-block; min-width: 34px;">{n}</span>'
                f'<span style="color: {INK}; font-size: 16px;">{esc(t)}</span></li>' for n, t in nums_names])


def page(course, wk, step, heading, intro, rows):
    """Header in the Learning Guide style, the six-step strip, then the rows."""
    bold, accent = heading.split("|")
    strip = []
    for i, s in enumerate(STEPS, 1):
        label = f"{i} {s}"
        base = "display: inline-block; padding: 7px 12px; margin: 0 6px 8px 0; font-size: 14px; text-decoration: none;"
        if i == step:
            strip.append(f'<span aria-current="page" style="{base} background: {OX}; color: #FFFFFF; border: 1px solid {OX};">{esc(label)}</span>')
        else:
            slug = wk["slugs"][i - 1]
            strip.append(f'<a href="/courses/{course}/pages/{slug}" target="_top" style="{base} color: {INK}; border: 1px solid {LINE};">{esc(label)}</a>')
    nav = f'<nav aria-label="This week, six steps" style="margin: 0 0 22px;">{"".join(strip)}</nav>'
    head = (eyebrow(wk["module"])
            + f'<p style="margin: 0 0 8px; font-size: 44px; line-height: 1.1; font-weight: 800; color: {INK};">{esc(bold)} '
              f'<span style="font-weight: 300; color: {OX};">{esc(accent)}</span></p>'
            + p(intro, size=19, mb=18)
            + f'<div style="width: 120px; border-top: 3px solid {INK}; margin: 0 0 26px;"></div>')
    return (f'<div style="max-width: 1040px;">' + head + nav + "".join(rows)
            + p("Links to course materials open in a new tab.", size=13, color=GRAY, mb=0) + '</div>')


# ---------- shared pieces ----------
LAB_PACKET = link("Lab packet, Practical I", SP + "lab-packets/practical-i.html", "Bring it to lab")
STRUCT = link("Structure list (PDF)", SP + "lab-packets/BIO004-Lab-Structure-List-All-Practicals.pdf",
              "Every structure on all five practicals")
NOTES_PDF = link("Unit 1 lecture notes (PDF)", SP + "packets/BIO004-Unit1-Lecture-Notes-Packet.pdf",
                 "Go with the lecture videos")
SHEETS_PDF = link("Unit 1 note sheets (PDF)", SP + "packets/BIO004-Unit1-Note-Sheet-Packet.pdf",
                  "Draw on these in class")
BRAIN = SP + "BIO004-M1-Note-Sheet-Packet.html"
GUIDE = SP + "study-guide-unit-1.html"
WORDDX = link("Word DX", "https://drsrennie-stack.github.io/wordDX/", "Anatomy word game")
LOOPS = link("Anatomy Loops", SP + "loops.html", "Name the structure before the timer runs out")
MASTERY = link("Mastery OS and Mastery Check", SP + "mastery-os.html", "Tells you what to study next, then checks what you know")


def times(shell):
    return ul(
        item("Lecture: Monday and Wednesday, 5:30 to 6:45 pm, Room 118"),
        item(f"Lab (section {shell['crn']}): Monday and Wednesday, {shell['lab']}, Room 1137"),
        item("All at the Vacaville Center"),
    )


def week1(course, shell):
    wk = {"n": 1, "module": "Week 1 · Unit 1 · Introduction to anatomy",
          "slugs": ["week-1-1-this-week", "week-1-2-before-monday", "week-1-3-monday",
                    "week-1-4-before-wednesday", "week-1-5-wednesday", "week-1-6-more-practice"]}
    pages = []
    # 1 This week
    pages.append(("Week 1 · 1. This week", page(course, wk, 1, "This|week",
        "Jan 18 to 20. Here is everything for the week in one place.", [
        stats([("Class days", "Wed Jan 20", "Monday is a holiday"),
               ("Due", "Nothing", "Wednesday is mandatory"),
               ("Quizzes", "None", "TBL 1 is next Monday"),
               ("Next exam", "Feb 8", "Practical Exam I")]),
        row(1, "Topics", "Introduction to anatomy",
            "The language of anatomy: levels of organization, anatomical position, planes, directions, regions, body cavities and membranes.",
            ul(item("<strong>Monday, Jan 18:</strong> No class. Martin Luther King Jr. Day."),
               item("<strong>Wednesday, Jan 20:</strong> First day. Walkthrough: Introduction to anatomy. Lab: the microscope."))),
        row(2, "Due", "Nothing is due", "",
            ul(item("<strong>Wednesday is mandatory.</strong> I make the teams in class. If you miss it, you will be dropped to make room for students on the waitlist."),
               item("<strong>Due next Monday, Jan 25:</strong> the Intro to Anatomy packet, the Cell packet, and brain dump sheets 1 to 14. You can start them now."))),
        row(3, "Exams", "No exams this week", "",
            ul(item("Coming up: TBL 1 on Monday, Jan 25. Practical Exam I on Monday, Feb 8. Midterm Exam I on Wednesday, Feb 10."))),
        row(4, "When and where", "Class times", "", times(shell)),
    ])))
    # 2 Before Monday
    pages.append(("Week 1 · 2. Before Monday", page(course, wk, 2, "Before|Monday",
        "No class this Monday.", [
        row(1, "Before Monday", "Nothing is due", "Monday, Jan 18 is a holiday, so there is nothing to prepare.",
            ul(item("Next step: Wednesday, Jan 20 is the first day of class."))),
    ])))
    # 3 Monday
    pages.append(("Week 1 · 3. Monday, Jan 18: No class", page(course, wk, 3, "Monday|Jan 18",
        "Monday, Jan 18", [
        row(1, "Monday", "No class", "Martin Luther King Jr. Day. No classes.",
            ul(item("There is no lecture and no lab today."))),
    ])))
    # 4 Before Wednesday
    pages.append(("Week 1 · 4. Before Wednesday", page(course, wk, 4, "Before|Wednesday",
        "Before the first class on Wednesday, Jan 20.", [
        row(1, "Before Wednesday", "Nothing is due", "",
            ul(item("<strong>Come to class.</strong> The first day is mandatory. I make the teams in class. If you miss it, you will be dropped to make room for students on the waitlist."))),
    ])))
    # 5 Wednesday
    pages.append(("Week 1 · 5. Wednesday, Jan 20: Walkthrough and lab", page(course, wk, 5, "Wednesday|Jan 20",
        "Start at <strong>1</strong>. Work your way down.", [
        row(1, "In class", "Walkthrough", "We work through it together. Draw on your note sheets as we go.",
            ul(link("Open the Introduction walkthrough", W + "walk-l01-introduction.html", "The slides we work through in class"),
               SHEETS_PDF, NOTES_PDF)),
        row(2, "In lab", "The microscope", "Introduction to the course, the language of anatomy and the microscope.",
            ul(LAB_PACKET, STRUCT)),
        row(3, "After today", "What you can do", "The numbers match your Competency Packet.",
            comps([(1, "Levels of structural organization"), (2, "Anatomical position"),
                   (3, "Anatomical planes and sections (also in lab)"), (4, "Directional terms"),
                   (5, "Regional terms (also in lab)"), (6, "Body cavities (also in lab)"),
                   (7, "Serous membranes (also in lab)"), (8, "Mediastinum (also in lab)"),
                   (9, "Peritoneal relationships"), (10, "Abdominopelvic regions and quadrants (also in lab)")])),
    ])))
    # 6 More practice
    pages.append(("Week 1 · 6. More practice (optional)", page(course, wk, 6, "More|practice",
        "Optional. Pick what helps you. Nothing here is graded.", [
        row(1, "Study", "Study guide", "Unit 1 study guide, Part 1: foundations and body cavities.",
            ul(link("Unit 1 study guide, Part 1", GUIDE + "#part1", "Read Chapter 1 first"))),
        row(2, "Review", "Walkthrough on your own", "Open the walkthrough again and turn on Practice to hide the names.",
            ul(link("Introduction walkthrough", W + "walk-l01-introduction.html", "Practice: hide the names"))),
        row(3, "Play", "Games and quizzing", "", ul(WORDDX, LOOPS, MASTERY)),
    ])))
    return wk, pages


def week2(course, shell):
    wk = {"n": 2, "module": "Week 2 · Unit 1 · Cells and tissues",
          "slugs": ["week-2-1-this-week", "week-2-2-before-monday", "week-2-3-monday",
                    "week-2-4-before-wednesday", "week-2-5-wednesday", "week-2-6-more-practice"]}
    pages = []
    pages.append(("Week 2 · 1. This week", page(course, wk, 1, "This|week",
        "Jan 25 to 27. Here is everything for the week in one place.", [
        stats([("Class days", "Jan 25 and 27", "Monday and Wednesday"),
               ("Due", "3 packets", "Plus brain dump sheets"),
               ("Quizzes", "TBL 1, Lab quiz 1", "Monday and Wednesday"),
               ("Next exam", "Feb 8", "Practical Exam I")]),
        row(1, "Topics", "Cells and tissues", "The cell, then epithelial and connective tissue.",
            ul(item("<strong>Monday, Jan 25:</strong> TBL 1: Cell structure. Lab: histology, epithelium and connective tissue."),
               item("<strong>Wednesday, Jan 27:</strong> Walkthrough: Epithelial and connective tissue. Lab: histology, connective tissue."))),
        row(2, "Due", "What is due", "",
            ul(item("<strong>Before Monday:</strong> Intro to Anatomy packet, Cell packet, brain dump sheets 1 to 14."),
               item("<strong>Before Wednesday:</strong> Tissues packet, brain dump sheets 15 to 18 and 21."))),
        row(3, "Exams", "Quizzes this week", "",
            ul(item("<strong>Monday:</strong> TBL 1, individual quiz (iRAT) and team quiz (tRAT)."),
               item("<strong>Wednesday:</strong> Lab quiz 1."),
               item("Coming up: Practical Exam I on Monday, Feb 8. Midterm Exam I (Chapters 1, 2, 4, 5 and 6) on Wednesday, Feb 10."))),
        row(4, "College date", "Refund deadline", "",
            ul(item("Friday, Jan 29 is the last day to drop with a refund."))),
        row(5, "When and where", "Class times", "", times(shell)),
    ])))
    pages.append(("Week 2 · 2. Before Monday", page(course, wk, 2, "Before|Monday",
        "Due before class on Monday, Jan 25. Start at <strong>1</strong>. Work your way down.", [
        row(1, "Watch and fill in", "Packets", "Fill in each packet while you watch its lecture video. Read Chapters 1 and 2 in your textbook.",
            ul(link("Introduction lecture video", SP + "week1-concept-videos.html", "Foundations: the language of anatomy"),
               link("Cell lecture video", SP + "cell-concept-videos.html", "The Cell: full lecture"),
               link("Intro to Anatomy packet", W + "walk-l01-introduction-packet.html", "Goes with the Introduction lecture video"),
               link("Cell packet", W + "walk-l02-cell-packet.html", "Goes with the Cell lecture video"),
               link("Cell walkthrough", W + "walk-l02-cell.html", "The pictures the Cell packet uses"))),
        row(2, "Draw it from memory", "Brain dump sheets 1 to 14", "Draw each one with your notes closed, then check it.",
            ul(link("Brain dump sheets 1 to 14", BRAIN, "Module 1 note sheets"))),
    ])))
    pages.append(("Week 2 · 3. Monday, Jan 25: TBL 1 and lab", page(course, wk, 3, "Monday|Jan 25",
        "Start at <strong>1</strong>. Work your way down.", [
        row(1, "In class", "TBL 1: Cell structure", "Individual quiz (iRAT), then team quiz (tRAT), then the application activity.",
            ul(item("<strong>Be on time.</strong> If you arrive after the TBL starts, you get no credit for it, including the team score. You still work with your team."),
               item("<strong>Phones</strong> go on top of your backpack at the front of the room."),
               item("<strong>Team boost:</strong> you need at least 70% on the iRAT to get the team boost."))),
        row(2, "In lab", "Histology", "Epithelium and connective tissue.",
            ul(LAB_PACKET, STRUCT)),
        row(3, "After today", "What you can do", "The numbers match your Competency Packet.",
            comps([(11, "Generalized cell regions"), (12, "Plasma membrane structure"),
                   (13, "Nucleus structure"), (14, "Organelle identification"),
                   (16, "Epithelial tissue identification (lab)"), (17, "Cell junctions (lab)")])),
    ])))
    pages.append(("Week 2 · 4. Before Wednesday", page(course, wk, 4, "Before|Wednesday",
        "Due before class on Wednesday, Jan 27. Start at <strong>1</strong>. Work your way down.", [
        row(1, "Watch and fill in", "Tissues packet", "Fill in the packet while you watch the lecture video. Read Chapter 4 in your textbook.",
            ul(todo("Confirm the Tissues packet is due Wednesday, Jan 27."),
               link("Tissues lecture video", SP + "tissues-concept-videos.html", "Tissues and histology: full lecture"),
               link("Tissues packet", W + "walk-l03-tissues-packet.html", "Goes with the Tissues lecture video"))),
        row(2, "Draw it from memory", "Brain dump sheets 15 to 18 and 21", "Draw each one with your notes closed, then check it.",
            ul(link("Brain dump sheets 15 to 18 and 21", BRAIN, "Module 1 note sheets"))),
    ])))
    pages.append(("Week 2 · 5. Wednesday, Jan 27: Walkthrough and lab", page(course, wk, 5, "Wednesday|Jan 27",
        "Start at <strong>1</strong>. Work your way down.", [
        row(1, "In class", "Walkthrough", "Epithelial tissues and connective tissue. We work through it together.",
            ul(link("Open the Tissues walkthrough", W + "walk-l03-tissues.html", "The slides we work through in class"),
               SHEETS_PDF, NOTES_PDF)),
        row(2, "In lab", "Histology", "Connective tissue. <strong>Lab quiz 1 is today.</strong>",
            ul(LAB_PACKET, STRUCT)),
        row(3, "After today", "What you can do", "The numbers match your Competency Packet.",
            comps([(15, "Embryonic germ layers"), (16, "Epithelial tissue identification"),
                   (17, "Cell junctions"), (18, "Connective tissue identification"),
                   (21, "Body membranes"), (26, "Cartilage types and structure (lab)")])),
    ])))
    pages.append(("Week 2 · 6. More practice (optional)", page(course, wk, 6, "More|practice",
        "Optional. Pick what helps you. Nothing here is graded.", [
        row(1, "Study", "Study guide", "Unit 1 study guide, Parts 2 and 3: the cell and tissues.",
            ul(link("Unit 1 study guide, Part 2: The cell", GUIDE + "#part2", "Read Chapter 2 first"),
               link("Unit 1 study guide, Part 3: Tissues", GUIDE + "#part3", "Read Chapter 4 first"))),
        row(2, "Review", "Walkthroughs on your own", "Turn on Practice to hide the names and test yourself.",
            ul(link("Cell walkthrough", W + "walk-l02-cell.html", "Practice: hide the names"),
               link("Tissues walkthrough", W + "walk-l03-tissues.html", "Practice: hide the names"))),
        row(3, "Play", "Games and quizzing", "", ul(WORDDX, LOOPS, MASTERY)),
    ])))
    return wk, pages


def main():
    os.makedirs(os.path.join(OUT, "preview"), exist_ok=True)
    data = {}
    for course, shell in SHELLS.items():
        weeks = []
        for fn in (week1, week2):
            wk, pages = fn(course, shell)
            items = []
            for slug, (title, body) in zip(wk["slugs"], pages):
                assert "\u2014" not in body and "\u2014" not in title, "em dash"
                assert "KEY" not in body and "answers" not in body, "answer key link"
                items.append({"slug": slug, "title": title, "body": body})
                if course == "1398057":
                    with open(os.path.join(OUT, "preview", slug + ".html"), "w") as f:
                        f.write(f"<!doctype html><html lang=en><meta charset=utf-8><title>{esc(title)}</title>"
                                f"<body style='font-family: Lato, Arial, sans-serif; margin: 32px;'>"
                                f"<h1 style='font-size:28px;color:{INK}'>{esc(title)}</h1>{body}</body></html>")
            weeks.append({"module": wk["module"], "items": items})
        data[course] = weeks
    with open(os.path.join(OUT, "weekly-pages.json"), "w") as f:
        json.dump(data, f)
    print("ok", sum(len(w["items"]) for w in data["1398057"]), "pages per shell")


if __name__ == "__main__":
    main()
