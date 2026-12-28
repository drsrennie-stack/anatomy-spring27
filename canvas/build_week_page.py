"""One Canvas page per week, laid out like the Learning Guide.

Same order every week:
  strip (due, quizzes, next exam), 1 Before Monday, 2 Monday,
  3 Before Wednesday, 4 Wednesday, then More practice (optional),
  then what you can do and class times.
Canvas strips inline <svg>, so icons are small SVG files in canvas/icons/
served by jsDelivr. Run: python3 canvas/build_week_page.py [commit]
Writes canvas/weekly/week-pages.json and canvas/weekly/preview/week-N-page.html.
"""
import json, os, sys, html

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "weekly")
SP = "https://drsrennie-stack.github.io/anatomy-spring27/"
W = SP + "walkthroughs/"
INK, OX, GRAY, LINE, GOLD = "#1b1b1d", "#8b3a2e", "#4a4a4f", "#D4D4D8", "#C9A14A"
esc = html.escape

SHELLS = {"1398057": {"crn": "10378", "lab": "2:00 to 4:50 pm"},
          "1398060": {"crn": "10379", "lab": "7:00 to 9:50 pm"}}

# ---------- icons (Learning Guide set) ----------
IC = {
    "play": '<circle cx="12" cy="12" r="9"/><path d="M10 8.5v7l5.5-3.5z"/>',
    "doc": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
    "cal": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4M8 14h3"/>',
    "cards": '<rect x="3" y="7" width="13" height="13" rx="2"/><path d="M8 4h11a2 2 0 0 1 2 2v11"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l3 3 5-6"/>',
    "game": '<rect x="3" y="8" width="18" height="10" rx="4"/><path d="M8 11v4M6 13h4M15.5 12h.01M18 14h.01"/>',
    "pen": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13 7l4 4"/>',
    "book": '<path d="M4 5a2 2 0 0 1 2-2h13v15H6a2 2 0 0 0-2 2z"/><path d="M4 20a2 2 0 0 0 2 1h13v-3"/>',
}
IC_COL = {"doc": (OX, "#FFFFFF", OX), "play": (INK, "#FFFFFF", INK), "cal": (GOLD, INK, GOLD),
          "cards": ("#FFFFFF", INK, INK), "check": ("#FFFFFF", INK, INK), "game": ("#FFFFFF", INK, INK),
          "pen": ("#FFFFFF", INK, INK), "book": ("#FFFFFF", INK, INK)}


def write_icons():
    d = os.path.join(HERE, "icons")
    os.makedirs(d, exist_ok=True)
    for k, path in IC.items():
        fill, stroke, ring = IC_COL[k]
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="44" height="44" viewBox="0 0 44 44">'
               f'<circle cx="22" cy="22" r="21.5" fill="#FFFFFF" stroke="{ring}" stroke-width="1"/>'
               f'<circle cx="22" cy="22" r="18" fill="{fill}"/>'
               f'<g transform="translate(11 11) scale(0.9167)" fill="none" stroke="{stroke}" stroke-width="1.9" '
               f'stroke-linecap="round" stroke-linejoin="round">{path}</g></svg>')
        open(os.path.join(d, k + ".svg"), "w").write(svg)


def icon_for(text):
    t = text.lower()
    if "video" in t: return "play"
    if "walkthrough" in t: return "cal"
    if "brain dump" in t: return "pen"
    if "loops" in t: return "cards"
    if "mastery" in t: return "check"
    if "word dx" in t: return "game"
    if "study guide" in t: return "book"
    return "doc"


ICON_BASE = ""  # set in main from the commit


def link(text, href, note="", tag=""):
    k = icon_for(text)
    n = f'<br><span style="color: {GRAY}; font-size: 14px;">{esc(note)}</span>' if note else ""
    t = f' <span style="color: {OX}; font-size: 11px; font-weight: bold; letter-spacing: 1px;">{esc(tag)}</span>' if tag else ""
    return (f'<tr><td style="width: 56px; padding: 12px 0; border-bottom: 1px solid {LINE}; vertical-align: top;">'
            f'<img src="{ICON_BASE}{k}.svg" alt="" width="44" height="44" role="presentation"></td>'
            f'<td style="padding: 12px 0; border-bottom: 1px solid {LINE}; vertical-align: top;">'
            f'<a href="{href}" target="_blank" rel="noopener" style="color: {INK}; font-weight: bold; font-size: 16px;">{esc(text)}</a>{t}{n}</td>'
            f'<td aria-hidden="true" style="width: 28px; padding: 12px 0; border-bottom: 1px solid {LINE}; color: {OX}; text-align: right; vertical-align: top;">&rarr;</td></tr>')


def note(html_text):
    return (f'<tr><td colspan="3" style="padding: 12px 0; border-bottom: 1px solid {LINE}; color: {INK}; font-size: 15px; line-height: 1.6;">'
            f'{html_text}</td></tr>')


def todo(text):
    return (f'<tr><td colspan="3" style="padding: 10px 0;"><div style="border: 1px dashed {GOLD}; padding: 10px 12px; font-size: 15px; color: {INK};">'
            f'<strong>[TO CONFIRM]</strong> {esc(text)}</div></td></tr>')


def rows(*trs):
    return f'<table role="presentation" style="width: 100%; border-collapse: collapse; margin: 0;"><tbody>{"".join(trs)}</tbody></table>'


def eyebrow(text, color=OX, square=None):
    sq = (f'<span aria-hidden="true" style="display: inline-block; width: 9px; height: 9px; background: {square}; margin-right: 8px;"></span>'
          if square else "")
    return (f'<p style="margin: 0 0 6px; font-size: 12px; font-weight: bold; letter-spacing: 2px; text-transform: uppercase; color: {color};">'
            f'{sq}{esc(text)}</p>')


def block(sub_label, square, letter, title, text, right):
    """Middle + right columns of a Learning Guide section."""
    t = f'<p style="margin: 0; color: {GRAY}; font-size: 14px; line-height: 1.5;">{text}</p>' if text else ""
    return (f'<div style="display: flex; flex-wrap: wrap; padding: 0 0 22px; margin: 0 0 22px; border-bottom: 1px solid {LINE};">'
            f'<div style="flex: 1 1 200px; padding: 0 24px 12px 0;">{eyebrow(sub_label, INK, square)}'
            f'<p style="margin: 0 0 6px; font-size: 19px; color: {INK};">'
            f'<span aria-hidden="true" style="display: inline-block; width: 22px; height: 22px; line-height: 22px; border-radius: 50%; '
            f'background: {INK}; color: #FFFFFF; font-size: 12px; text-align: center; margin-right: 8px; vertical-align: 2px;">{letter}</span>'
            f'{esc(title)}</p>{t}</div>'
            f'<div style="flex: 2 1 320px;">{right}</div></div>')


def section(num, label, title, text, blocks):
    return (f'<section style="display: flex; flex-wrap: wrap; border-top: 1px solid {LINE}; padding: 30px 0 4px;">'
            f'<div style="flex: 1 1 250px; display: flex; padding: 0 28px 16px 0;">'
            f'<span aria-hidden="true" style="color: {OX}; font-size: 52px; font-weight: 300; line-height: 0.9; margin-right: 16px;">{num}</span>'
            f'<div>{eyebrow(label)}<h2 style="margin: 0 0 10px; font-size: 24px; font-weight: 800; color: {INK};">'
            f'<span style="position: absolute; left: -9999px;">{num}. </span>{esc(title)}</h2>'
            f'<p style="margin: 0; color: {INK}; font-size: 15px; line-height: 1.6;">{text}</p></div></div>'
            f'<div style="flex: 3 1 520px;">{"".join(blocks)}</div></section>')


def stats(cells):
    out = ''.join(
        f'<div style="flex: 1 1 170px; border-top: 1px solid {LINE}; padding: 14px 16px 0 0; margin: 0 16px 18px 0;">'
        f'{eyebrow(e)}<p style="margin: 0; font-size: 26px; color: {INK};">{esc(big)}</p>'
        f'<p style="margin: 4px 0 0; font-size: 14px; color: {GRAY};">{small}</p></div>' for e, big, small in cells)
    return f'<div style="display: flex; flex-wrap: wrap; margin: 4px 0 18px;">{out}</div>'


def comps_list(groups):
    out = ""
    for head, items in groups:
        out += f'<p style="margin: 14px 0 6px; font-weight: bold; color: {INK};">{esc(head)}</p>'
        out += "".join(f'<p style="margin: 0 0 4px; color: {INK};"><span style="color: {OX}; font-weight: bold; display: inline-block; min-width: 32px;">{n}</span>{esc(t)}</p>'
                       for n, t in items)
    return out


def shell_page(week, unit, accent, intro, strip, secs, comps, shell):
    head = (eyebrow(f"Week {week} · Unit {unit}")
            + f'<p style="margin: 0 0 8px; font-size: 46px; line-height: 1.1; font-weight: 800; color: {INK};">Week {week} '
              f'<span style="font-weight: 300; color: {OX};">{esc(accent)}</span></p>'
            + f'<p style="margin: 0 0 6px; font-size: 20px; color: {INK};">Start at <strong>1</strong>. Work your way down.</p>'
            + f'<p style="margin: 0 0 22px; font-size: 14px; color: {GRAY};">{intro}</p>')
    more = secs.pop()  # last section is More practice
    tail = (f'<div style="border-top: 1px solid {LINE}; padding: 26px 0 0; display: flex; flex-wrap: wrap;">'
            f'<div style="flex: 1 1 320px; padding: 0 28px 16px 0;"><details><summary style="cursor: pointer; font-weight: bold; color: {INK}; font-size: 17px;">'
            f'What you should be able to do this week</summary>'
            f'<p style="margin: 8px 0 0; font-size: 14px; color: {GRAY};">The numbers match your Competency Packet.</p>{comps}</details></div>'
            f'<div style="flex: 1 1 320px;">{eyebrow("When and where")}'
            f'<p style="margin: 0 0 4px; color: {INK};">Lecture: Monday and Wednesday, 5:30 to 6:45 pm, Room 118</p>'
            f'<p style="margin: 0 0 4px; color: {INK};">Lab (section {shell["crn"]}): Monday and Wednesday, {shell["lab"]}, Room 1137</p>'
            f'<p style="margin: 0; color: {INK};">Vacaville Center</p></div></div>')
    return (f'<div style="max-width: 1080px;">{head}{stats(strip)}{"".join(secs)}{more}{tail}'
            f'<p style="margin: 22px 0 0; font-size: 13px; color: {GRAY};">Links open in a new tab.</p></div>')


# ---------- Week 1 ----------
def week1(shell):
    LAB = link("Lab packet, Practical I", SP + "lab-packets/practical-i.html", "You get a printed copy in class on Wed, Jan 20. Bring it to every class after that.")
    STRUCT = link("Structure list (PDF)", SP + "lab-packets/BIO004-Lab-Structure-List-All-Practicals.pdf", "Every structure on all five practicals")
    SHEETS = link("Note sheets, Unit 1 (PDF)", SP + "packets/BIO004-Unit1-Note-Sheet-Packet.pdf", "Draw on these in class")
    NOTES = link("Lecture notes, Unit 1 (PDF)", SP + "packets/BIO004-Unit1-Lecture-Notes-Packet.pdf", "Go with the lecture videos")
    GUIDE = SP + "study-guide-unit-1.html"
    strip = [("Class day", "Wed Jan 20", "Monday is a holiday"),
             ("Due", "Nothing", "Wednesday is mandatory"),
             ("Quizzes", "None", "TBL 1 is next Monday"),
             ("Next exam", "Feb 8", "Practical Exam I")]
    secs = [
        section(1, "Before Monday", "Nothing to prepare", "Monday is a holiday.",
                [block("This week", INK, "a", "Nothing is due", "", rows(
                    note("Monday, Jan 18 is Martin Luther King Jr. Day. There is nothing to prepare.")))]),
        section(2, "Monday, Jan 18", "No class", "Martin Luther King Jr. Day.",
                [block("No class", INK, "a", "Holiday", "", rows(
                    note("There is no lecture and no lab today.")))]),
        section(3, "Before Wednesday", "Come to the first class", "Nothing is due before the first class. No lecture video is required yet.",
                [block("Required", OX, "a", "The first day is mandatory", "", rows(
                    note("<strong>Come to class on Wednesday.</strong> I make the teams in class. If you miss it, you will be dropped to make room for students on the waitlist."))),
                 block("Optional", GOLD, "b", "Get ahead if you want", "You do not need to watch any lecture before Wednesday. You do need the Intro and Cell lectures and packets done before class on Monday, Jan 25. You can start them now.", rows(
                    link("Introduction lecture video", SP + "week1-concept-videos.html", "Foundations: the language of anatomy"),
                    link("Intro to Anatomy packet", W + "walk-l01-introduction-packet.html", "Fill in while you watch"),
                    link("Cell lecture video", SP + "cell-concept-videos.html", "The Cell: full lecture"),
                    link("Cell packet", W + "walk-l02-cell-packet.html", "Fill in while you watch")))]),
        section(4, "Wednesday, Jan 20", "Walkthrough and lab", "<strong>First day of class.</strong>",
                [block("In class", OX, "a", "Walkthrough", "Introduction to anatomy. We work through it together. Draw on your note sheets as we go.", rows(
                    link("Introduction walkthrough", W + "walk-l01-introduction.html", "The slides we work through in class"), SHEETS, NOTES)),
                 block("In lab", INK, "b", "Course intro and microscopes", "Introduction to the course and the microscope, then we start on tissues. The intro concepts in your lab packet you do at home as part of your studying.", rows(LAB, STRUCT))]),
        section("+", "Optional", "More practice", "Nothing here is graded. Pick what helps you.",
                [block("Study", INK, "a", "Study guide and walkthrough", "Turn on Practice to hide the names.", rows(
                    link("Unit 1 study guide, Part 1: Foundations", GUIDE + "#part1", "Read Chapter 1 first"),
                    link("Introduction walkthrough, practice mode", W + "walk-l01-introduction.html"))),
                 block("Quiz yourself", INK, "b", "Tools and games", "", rows(
                    link("Anatomy Loops", SP + "loops.html", "Name the structure before the timer runs out"),
                    link("Mastery OS and Mastery Check", SP + "mastery-os.html", "Tells you what to study next, then checks what you know"),
                    link("Word DX", "https://drsrennie-stack.github.io/wordDX/", "Anatomy word game")))]),
    ]
    comps = comps_list([
        ("Wednesday lecture", [(1, "Levels of structural organization"), (2, "Anatomical position"), (3, "Anatomical planes and sections"),
                               (4, "Directional terms"), (5, "Regional terms"), (6, "Body cavities"), (7, "Serous membranes"),
                               (8, "Mediastinum"), (9, "Peritoneal relationships"), (10, "Abdominopelvic regions and quadrants")]),
        ("Lab packet intro concepts (study these at home)", [(3, "Anatomical planes and sections"), (5, "Regional terms"), (6, "Body cavities"),
                           (7, "Serous membranes"), (8, "Mediastinum"), (10, "Abdominopelvic regions and quadrants")]),
    ])
    intro = "Jan 18 to 20 · Introduction to anatomy"
    return shell_page(1, 1, "Introduction to anatomy", intro, strip, secs, comps, shell)


# ---------- Week 2 ----------
def week2(shell):
    LAB = link("Lab packet, Practical I", SP + "lab-packets/practical-i.html", "Bring the printed copy you got on Jan 20. You need it every class.")
    STRUCT = link("Structure list (PDF)", SP + "lab-packets/BIO004-Lab-Structure-List-All-Practicals.pdf", "Every structure on all five practicals")
    SHEETS = link("Note sheets, Unit 1 (PDF)", SP + "packets/BIO004-Unit1-Note-Sheet-Packet.pdf", "Draw on these in class")
    BRAIN = SP + "BIO004-M1-Note-Sheet-Packet.html"
    GUIDE = SP + "study-guide-unit-1.html"
    strip = [("Due Monday", "Intro + Cell", "Packets and brain dumps 1 to 14"),
             ("Due Wednesday", "Tissues", "Packet and brain dumps 15 to 18, 21"),
             ("Quizzes", "TBL 1, Lab quiz 1", "Monday, then Wednesday"),
             ("Next exam", "Feb 8", "Practical Exam I")]
    secs = [
        section(1, "Before Monday", "Prepare for TBL 1",
                "Required before class on Monday. Watch the Intro and Cell lecture videos and fill in each packet as you watch. Then do the brain dump sheets with your notes closed. If you started in Week 1, finish what is left.",
                [block("Watch and fill in", GOLD, "a", "Intro and Cell", "Read Chapters 1 and 2.", rows(
                    link("Introduction lecture video", SP + "week1-concept-videos.html", "Foundations: the language of anatomy"),
                    link("Intro to Anatomy packet", W + "walk-l01-introduction-packet.html", "Fill in while you watch"),
                    link("Cell lecture video", SP + "cell-concept-videos.html", "The Cell: full lecture"),
                    link("Cell packet", W + "walk-l02-cell-packet.html", "Fill in while you watch"),
                    link("Cell walkthrough", W + "walk-l02-cell.html", "The pictures the Cell packet uses"))),
                 block("Draw it from memory", GOLD, "b", "Brain dump sheets", "", rows(
                    link("Brain dump sheets 1 to 14", BRAIN, "Draw with your notes closed, then check")))]),
        section(2, "Monday, Jan 25", "TBL 1 and lab", "Come on time. The TBL starts right at the start of class.",
                [block("In class", OX, "a", "TBL 1: Cell structure", "Individual quiz, team quiz, then the application.", rows(
                    note("<strong>Be on time.</strong> If you arrive after the TBL starts, you get no credit for it, including the team score. You still work with your team."),
                    note("<strong>Phones</strong> go on top of your backpack at the front of the room."),
                    note("<strong>Team boost:</strong> you need at least 70% on the individual quiz (iRAT) to get the team boost."))),
                 block("In lab", INK, "b", "Histology", "Epithelium and connective tissue.", rows(LAB, STRUCT))]),
        section(3, "Before Wednesday", "Prepare for the Tissues walkthrough",
                "Same routine as Monday: watch, fill in the packet, then brain dump.",
                [block("Watch and fill in", GOLD, "a", "Tissues", "Read Chapter 4.", rows(
                    todo("Confirm the Tissues packet is due Wednesday, Jan 27."),
                    link("Tissues lecture video", SP + "tissues-concept-videos.html", "Tissues and histology: full lecture"),
                    link("Tissues packet", W + "walk-l03-tissues-packet.html", "Fill in while you watch"))),
                 block("Draw it from memory", GOLD, "b", "Brain dump sheets", "", rows(
                    link("Brain dump sheets 15 to 18 and 21", BRAIN, "Draw with your notes closed, then check")))]),
        section(4, "Wednesday, Jan 27", "Walkthrough and lab", "<strong>Lab quiz 1 is today.</strong>",
                [block("In class", OX, "a", "Walkthrough", "Epithelial and connective tissue. We work through it together.", rows(
                    link("Tissues walkthrough", W + "walk-l03-tissues.html", "The slides we work through in class"), SHEETS)),
                 block("In lab", INK, "b", "Histology", "Connective tissue. Lab quiz 1.", rows(LAB, STRUCT))]),
        section("+", "Optional", "More practice", "Nothing here is graded. Pick what helps you.",
                [block("Study", INK, "a", "Study guide and walkthroughs", "Turn on Practice to hide the names.", rows(
                    link("Unit 1 study guide, Part 2: The cell", GUIDE + "#part2"),
                    link("Unit 1 study guide, Part 3: Tissues", GUIDE + "#part3"),
                    link("Cell walkthrough, practice mode", W + "walk-l02-cell.html"),
                    link("Tissues walkthrough, practice mode", W + "walk-l03-tissues.html"))),
                 block("Quiz yourself", INK, "b", "Tools and games", "", rows(
                    link("Anatomy Loops", SP + "loops.html", "Name the structure before the timer runs out"),
                    link("Mastery OS and Mastery Check", SP + "mastery-os.html", "Tells you what to study next, then checks what you know"),
                    link("Word DX", "https://drsrennie-stack.github.io/wordDX/", "Anatomy word game")))]),
    ]
    comps = comps_list([
        ("Monday lecture", [(11, "Generalized cell regions"), (12, "Plasma membrane structure"), (13, "Nucleus structure"), (14, "Organelle identification")]),
        ("Monday lab", [(16, "Epithelial tissue identification"), (17, "Cell junctions")]),
        ("Wednesday lecture", [(15, "Embryonic germ layers"), (16, "Epithelial tissue identification"), (17, "Cell junctions"),
                               (18, "Connective tissue identification"), (21, "Body membranes")]),
        ("Wednesday lab", [(18, "Connective tissue identification"), (26, "Cartilage types and structure")]),
    ])
    intro = "Jan 25 to 27 · Cells and tissues · Friday, Jan 29 is the last day to drop with a refund."
    return shell_page(2, 1, "Cells and tissues", intro, strip, secs, comps, shell)


def main():
    global ICON_BASE
    commit = sys.argv[1] if len(sys.argv) > 1 else "main"
    ICON_BASE = f"https://cdn.jsdelivr.net/gh/drsrennie-stack/anatomy-spring27@{commit}/canvas/icons/" if commit != "canvas" else "ICON:"
    write_icons()
    os.makedirs(os.path.join(OUT, "preview"), exist_ok=True)
    data = {}
    for course, shell in SHELLS.items():
        data[course] = []
        for n, fn, title, module in [(1, week1, "Week 1 · Introduction to anatomy", "Week 1 · Unit 1 · Introduction to anatomy"),
                                     (2, week2, "Week 2 · Cells and tissues", "Week 2 · Unit 1 · Cells and tissues")]:
            body = fn(shell)
            assert "\u2014" not in body and "KEY" not in body and "answers" not in body
            data[course].append({"week": n, "title": title, "module": module, "body": body})
            if course == "1398060":
                open(os.path.join(OUT, "preview", f"week-{n}-page.html"), "w").write(
                    "<!doctype html><html lang=en><meta charset=utf-8><title>Week</title>"
                    "<body style='font-family: Lato, Arial, sans-serif; margin: 32px;'>" + body + "</body></html>")
    json.dump(data, open(os.path.join(OUT, "week-pages.json"), "w"))
    print("ok")


if __name__ == "__main__":
    main()
