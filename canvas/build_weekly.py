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


def link(text, href, note=""):
    tgt = 'target="_blank" rel="noopener"'
    n = f'<br><span style="color: {GRAY}; font-size: 14px;">{esc(note)}</span>' if note else ""
    return (f'<li style="list-style: none; margin: 0; padding: 10px 0; border-bottom: 1px solid {LINE};">'
            f'<a style="color: {INK}; text-decoration: underline; font-size: 17px;" href="{href}" {tgt}>{esc(text)}</a>{n}</li>')


def item(text, note=""):
    n = f'<br><span style="color: {GRAY}; font-size: 14px;">{esc(note)}</span>' if note else ""
    return (f'<li style="list-style: none; margin: 0; padding: 10px 0; border-bottom: 1px solid {LINE};">'
            f'<span style="color: {INK}; font-size: 17px;">{text}</span>{n}</li>')


def todo(text):
    """Placeholder only Dr. Rennie should see before publishing."""
    return (f'<li style="list-style: none; margin: 8px 0; padding: 10px 12px; border: 1px dashed {GOLD};">'
            f'<span style="color: {INK}; font-size: 15px;"><strong>[TO CONFIRM]</strong> {esc(text)}</span></li>')


def ul(*lis):
    return f'<ul style="margin: 0; padding: 0; list-style: none;">{"".join(lis)}</ul>'


def p(text, size=16, color=INK, mb=10):
    return f'<p style="margin: 0 0 {mb}px; color: {color}; font-size: {size}px; line-height: 1.6;">{text}</p>'


def row(num, label, title, left_text, right):
    lt = p(left_text, mb=0) if left_text else ""
    return (f'<div style="display: flex; flex-wrap: wrap; border-top: 1px solid {LINE}; padding: 26px 0; margin: 0;">'
            f'<div style="flex: 1 1 250px; padding: 0 28px 14px 0;">'
            f'<p style="margin: 0 0 2px; font-size: 13px; color: {OX};">{esc(label)}</p>'
            f'<h2 style="margin: 0 0 8px; font-size: 24px; color: {INK};">'
            f'<span style="color: {OX}; font-size: 34px;">{num}</span> {esc(title)}</h2>{lt}</div>'
            f'<div style="flex: 2 1 340px;">{right}</div></div>')


def comps(nums_names):
    return ul(*[item(f'<strong>{n}.</strong> {esc(t)}') for n, t in nums_names])


def page(course, wk, step, heading, intro, rows):
    """Wrap rows with the week header and the six-step strip."""
    strip = []
    for i, s in enumerate(STEPS, 1):
        label = f"{i} {s}"
        if i == step:
            strip.append(f'<strong style="color: {OX};" aria-current="page">{esc(label)}</strong>')
        else:
            slug = wk["slugs"][i - 1]
            strip.append(f'<a style="color: {GRAY};" href="/courses/{course}/pages/{slug}" target="_top">{esc(label)}</a>')
    nav = (f'<nav aria-label="This week\'s six steps"><p style="margin: 0 0 18px; font-size: 14px; color: {GRAY}; line-height: 1.9;">'
           + ' <span aria-hidden="true">·</span> '.join(strip) + '</p></nav>')
    body = (f'<div style="max-width: 980px;">'
            f'<p style="margin: 0 0 6px; font-size: 14px; color: {OX};">{esc(wk["module"])}</p>'
            + nav + p(intro, size=20, mb=22) + "".join(rows)
            + p("Links to course pages open in a new tab.", size=13, color=GRAY, mb=0)
            + '</div>')
    return body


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
    pages.append(("Week 1 · 1. This week", page(course, wk, 1, "Week 1",
        "Jan 18 to 20. Here is everything for the week in one place.", [
        row("A", "Topics", "Introduction to anatomy",
            "The language of anatomy: levels of organization, anatomical position, planes, directions, regions, body cavities and membranes.",
            ul(item("<strong>Monday, Jan 18:</strong> No class. Martin Luther King Jr. Day."),
               item("<strong>Wednesday, Jan 20:</strong> First day. Walkthrough: Introduction to anatomy. Lab: the microscope."))),
        row("B", "Due", "Nothing is due", "",
            ul(item("<strong>Wednesday is mandatory.</strong> I make the teams in class. If you miss it, you will be dropped to make room for students on the waitlist."),
               item("<strong>Due next Monday, Jan 25:</strong> the Intro to Anatomy packet, the Cell packet, and brain dump sheets 1 to 14. You can start them now."))),
        row("C", "Exams", "No exams this week", "",
            ul(item("Coming up: TBL 1 on Monday, Jan 25. Practical Exam I on Monday, Feb 8. Midterm Exam I on Wednesday, Feb 10."))),
        row("D", "When and where", "Class times", "", times(shell)),
    ])))
    # 2 Before Monday
    pages.append(("Week 1 · 2. Before Monday", page(course, wk, 2, "",
        "No class this Monday.", [
        row(1, "Before Monday", "Nothing is due", "Monday, Jan 18 is a holiday, so there is nothing to prepare.",
            ul(item("Next step: Wednesday, Jan 20 is the first day of class."))),
    ])))
    # 3 Monday
    pages.append(("Week 1 · 3. Monday, Jan 18: No class", page(course, wk, 3, "",
        "Monday, Jan 18", [
        row(1, "Monday", "No class", "Martin Luther King Jr. Day. No classes.",
            ul(item("There is no lecture and no lab today."))),
    ])))
    # 4 Before Wednesday
    pages.append(("Week 1 · 4. Before Wednesday", page(course, wk, 4, "",
        "Before the first class on Wednesday, Jan 20.", [
        row(1, "Before Wednesday", "Nothing is due", "",
            ul(item("<strong>Come to class.</strong> The first day is mandatory. I make the teams in class. If you miss it, you will be dropped to make room for students on the waitlist."))),
    ])))
    # 5 Wednesday
    pages.append(("Week 1 · 5. Wednesday, Jan 20: Walkthrough and lab", page(course, wk, 5, "",
        "Wednesday, Jan 20. Start at <strong>1</strong>. Work your way down.", [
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
    pages.append(("Week 1 · 6. More practice (optional)", page(course, wk, 6, "",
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
    pages.append(("Week 2 · 1. This week", page(course, wk, 1, "Week 2",
        "Jan 25 to 27. Here is everything for the week in one place.", [
        row("A", "Topics", "Cells and tissues", "The cell, then epithelial and connective tissue.",
            ul(item("<strong>Monday, Jan 25:</strong> TBL 1: Cell structure. Lab: histology, epithelium and connective tissue."),
               item("<strong>Wednesday, Jan 27:</strong> Walkthrough: Epithelial and connective tissue. Lab: histology, connective tissue."))),
        row("B", "Due", "What is due", "",
            ul(item("<strong>Before Monday:</strong> Intro to Anatomy packet, Cell packet, brain dump sheets 1 to 14."),
               item("<strong>Before Wednesday:</strong> Tissues packet, brain dump sheets 15 to 18 and 21."))),
        row("C", "Exams", "Quizzes this week", "",
            ul(item("<strong>Monday:</strong> TBL 1, individual quiz (iRAT) and team quiz (tRAT)."),
               item("<strong>Wednesday:</strong> Lab quiz 1."),
               item("Coming up: Practical Exam I on Monday, Feb 8. Midterm Exam I (Chapters 1, 2, 4, 5 and 6) on Wednesday, Feb 10."))),
        row("D", "College date", "Refund deadline", "",
            ul(item("Friday, Jan 29 is the last day to drop with a refund."))),
        row("E", "When and where", "Class times", "", times(shell)),
    ])))
    pages.append(("Week 2 · 2. Before Monday", page(course, wk, 2, "",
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
    pages.append(("Week 2 · 3. Monday, Jan 25: TBL 1 and lab", page(course, wk, 3, "",
        "Monday, Jan 25. Start at <strong>1</strong>. Work your way down.", [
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
    pages.append(("Week 2 · 4. Before Wednesday", page(course, wk, 4, "",
        "Due before class on Wednesday, Jan 27. Start at <strong>1</strong>. Work your way down.", [
        row(1, "Watch and fill in", "Tissues packet", "Fill in the packet while you watch the lecture video. Read Chapter 4 in your textbook.",
            ul(todo("Confirm the Tissues packet is due Wednesday, Jan 27."),
               link("Tissues lecture video", SP + "tissues-concept-videos.html", "Tissues and histology: full lecture"),
               link("Tissues packet", W + "walk-l03-tissues-packet.html", "Goes with the Tissues lecture video"))),
        row(2, "Draw it from memory", "Brain dump sheets 15 to 18 and 21", "Draw each one with your notes closed, then check it.",
            ul(link("Brain dump sheets 15 to 18 and 21", BRAIN, "Module 1 note sheets"))),
    ])))
    pages.append(("Week 2 · 5. Wednesday, Jan 27: Walkthrough and lab", page(course, wk, 5, "",
        "Wednesday, Jan 27. Start at <strong>1</strong>. Work your way down.", [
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
    pages.append(("Week 2 · 6. More practice (optional)", page(course, wk, 6, "",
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
