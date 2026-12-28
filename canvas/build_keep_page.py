"""One Canvas page for what students keep all semester: printable study guides,
the lab structure list and the five lab packets. Run: python3 canvas/build_keep_page.py"""
import json, os, html
HERE = os.path.dirname(os.path.abspath(__file__))
SP = "https://drsrennie-stack.github.io/anatomy-spring27/"
INK, OX, GRAY, LINE, GOLD = "#1b1b1d", "#8b3a2e", "#4a4a4f", "#D4D4D8", "#C9A14A"
esc = html.escape

def row(name, hint, href):
    return (f'<li style="list-style: none; margin: 0; padding: 14px 0; border-bottom: 1px solid {LINE};">'
            f'<a href="{href}" target="_blank" rel="noopener" style="color: {INK}; font-weight: bold; font-size: 16px;">{esc(name)}</a>'
            f'<br><span style="color: {GRAY}; font-size: 14px;">{esc(hint)}</span></li>')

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
    f'<strong>I give you the first printed copy</strong> of each item below, in class. Keep it in your binder and bring it to class. '
    f'<strong>If you lose it, or you miss the class when it is handed out, print it yourself</strong> from the links on this page.</div>'
    + sec("Lab structure list", "Every structure on all five lab practicals, in one list.", [
        row("Lab structure list, all five practicals (PDF)", "16 pages", SP + "lab-packets/BIO004-Lab-Structure-List-All-Practicals.pdf")])
    + sec("Lab packets", "One packet for each practical. You get Practical I on the first day, Wed Jan 20. Bring the current one to every class.", [
        row(f"Lab packet, Practical {r} (PDF)", f"{p} pages", SP + f"lab-packets/BIO004-Practical-{r}-Lab-Packet.pdf")
        for r, p in [("I", 16), ("II", 11), ("III", 18), ("IV", 22), ("V", 40)]] +
        [todo("Do students get a printed copy of each later lab packet (II to V), or only Practical I?")])
    + sec("Study guides", "One study guide for each module.", [
        row("Module 1 study guide (PDF)", "43 pages. Foundations, the cell, tissues, skin and bone, plus three blood competencies.", SP + "study-guide-unit-1.pdf"),
        todo("Study guides for Modules 2 to 5 are not built yet. Add them here when they are.")])
    + sec("Lecture notes packets", "One notes packet for each module. Use them as reference while you study.", [
        row(f"Module {m} lecture notes packet (PDF)", f"{pp} pages. {t}", SP + f"packets/BIO004-Unit{m}-Lecture-Notes-Packet.pdf")
        for m, pp, t in [(1, 24, "Foundations, cell, tissues, skin, bone."), (2, 23, "Joints, muscle, blood, heart."),
                         (3, 70, "Vessels, lymphatic, respiratory, digestive."), (4, 51, "Endocrine, urinary, reproductive."),
                         (5, 92, "Nervous tissue, brain, spinal cord, nerves, autonomic nervous system.")]])
    + f'<p style="margin: 22px 0 0; font-size: 13px; color: {GRAY};">Links open in a new tab.</p></div>')
assert "\u2014" not in body and "answers" not in body and "KEY" not in body
json.dump({"title": "Print and keep all semester", "body": body}, open(os.path.join(HERE, "weekly", "keep-page.json"), "w"))
open(os.path.join(HERE, "weekly", "preview", "keep-page.html"), "w").write("<!doctype html><meta charset=utf-8><body style='font-family:Lato,Arial;margin:32px'>" + body)
print("ok")
