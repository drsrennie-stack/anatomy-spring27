#!/usr/bin/env python3
"""Spring 2027 BIO 004 lecture notes packets in the Fall 2026 Module 4/5 format:
cover with a contents table (section, competencies, page), then the written notes
by competency with worked questions. Minimal type, black and gray ink only.
Units 1 and 2 have no written notes in Fall, so they keep the topic notes (packets.py).
Unit 3 starts with the topic notes for blood vessels, which have no written notes."""
import sys, re, io, json, asyncio, pathlib
sys.path.insert(0, "/home/user/drsrennie-stack/new-build-bio4-solano/tools")
import make_pdf as M
import pikepdf
from weasyprint import HTML
from playwright.async_api import async_playwright

S = "/tmp/claude-0/-home-user/e746e6e4-480e-5c4a-944a-b48af0449800/scratchpad/"
NB = pathlib.Path("/home/user/drsrennie-stack/new-build-bio4-solano")
SITE = NB / "site"
OUT = pathlib.Path("/home/user/anatomy-spring27/packets")
EX = {e["name"]: e for e in json.load(open(S + "days2.json"))["exams"]}

# (kind, source, label) ; kind W = written notes page in site/, T = topic notes PDF already in minimal style
UNITS = {
 3: ("Midterm Exam III", "Vessels · Lymphatic · Respiratory · Digestive", [
     ("T", "BIO004-M3-Vessels-Notes.pdf", "Blood vessels", "66 to 70"),
     ("T", "BIO004-M3-Vessel-Disorders-Notes.pdf", "Vessel disorders", "71"),
     ("W", "bio004-m4-respiratory-lecture-notes.html", None, None),
     ("W", "bio004-m4-lymphatic-lecture-notes.html", None, None),
     ("W", "bio004-m4-gi-part-1-lecture-notes.html", None, None),
     ("W", "bio004-m4-gi-part-2-lecture-notes.html", None, None),
     ("W", "bio004-m4-gi-part-3-lecture-notes.html", None, None),
     ("W", "bio004-m4-blood-flow-lecture-notes.html", None, None)]),
 4: ("Midterm Exam IV", "Endocrine · Urinary · Reproductive", [
     ("W", "bio004-m4-endocrine-lecture-notes.html", None, None),
     ("W", "bio004-m5-urinary-lecture-notes.html", None, None),
     ("W", "bio004-m5-male-reproductive-lecture-notes.html", None, None),
     ("W", "bio004-m5-female-reproductive-lecture-notes.html", None, None),
     ("T", "BIO004-M4-Pregnancy-Notes.pdf", "Pregnancy", "")]),
 5: ("Final Lecture Exam", "Nervous tissue · Brain · Spinal cord · Nerves · ANS", [
     ("W", "bio004-m5-nervous-tissue-lecture-notes.html", None, None),
     ("W", "bio004-m5-meninges-csf-lecture-notes.html", None, None),
     ("W", "bio004-m5-brain-lecture-notes.html", None, None),
     ("W", "bio004-m5-brainstem-lecture-notes.html", None, None),
     ("W", "bio004-m5-cord-pns-cranial-nerves-lecture-notes.html", None, None),
     ("W", "bio004-m5-plexuses-ans-lecture-notes.html", None, None),
     ("W", "bio004-m5-integration-lecture-notes.html", None, None)]),
}

INK = """
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;700&family=Plus+Jakarta+Sans:wght@300;500;600&display=swap');
html,body{background:#fff!important}
body,.notes,.notes *{font-family:'Plus Jakarta Sans',system-ui,sans-serif!important;color:#111!important}
*{box-shadow:none!important;text-shadow:none!important}
.notes *:not(table):not(thead):not(tbody):not(tr):not(th):not(td){background:transparent!important}
th,td{background:#fff!important}
header.top,header.top .wrap{background:#fff!important;border:0!important}
header.top .eyebrow{font-size:7pt!important;font-weight:700!important;letter-spacing:.16em!important;text-transform:uppercase;color:#444!important}
header.top .pkick{display:none!important}
header.top h1{font-family:'Plus Jakarta Sans',sans-serif!important;font-weight:300!important;font-size:24pt!important;letter-spacing:-.02em!important;color:#111!important;margin:2pt 0 6pt!important;padding-bottom:6pt;border-bottom:2pt solid #111}
header.top p{font-weight:300!important;font-size:9.5pt!important}
.notes section>h2{font-family:'Plus Jakarta Sans',sans-serif!important;font-weight:500!important;letter-spacing:-.005em!important;border-top:1pt solid #111;padding-top:4pt}
.notes h3{font-family:'Plus Jakarta Sans',sans-serif!important;font-weight:500!important}
.notes b,.notes strong{font-weight:600!important}
.notes thead th{font-size:6.8pt!important;font-weight:700!important;letter-spacing:.1em;text-transform:uppercase;color:#444!important;border-bottom:.8pt solid #111!important}
.notes th,.notes td{border:0!important;border-bottom:.5pt solid #BBB!important}
.notes table{border:0!important}
.notes .use,.notes .q{border:.6pt solid #555!important;border-radius:0!important}
.notes .figref{color:#444!important}
a{color:#111!important;text-decoration:none!important}
"""

PREP = r"""(args) => {
  const [unit, ink] = args;
  document.querySelectorAll('.skip, script').forEach(n => n.remove());
  // drop the "To print" line: it points at the Fall PDF
  document.querySelectorAll('header.top p').forEach(p => { if (/^\s*To print:/.test(p.textContent)) p.remove(); });
  const e = document.querySelector('header.top .eyebrow');
  if (e) e.textContent = 'BIO 004 · Spring 2027 · Unit ' + unit + ' · Written notes';
  document.querySelectorAll('details').forEach(d => d.open = true);
  const st = document.createElement('style'); st.textContent = ink; document.head.appendChild(st);
}"""

async def render_written(files, unit):
    out = {}
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/opt/pw-browsers/chromium')
        for f in files:
            p = await b.new_page()
            await p.goto('file://' + str(SITE / f))
            await p.wait_for_timeout(1500)
            await p.evaluate(PREP, [unit, INK])
            await p.wait_for_timeout(600)
            title = (await p.evaluate("() => document.querySelector('h1').textContent")).strip()
            comps = await p.evaluate("() => [...document.querySelectorAll('section > h2')].map(h => h.textContent.match(/Competency (\\d+)/)).filter(Boolean).map(m => +m[1])")
            await p.emulate_media(media='print')
            pdf = await p.pdf(format='Letter', print_background=False, prefer_css_page_size=True, tagged=True, outline=True,
                              margin={'top': '0.55in', 'bottom': '0.6in', 'left': '0.5in', 'right': '0.5in'})
            out[f] = (title, comps, pdf)
            await p.close()
        await b.close()
    return out

def rng(c):
    c = sorted(set(c)); out = []; i = 0
    while i < len(c):
        j = i
        while j + 1 < len(c) and c[j + 1] == c[j] + 1: j += 1
        out.append(str(c[i]) if i == j else ("%d, %d" % (c[i], c[j]) if j == i + 1 else "%d to %d" % (c[i], c[j])))
        i = j + 1
    return ", ".join(out)

COVER_CSS = """@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;700&family=Plus+Jakarta+Sans:wght@300;500;600&display=swap');
@page{size:letter;margin:0.7in 0.75in}
body{font-family:'Plus Jakarta Sans',sans-serif;color:#111;font-size:10px;line-height:1.5}
.k{font-size:8px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:#444;margin:0 0 10px}
.mark{width:34px;height:34px;background:#111;border-radius:3px;margin:0.2in 0 16px}
h1{font-family:'Plus Jakarta Sans',sans-serif;font-weight:300;font-size:42px;line-height:1.02;letter-spacing:-.02em;margin:0 0 10px}
.tag{font-size:14px;font-weight:300;margin:0 0 4px}.sub{font-size:10px;color:#555;margin:0}
hr{width:140px;border:0;border-top:3px solid #111;margin:20px 0}
h2{font-size:8px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:#444;margin:0 0 6px}
table{width:100%;border-collapse:collapse;font-size:10px}
th,td{text-align:left;padding:5px 6px 5px 0;border-bottom:.6px solid #BBB;vertical-align:top}
thead th{font-size:7.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#555;border-bottom:1px solid #111}
td.n{text-align:right;width:52px;font-variant-numeric:tabular-nums}td.c{width:110px;color:#444}
.how{border-top:1.5px solid #111;padding-top:8px;margin-top:18px;font-weight:300}
.how p{margin:0 0 5px}"""

def cover(unit, exam, topics, rows, total):
    trs = "".join('<tr><td>%s</td><td class="c">%s</td><td class="n">%s</td></tr>' % r for r in rows)
    h = """<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Unit %d Lecture Notes</title><style>%s</style>

</head><body>
<p class="k">BIO 004 · Human Anatomy · Spring 2027 · Dr. Sharilyn Rennie</p><div class="mark"></div>
<h1>Unit %d<br>Lecture Notes</h1><p class="tag">%s</p>
<p class="sub">One section per competency, each headed with its number and what you should be able to do, with worked exam questions at the end of every topic. %s, %s.</p><hr>
<h2>Contents</h2><table><thead><tr><th>Section</th><th>Competencies</th><th style="text-align:right">Page</th></tr></thead><tbody>%s</tbody></table>
<div class="how"><p>Draw the note sheet for each competency first, from memory, before you read. Then read the matching section here to fill in anything you missed, and use it to review. The competency numbers match your competency packet and your note sheets.</p></div>
</body></html>""" % (unit, COVER_CSS, unit, topics, exam, EX[exam]["nice"], trs)
    return HTML(string=h).write_pdf(pdf_variant="pdf/ua-1")

def footer_overlay(n, unit):
    css = """@page{size:letter;margin:0.5in;@bottom-left{content:"BIO 004 · Spring 2027 · Unit %d lecture notes · Dr. Sharilyn Rennie";font:300 7pt 'Plus Jakarta Sans',sans-serif;color:#555}
@bottom-right{content:"Page " counter(page) " of " counter(pages);font:300 7pt 'Plus Jakarta Sans',sans-serif;color:#555}}""" % unit
    body = "".join('<div style="break-after:page"></div>' for _ in range(n - 1)) + "<div></div>"
    return HTML(string="<html><head><style>%s</style></head><body>%s</body></html>" % (css, body)).write_pdf()

def build(unit):
    exam, topics, parts = UNITS[unit]
    written = asyncio.run(render_written([p[1] for p in parts if p[0] == "W"], unit))
    docs = []
    for kind, src, label, comps in parts:
        if kind == "W":
            t, c, pdf = written[src]; docs.append((t, rng(c), pikepdf.open(io.BytesIO(pdf))))
        else:
            docs.append((label, comps, pikepdf.open(NB / src)))
    # contents: cover may run to 2 pages; render twice to settle page numbers
    cv_pages = 1
    for _ in range(2):
        rows, page = [], cv_pages + 1
        for t, c, d in docs:
            rows.append((t, c, page)); page += len(d.pages)
        cv = cover(unit, exam, topics, rows, page - 1)
        cvp = pikepdf.open(io.BytesIO(cv))
        if len(cvp.pages) == cv_pages: break
        cv_pages = len(cvp.pages)
    out = pikepdf.new()
    out.pages.extend(cvp.pages)
    own = set()  # topic notes pages already carry their own footer
    for (t, c, d), part in zip(docs, parts):
        if part[0] == "T": own.update(range(len(out.pages), len(out.pages) + len(d.pages)))
        out.pages.extend(d.pages)
    ov = pikepdf.open(io.BytesIO(footer_overlay(len(out.pages), unit)))
    for i, pg in enumerate(out.pages):
        if i == 0 or i in own: continue
        pg.add_overlay(ov.pages[i])
    target = OUT / ("BIO004-Unit%d-Lecture-Notes-Packet.pdf" % unit)
    out.save(target)
    M.stamp(target, "BIO 004 Unit %d Lecture Notes · Spring 2027" % unit, "Written notes by competency for Unit %d: %s" % (unit, topics))
    print("Unit", unit, len(out.pages), "pages", M.audit(target))

if __name__ == "__main__":
    for u in [int(a) for a in sys.argv[1:]] or [3, 4, 5]: build(u)
