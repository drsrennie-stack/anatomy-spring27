"""One Canvas page for what students keep all semester: printable study guides,
the lab structure list and the five lab packets. Run: python3 canvas/build_keep_page.py"""
import json, os, html
HERE = os.path.dirname(os.path.abspath(__file__))
# competency-list.html and study-questions.html are on PR 12: flip once it merges.
PR12_LIVE = False
SP = "https://drsrennie-stack.github.io/anatomy-spring27/"
INK, OX, GRAY, LINE, GOLD = "#1b1b1d", "#8b3a2e", "#4a4a4f", "#D4D4D8", "#C9A14A"
esc = html.escape

def row(name, hint, href, pdf=None, pdf_label="Print (PDF)"):
    pr = (f'<br><a href="{pdf}" target="_blank" rel="noopener" aria-label="{esc(pdf_label)}: {esc(name)}, opens in a new tab" '
          f'style="color: {OX}; font-size: 14px;">{esc(pdf_label)}</a>') if pdf else ""
    return (f'<li style="list-style: none; margin: 0; padding: 14px 0; border-bottom: 1px solid {LINE};">'
            f'<a href="{href}" target="_blank" rel="noopener" style="color: {INK}; font-weight: bold; font-size: 16px;">{esc(name)}</a>'
            f'<br><span style="color: {GRAY}; font-size: 14px;">{esc(hint)}</span>{pr}</li>')


def todo(text):
    return (f'<li style="list-style: none; margin: 10px 0; padding: 10px 12px; border: 1px dashed {GOLD}; font-size: 15px; color: {INK};">'
            f'<strong>[TO CONFIRM]</strong> {esc(text)}</li>')

def sec(title, sub, items):
    return (f'<section style="border-top: 1px solid {LINE}; padding: 24px 0 8px;">'
            f'<h2 style="margin: 0 0 6px; font-size: 22px; font-weight: 800; color: {INK};">{esc(title)}</h2>'
            f'<p style="margin: 0 0 8px; color: {INK}; font-size: 15px;">{sub}</p>'
            f'<ul style="margin: 0; padding: 0; list-style: none;">{"".join(items)}</ul></section>')

body = (
    f'<div style="max-width: 900px;">'
    f'<p style="margin: 0 0 6px; font-size: 12px; font-weight: bold; letter-spacing: 2px; text-transform: uppercase; color: {OX};">Keep all semester</p>'
    f'<p style="margin: 0 0 8px; font-size: 40px; line-height: 1.1; font-weight: 800; color: {INK};">Print and keep '
    f'<span style="font-weight: 300; color: {OX};">all semester</span></p>'
    f'<p style="margin: 0 0 18px; font-size: 18px; color: {INK};">You use these every week, all semester.</p>'
    f'<div style="border: 1px solid {INK}; padding: 14px 16px; margin: 0 0 18px; font-size: 16px; color: {INK}; line-height: 1.6;">'
    f'<strong>Items marked "Printed for you":</strong> I give you the first printed copy in class. Keep it in your binder and bring it to class. '
    f'<strong>If you lose it, or you miss the class when it is handed out, print it yourself</strong> from the links on this page. '
    f'Everything else is here if you want a paper copy.</div>'
    + sec("Lab packet", "You get one printed lab packet on the first day, Wed Jan 20. It covers all five practicals and lists every structure you need to name, sorted by practical. Bring it to every class. If you lose it, print it again here.", [
        row("Lab packet, all five practicals", "Printed for you on the first day, Wed Jan 20. 61 pages.", SP + "lab-packets/semester-lab-packet.html", SP + "lab-packets/BIO004-Lab-Packet-All-Semester.pdf")] +
        [row(f"Jump to Practical {r}", "The part of the lab packet for this practical", SP + f"lab-packets/semester-lab-packet.html#p{r}") for r in ["I", "II", "III", "IV", "V"]])
    + sec("Module 1 packets", "Fill these in at home as you watch each walkthrough. The numbers match. Lost one? Open the blank PDF and print it.", [
        row("Intro to Anatomy packet", "Printed for you. 20 pages. Due Mon Jan 25.", SP + "walkthroughs/walk-l01-introduction-packet.html", SP + "walkthroughs/walk-l01-introduction-packet.pdf"),
        row("Cell packet", "Printed for you. 13 pages. Due Mon Jan 25.", SP + "walkthroughs/walk-l02-cell-packet.html", SP + "walkthroughs/walk-l02-cell-packet.pdf"),
        row("Tissues packet", "Printed for you. 24 pages.", SP + "walkthroughs/walk-l03-tissues-packet.html", SP + "walkthroughs/walk-l03-tissues-packet.pdf"),
        row("Muscle and nervous tissue packet", "Printed for you. 5 pages.", SP + "walkthroughs/walk-l04-muscle-nervous-packet.html", SP + "walkthroughs/walk-l04-muscle-nervous-packet.pdf"),
        row("Skin packet", "Printed for you. 21 pages.", SP + "walkthroughs/walk-l05-integumentary-packet.html", SP + "walkthroughs/walk-l05-integumentary-packet.pdf"),
        row("Module 1 brain dump sheets", "Printed for you. 25 pages. Draw these from memory after each packet.", SP + "note-sheets-module-1.html", SP + "packets/BIO004-Unit1-Note-Sheet-Packet.pdf")])
    + sec("Whole course", "Use these all semester to see what each exam covers and to test yourself.", [
        *([row("Competency list", "Printed for you. 13 pages. Everything the exams can ask.", SP + "competency-list.html", SP + "BIO004-Competency-List.pdf"),
           row("Study questions", "Printed for you. 29 pages. Every competency as a question. Answer on your own paper, then try again without looking.", SP + "study-questions.html", SP + "BIO004-Study-Questions.pdf")]
          if PR12_LIVE else [row("Competency list", "Printed for you. Everything the exams can ask.", SP + "bio004-competency-packet.html")]),
        row("Syllabus", "The course rules, grades and schedule.", SP + "syllabus.html")])
    + sec("Lecture notes", "One notes page for each module. Use them as reference while you study. You do not need to print them. Dr. Rennie gives you a printed copy of Module 1 on the first day of class, and of each other module at the start of the module.", [
        row(f"Module {m} lecture notes", ("Printed for you on the first day. 23 pages. " if m == 1 else "Printed for you at the start of the module. ") + t, SP + f"notes/module-{m}.html")
        for m, pp, t in [(1, 0, "Foundations, cell, tissues, skin."), (2, 0, "Bone, joints, muscle, blood, heart."),
                         (3, 75, "Vessels, lymphatic, respiratory, digestive."), (4, 55, "Endocrine, urinary, reproductive."),
                         (5, 101, "Nervous tissue, brain, spinal cord, nerves, autonomic nervous system.")]])
    + sec("Study guides", "One study guide for each module.", [
        row("Module 1 study guide", "41 pages if you want a paper copy", SP + "study-guide-unit-1.html", SP + "study-guide-unit-1.pdf"),
        todo("Study guides for Modules 2 to 5 are not built yet. Add them here when they are.")])
    + f'<p style="margin: 22px 0 0; font-size: 13px; color: {GRAY};">Links open in a new tab.</p></div>')
assert "\u2014" not in body and "answers" not in body and "KEY" not in body
json.dump({"title": "Print and keep all semester", "body": body}, open(os.path.join(HERE, "weekly", "keep-page.json"), "w"))
open(os.path.join(HERE, "weekly", "preview", "keep-page.html"), "w").write("<!doctype html><meta charset=utf-8><body style='font-family:Lato,Arial;margin:32px'>" + body)
print("ok")
