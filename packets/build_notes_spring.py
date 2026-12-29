#!/usr/bin/env python3
"""Spring 2027 BIO 004 lecture notes packets, Module 1 to 5, built from the HTML notes pages.

Sources
  T  topic notes pages, root of the Fall site repo (m1-integumentary-notes.html ...)
  C  Spring page in packets/notes-src/ (the anatomy-only cell chapter)
  W  written notes pages, site/ of the Fall site repo (bio004-m4-respiratory-lecture-notes.html ...)
The Fall repo is only read: FALL below must be a clone of drsrennie-stack/new-build-bio4-solano.

Print rules (Dec 28, 2026, her asks)
  - Every heading stays on the same page and column as the chart, table or text it introduces.
  - No doubled lines: only h2 carries a rule, boxes are outlined.
  - Defined terms are bold.
  - Students see Module N, never Unit N. File names keep Unit so links still work.
  - Black and gray ink only. Concept video links and QR codes point to the Spring site.
Run: python3 packets/build_notes_spring.py [module numbers]
"""
import json, sys, re, io, html, pathlib, base64
import pikepdf, qrcode, qrcode.image.svg
from bs4 import BeautifulSoup
from weasyprint import HTML
from playwright.sync_api import sync_playwright

FALL = pathlib.Path("/home/user/drsrennie-stack/new-build-bio4-solano")
SP = pathlib.Path(__file__).resolve().parent.parent          # anatomy-spring27
OUT = SP / "packets"
SPRING_URL = "drsrennie-stack.github.io/anatomy-spring27/"

MODULES = {
 1: ("Foundations · Cell · Tissues · Skin", "Midterm Exam I, Wed Feb 10.",
     [("T", "m1-intro"), ("T", "m1-cavities"), ("C", "m1-cell-anatomy"), ("T", "m1-tissues"), ("T", "m1-integumentary")]),
 2: ("Bone · Joints · Blood · Heart", "Midterm Exam II, Wed Mar 10.",
     [("T", "m2-bone"), ("T", "m2-joints"), ("T", "m3-blood"),
      ("T", "m3-heart"), ("T", "m3-conduction")]),
 # Her call, Dec 28: fascicles and muscle microanatomy are tested on Midterm III (taught Feb 22 and 24)
 3: ("Muscle · Vessels · Lymphatic · Respiratory · Digestive", "Midterm Exam III, Mon Apr 12.",
     [("T", "m3-fascicles"), ("T", "m3-muscle"), ("T", "m3-vessels"), ("T", "m3-vessel-disorders"), ("W", "bio004-m4-respiratory"), ("W", "bio004-m4-lymphatic"),
      ("W", "bio004-m4-gi-part-1"), ("W", "bio004-m4-gi-part-2"), ("W", "bio004-m4-gi-part-3"), ("W", "bio004-m4-blood-flow")]),
 4: ("Endocrine · Urinary · Reproductive", "Midterm Exam IV, Mon May 3.",
     [("W", "bio004-m4-endocrine"), ("W", "bio004-m5-urinary"), ("W", "bio004-m5-male-reproductive"),
      ("W", "bio004-m5-female-reproductive"), ("T", "m4-pregnancy")]),
 5: ("Nervous tissue · Brain · Spinal cord · Nerves · ANS", "Final Lecture Exam, Wed May 26.",
     [("W", "bio004-m5-nervous-tissue"), ("W", "bio004-m5-meninges-csf"), ("W", "bio004-m5-brain"), ("W", "bio004-m5-brainstem"),
      ("W", "bio004-m5-cord-pns-cranial-nerves"), ("W", "bio004-m5-plexuses-ans"), ("W", "bio004-m5-integration")]),
}

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;700'
         '&family=Outfit:wght@200&family=Plus+Jakarta+Sans:wght@300;500&display=swap" rel="stylesheet">')

# Shared print rules. KEEP is what keeps a title with the thing under it.
KEEP = """
h1,h2,h3,h4,h5,.cap,.bl,.ql,caption{break-after:avoid!important;page-break-after:avoid!important}
.keep{break-inside:avoid!important;page-break-inside:avoid!important}
table,figure,.box,.memory,.clin,.use,.q,dl>div{break-inside:avoid;page-break-inside:avoid}
.tw.split,.tw.split table{break-inside:auto}
.wide.clin,.wide.memory{column-span:all;break-inside:avoid}
tr{break-inside:avoid}
.term,dt{font-weight:700!important}
tbody th[scope=row],.notes tbody td:first-child{font-weight:700!important}
b,strong{font-weight:700!important}
.emptycell{color:#4A4A4F}
"""

def page_css(foot):
    f = foot.replace('"', "'")
    return ("@page{size:Letter;margin:.55in .6in .6in;"
            "@bottom-left{content:\"%s\";font:300 7pt 'DM Sans',sans-serif;color:#555}"
            "@bottom-right{content:counter(page) \" / \" counter(pages);font:300 7pt 'DM Sans',sans-serif;color:#555}}" % f)

TOPIC_CSS = """
body{font-family:'DM Sans',sans-serif;font-weight:300;font-size:8.6pt;line-height:1.42;color:#111;margin:0}
.eb{font-size:6.5pt;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#444;margin:0}
h1{font-family:'Plus Jakarta Sans';font-weight:300;font-size:24pt;letter-spacing:-.02em;margin:2pt 0 4pt;padding-bottom:4pt;border-bottom:2pt solid #111}
.cols{columns:2;column-gap:22pt}
.cols>:last-child,.cols>:last-child>:last-child{margin-bottom:0!important}  /* or a full last page spills onto a blank one */
h2{font-family:'Plus Jakarta Sans';font-weight:500;font-size:12.5pt;border-top:1pt solid #111;padding-top:4pt;margin:12pt 0 4pt}
h3{font-family:'Plus Jakarta Sans';font-weight:500;font-size:9.5pt;margin:8pt 0 2pt}
h4{font-family:'Plus Jakarta Sans';font-weight:500;font-size:8.8pt;margin:6pt 0 2pt}
p{margin:0 0 5pt}ul,ol{margin:0 0 6pt;padding-left:13pt}li{margin:0 0 2pt}
.sub{font-family:'Plus Jakarta Sans';font-weight:500;font-size:10pt;margin:6pt 0 3pt}
.bl,.ql,.cap,caption{font-family:'Plus Jakarta Sans';font-weight:500;font-size:8pt;margin:4pt 0 2pt;text-align:left;caption-side:top}
table{width:100%;border-collapse:collapse;margin:3pt 0 8pt;font-size:7.8pt}
th,td{text-align:left;vertical-align:top;padding:3pt;border-bottom:.5pt solid #bbb}
thead th{font-size:6pt;letter-spacing:.12em;text-transform:uppercase;border-bottom:1pt solid #111;padding:2pt 3pt;font-weight:700}
tbody td:first-child{font-weight:700}
tbody th{font-weight:700;font-size:7pt;letter-spacing:.04em;text-transform:uppercase}
.box,.memory,.clin{border:.6pt solid #111;padding:5pt 7pt;margin:6pt 0 8pt}
.ml,.cl{font-weight:700;font-size:6.5pt;letter-spacing:.14em;text-transform:uppercase;display:block;margin-bottom:2pt}
.box .k{font-weight:700;font-size:6.5pt;letter-spacing:.14em;text-transform:uppercase;display:block;margin-bottom:2pt}
.qr{display:flex;gap:8pt;align-items:center;margin:4pt 0 8pt}
.qr img{width:52pt;height:52pt}
.qr p{margin:0}.qr .t{font-family:'Plus Jakarta Sans';font-weight:500;font-size:10pt}
.qr .u{font-size:7.4pt;color:#444;word-break:break-all}
.wide{column-span:all}
figure{margin:6pt 0 8pt}figure.sh{column-span:all}figure.sh svg{display:block;width:100%;height:auto;max-height:2.3in}
figcaption{font-size:7.4pt;color:#444;margin-top:2pt}
a{color:#111;text-decoration:none}
"""

def qr_img(url):
    img = qrcode.make("https://" + url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1)
    b = io.BytesIO(); img.save(b)
    return "data:image/svg+xml;base64," + base64.b64encode(b.getvalue()).decode()

def spring_url(href):
    name = href.rstrip("/").split("/")[-1]
    return SPRING_URL + name if (SP / name).exists() else href.replace("https://", "")

def keep_groups(soup, root):
    """Wrap each heading with the block after it, and with a short lead line plus the block after that,
    so a title never sits alone at the bottom of a column."""
    blocks = ("table", "div", "ol", "ul", "dl", "figure", "p", "section")
    for h in list(root.find_all(["h2", "h3", "h4"])):
        grp = [h]
        nxt = h.find_next_sibling()
        while nxt is not None and nxt.name in ("p",) and len(nxt.get_text(strip=True)) < 170 and nxt.find_next_sibling() is not None \
                and nxt.find_next_sibling().name in ("table", "div", "ol", "ul", "dl", "figure", "h3", "h4"):
            grp.append(nxt); nxt = nxt.find_next_sibling()
        if nxt is not None and nxt.name in ("h3", "h4"):   # h2 then h3: keep both with the h3's content
            grp.append(nxt); nxt = nxt.find_next_sibling()
        if nxt is not None and nxt.name in blocks:
            grp.append(nxt)
        if len(grp) < 2: continue
        w = soup.new_tag("div", attrs={"class": "keep"})
        h.insert_before(w)
        for g in grp: w.append(g.extract())

def topic_chapter(kind, name, mod):
    src = (SP / "packets/notes-src" / (name + ".html")) if kind == "C" else (FALL / (name + "-notes.html"))
    if kind == "T" and (SP / "packets/notes-src" / (name + "-notes.html")).exists():
        src = SP / "packets/notes-src" / (name + "-notes.html")   # Spring edit of a Fall page
    soup = BeautifulSoup(src.read_text(), "lxml")
    if kind == "C":
        h1 = soup.h1.get_text(strip=True).rstrip(".")
        body = soup.select_one(".cols")
        lead = [e for e in soup.select("p.eb")]
        topic = lead[1].get_text(strip=True).split("·")[1].strip() if len(lead) > 1 else h1
        content = body.decode_contents()
        cid = "cell"
    else:
        main = soup.select_one("main#topic")
        h1 = re.sub(r"\s+", " ", main.h1.get_text()).strip().rstrip(".")
        ey = main.select_one(".sec-eyebrow"); topic = re.sub(r"^Module \d+\s*", "", ey.get_text(strip=True)) if ey else h1
        for sel in [".topichead", ".comps", ".totop", "button", "script", "nav", ".noprint"]:
            for e in main.select(sel): e.decompose()
        for e in main.select(".chap-sub"):
            e["class"] = "sub"
            t = re.sub(r"^\s*Block \d+\s*·\s*Module \d+:\s*", "", e.get_text())
            e.string = t.strip()
        for e in main.select(".intro-line"): e["class"] = ""
        # QR and link to the Spring concept videos
        for q in main.select(".qrsolo"):
            a = q.select_one(".qurl a"); h2 = q.select_one("h2")
            url = spring_url(a["href"]) if a else ""
            new = BeautifulSoup('<div class="keep"><h2>%s</h2><div class="qr"><img alt="QR code for the %s" src="%s"><div><p class="ql">Watch after you read this chapter</p><p class="u">%s</p></div></div></div>'
                                % (html.escape(h2.get_text(strip=True)), html.escape(h2.get_text(strip=True)), qr_img(url), html.escape(url)), "lxml").div
            q.replace_with(new)
        # Fall references in running text
        for t in main.find_all(string=re.compile(r"new-build-bio4-solano")):
            t.replace_with(t.replace("drsrennie-stack.github.io/new-build-bio4-solano/", SPRING_URL).replace("https://", ""))
        for d in main.select(".tw"):
            tb = d.find("table")
            if tb:
                ncol = max((len(r.find_all(["th", "td"])) for r in tb.find_all("tr")), default=0)
                if ncol >= 4 or "split" in d.get("class", []): d["class"] = d.get("class", []) + ["wide"]
            d.unwrap() if "split" not in d.get("class", []) and "wide" not in d.get("class", []) else None
        # clinical boxes and long key-point boxes run across the whole page, in one piece (her ask, Dec 28)
        for bx in main.select(".clin, .memory"):
            if "clin" in bx.get("class", []) or len(bx.get_text()) > 260:
                bx["class"] = bx.get("class", []) + ["wide"]
        # an empty table cell gets no tag in the PDF, which breaks the table structure: give it hidden text
        for c in main.find_all(["th", "td"]):
            if not c.get_text(strip=True) and not c.find(["img", "svg"]):
                sp = soup.new_tag("span", attrs={"class": "emptycell"}); sp.string = "Feature" if c.name == "th" else "none"
                c.append(sp)
        keep_groups(soup, main)
        # a wide table spans both columns: pull its heading into the same span
        for w in main.select(".wide"):
            par = w.parent
            if par is not None and "keep" in (par.get("class") or []):
                par["class"] = par["class"] + ["wide"]; w["class"] = [c for c in w["class"] if c != "wide"]
        content = main.decode_contents()
        cid = name
    foot = "BIO 004 · Module %d notes · %s." % (mod, h1)
    doc = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>%s</title>%s<style>%s%s%s</style></head><body>'
           '<p class="eb">BIO 004 Human Anatomy · Module %d notes · Dr. Sharilyn Rennie</p><h1>%s.</h1>'
           '<p class="eb">Module %d · %s</p><div class="cols">%s</div></body></html>'
           % (html.escape(h1), FONTS, page_css(foot), TOPIC_CSS, KEEP, mod, html.escape(h1), mod, html.escape(topic), content))
    if kind == "C":
        doc = doc.replace("<div class=\"cols\">", "<div class=\"cols\">", 1)
    return h1, doc

W_JS = r"""(args) => {
  const [mod, css] = args;
  document.querySelectorAll('.skip, script, header.top .pkick').forEach(n => n.remove());
  document.querySelectorAll('header.top p').forEach(p => { if (/^\s*To print:/.test(p.textContent)) p.remove(); });
  const e = document.querySelector('header.top .eyebrow');
  if (e) e.textContent = 'BIO 004 · Spring 2027 · Module ' + mod + ' · Written notes';
  document.querySelectorAll('header.top p').forEach(p => { p.innerHTML = p.innerHTML.replace(/Module \d+ competencies/, 'Competencies'); });
  // "In your course notes" points at a Fall packet page: drop it
  document.querySelectorAll('p.figref').forEach(p => { if (/In your course notes/.test(p.textContent)) p.remove(); });
  document.querySelectorAll('details').forEach(d => d.open = true);
  // Fall packet names in running text
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let t; (t = tw.nextNode());) t.nodeValue = t.nodeValue.replace(/the Module \d+ lab packet/g, 'your lab packet').replace(/your Module \d+ structure list/g, 'your structure list');
  // bold the term in "Term: definition" list items and paragraphs
  document.querySelectorAll('.notes li, .notes p').forEach(el => {
    const n = el.firstChild;
    if (!n || n.nodeType !== 3) return;
    const m = /^(\s*)([A-Z][^:.;()]{1,45}?)(\s*\([^)]{1,40}\))?:\s/.exec(n.nodeValue);
    if (!m || m[2].split(/\s+/).length > 6 || /\s(is|are|was|were|has|have|do|does|can|will)\s/.test(' ' + m[2] + ' ')) return;
    const b = document.createElement('b'); b.textContent = m[2] + (m[3] || '');
    n.nodeValue = ': ' + n.nodeValue.slice(m[0].length);
    el.insertBefore(b, n);
  });
  // keep each heading with what follows it
  document.querySelectorAll('.notes h2, .notes h3, .notes h4').forEach(h => {
    const grp = [h]; let n = h.nextElementSibling;
    while (n && n.tagName === 'P' && (n.textContent.length < 90 || n.classList.contains('figref')) && n.nextElementSibling) { grp.push(n); n = n.nextElementSibling; }
    if (n && /^H[34]$/.test(n.tagName)) { grp.push(n); n = n.nextElementSibling; }
    if (n && !/^H[1-4]$/.test(n.tagName)) grp.push(n);
    if (grp.length < 2) return;
    if (h.tagName === 'H2' && h.parentNode.tagName === 'SECTION' && getComputedStyle(h).columnSpan === 'all') {
      // a spanning section title: span its short lead lines with it, so it cannot sit alone at a page bottom
      const g2 = [h]; let m2 = h.nextElementSibling;
      while (m2 && m2.tagName === 'P' && (m2.classList.contains('figref') || /^You should be able to/.test(m2.textContent) || m2.textContent.length < 200)) { g2.push(m2); m2 = m2.nextElementSibling; if (g2.length > 4) break; }
      if (m2 && m2.classList && m2.classList.contains('q')) {
        // worked questions: title, lead line and the first question stay together in the first column
        g2.push(m2); h.style.columnSpan = 'none';
        const w3 = document.createElement('div'); w3.className = 'keep';
        h.parentNode.insertBefore(w3, h); g2.forEach(g => w3.appendChild(g));
        return;
      }
      if (g2.length < 2 && m2) g2.push(m2);
      if (g2.length < 2) return;
      const w2 = document.createElement('div'); w2.className = 'keep'; w2.style.columnSpan = 'all';
      h.parentNode.insertBefore(w2, h); g2.forEach(g => w2.appendChild(g));
      return;
    }
    const w = document.createElement('div'); w.className = 'keep';
    const last = grp[grp.length - 1];
    if (last.classList && (last.classList.contains('tbl') || last.classList.contains('fl') || getComputedStyle(last).columnSpan === 'all')) w.style.columnSpan = 'all';
    h.parentNode.insertBefore(w, h); grp.forEach(g => w.appendChild(g));
  });
  const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
}"""

INK = """
html,body{background:#fff!important}
body,.notes,.notes *{font-family:'Plus Jakarta Sans',system-ui,sans-serif!important;color:#111!important}
*{box-shadow:none!important;text-shadow:none!important}
.notes *:not(table):not(thead):not(tbody):not(tr):not(th):not(td){background:transparent!important}
th,td{background:#fff!important}
header.top,header.top .wrap{background:#fff!important;border:0!important}
header.top .eyebrow{font-size:7pt!important;font-weight:700!important;letter-spacing:.16em!important;text-transform:uppercase;color:#444!important}
header.top h1{font-family:'Plus Jakarta Sans',sans-serif!important;font-weight:300!important;font-size:24pt!important;letter-spacing:-.02em!important;color:#111!important;margin:2pt 0 6pt!important;padding-bottom:6pt;border-bottom:2pt solid #111}
header.top p{font-weight:300!important;font-size:9.5pt!important}
.notes section{border:0!important}
.notes section>h2,.notes .keep>h2:first-child{font-family:'Plus Jakarta Sans',sans-serif!important;font-weight:500!important;letter-spacing:-.005em!important;border:0!important;border-top:1pt solid #111!important;padding-top:4pt}
.notes h3,.notes h4{font-family:'Plus Jakarta Sans',sans-serif!important;font-weight:500!important;border:0!important}
.notes hr{display:none!important}
.notes thead th{font-size:6.8pt!important;font-weight:700!important;letter-spacing:.1em;text-transform:uppercase;color:#444!important;border-bottom:.8pt solid #111!important}
.notes th,.notes td{border:0!important;border-bottom:.5pt solid #BBB!important}
.notes table{border:0!important}
.notes .use,.notes .q{border:.6pt solid #555!important;border-radius:0!important}
.notes .figref{color:#444!important}
a{color:#111!important;text-decoration:none!important}
"""

# ---------- accessible web copy of every chapter (her rule, Dec 28: students get an accessible
# web page; the PDF is only for printing). Same content as the printed packet.
WEB_DIR = SP / "notes"
SCREEN_CSS = """
@media screen{
 html,body{background:#fff!important}
 body{margin:0!important;padding:0!important;color:#1B1B1D!important}
 #lsw-main{padding:0 20px 60px;max-width:46rem;margin:0 auto;font-size:17px;line-height:1.6}
 #lsw-main *{columns:auto!important;column-count:auto!important;column-span:none!important;max-width:100%;text-shadow:none!important}
 #lsw-main,#lsw-main *:not(h1,h2,h3,h4,h5,h1 *,h2 *,h3 *,h4 *,.ls-acc,svg,svg *){font-family:"Plain Digits","Atkinson Hyperlegible",Verdana,system-ui,sans-serif!important;color:#1B1B1D}
 #lsw-main p,#lsw-main li,#lsw-main dd,#lsw-main dt,#lsw-main td,#lsw-main th,#lsw-main .sub,#lsw-main .bl,#lsw-main .ql,#lsw-main .u,#lsw-main caption,#lsw-main figcaption,#lsw-main label{font-size:1rem!important;line-height:1.6!important;font-weight:400}
 #lsw-main b,#lsw-main strong,#lsw-main .term,#lsw-main th[scope=row],#lsw-main tbody td:first-child,#lsw-main caption,#lsw-main .bl{font-weight:700!important}
 #lsw-main thead th{font-size:.82rem!important;letter-spacing:.05em!important;text-transform:uppercase;font-weight:700!important}
 #lsw-main tbody th[scope=row]{text-transform:none!important;letter-spacing:0!important;font-size:.95rem!important}
 #lsw-main h1,#lsw-main h2,#lsw-main h3,#lsw-main h4,#lsw-main h5,#lsw-main h1 *,#lsw-main h2 *,#lsw-main h3 *,#lsw-main h4 *{font-family:"Plain Digits","Plus Jakarta Sans",system-ui,sans-serif!important;color:#1B1B1D!important;line-height:1.25!important;letter-spacing:-.015em!important;text-transform:none!important}
 #lsw-main h1{font-weight:800!important;font-size:2.1rem!important;letter-spacing:-.03em!important;border:0!important;margin:.3rem 0 .6rem!important}
 #lsw-main h2{font-weight:700!important;font-size:1.45rem!important;margin:2.2rem 0 .6rem!important;padding-top:.9rem!important;border-top:1px solid #D9D9DC!important;border-bottom:0!important}
 #lsw-main h3{font-weight:700!important;font-size:1.18rem!important;margin:1.6rem 0 .4rem!important}
 #lsw-main h4{font-weight:700!important;font-size:1.02rem!important}
 #lsw-main .eb,#lsw-main .eyebrow{font-size:.8rem!important;letter-spacing:.14em!important;text-transform:uppercase;color:#6F2D23!important;font-weight:700!important}
 #lsw-main table{width:100%!important;border-collapse:collapse!important;margin:.4rem 0 1.2rem!important;display:table!important}
 #lsw-main th,#lsw-main td{padding:.45rem .5rem!important;vertical-align:top!important;border:0!important;border-bottom:1px solid #D9D9DC!important;text-align:left!important;background:#fff!important}
 #lsw-main thead th{border-bottom:2px solid #1B1B1D!important}
 #lsw-main caption{text-align:left!important;caption-side:top!important;padding:.3rem 0!important}
 #lsw-main .clin,#lsw-main .memory,#lsw-main .box,#lsw-main .use,#lsw-main .q{border:1px solid #1B1B1D!important;padding:.8rem 1rem!important;margin:1rem 0!important;background:#fff!important}
 #lsw-main figure svg,#lsw-main figure img{max-width:100%!important;height:auto!important;max-height:none!important}
 #lsw-main .qr{display:flex;gap:14px;align-items:center}
 #lsw-main .qr img{width:110px!important;height:110px!important}
 #lsw-main a{color:#8B3A2E!important;text-decoration:underline}
 #lsw-main header,#lsw-main header *{background:#fff!important}
}
a:focus-visible,button:focus-visible{outline:3px solid #8B3A2E!important;outline-offset:3px!important}
.lsw-skip{position:absolute;left:-9999px;top:0;background:#1B1B1D;color:#fff!important;padding:10px 14px;z-index:99}
.lsw-skip:focus{left:10px}
.lsw-bar{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;justify-content:space-between;max-width:46rem;margin:0 auto;padding:14px 20px;border-bottom:1px solid #D9D9DC}
.lsw-bar a{font:700 15px/1.3 "Plain Digits","Atkinson Hyperlegible",Verdana,sans-serif;color:#1B1B1D!important;text-decoration:none}
.lsw-bar a.pdf{border:1px solid #8B3A2E;color:#8B3A2E!important;padding:8px 12px}
.lsw-bar a:hover{text-decoration:underline}
#ls-calm-bar{display:flex;justify-content:flex-end;padding:6px 14px 0}
#ls-calm{min-height:40px;padding:6px 12px;background:#fff;color:#1B1B1D;border:1px solid #1B1B1D;font:700 14px/1.2 "Plain Digits","Atkinson Hyperlegible",Verdana,sans-serif;cursor:pointer}
#ls-calm[aria-pressed="true"]{background:#8B3A2E;border-color:#8B3A2E;color:#fff}
html.ls-calm *{animation:none!important;transition:none!important}
html.ls-calm body p,html.ls-calm body li,html.ls-calm body td{line-height:1.9!important;letter-spacing:.012em!important;word-spacing:.08em!important}
@media print{.lsw-skip,.lsw-bar,#ls-calm-bar{display:none!important}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
"""
CALM = ('<div id="ls-calm-bar"><button type="button" id="ls-calm" aria-pressed="false">Calm mode: Off</button></div>'
        '<script>(function(){var b=document.getElementById("ls-calm"),h=document.documentElement;try{if(localStorage.getItem("ls-calm")==="1")h.classList.add("ls-calm")}catch(e){}'
        'function set(on){h.classList.toggle("ls-calm",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent="Calm mode: "+(on?"On":"Off");try{localStorage.setItem("ls-calm",on?"1":"0")}catch(e){}}'
        'set(h.classList.contains("ls-calm"));b.addEventListener("click",function(){set(!h.classList.contains("ls-calm"))});})();</script>')
HEIGHT = ('<script>/* iframe height sender for Canvas and Kajabi embeds */(function(){var ID="bio004-notes-%s";'
          'function send(){var h=Math.max(document.body.scrollHeight,document.documentElement.scrollHeight);try{window.parent.postMessage({id:ID,type:"resize",height:h},"*")}catch(e){}}'
          'window.addEventListener("load",send);window.addEventListener("resize",send);if("ResizeObserver" in window)new ResizeObserver(send).observe(document.body);send();})();</script>')
WFONTS = ('<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Outfit:wght@200&'
          'family=Plus+Jakarta+Sans:wght@400;700;800&display=swap" rel="stylesheet">')
DIGITS = ''.join('@font-face{font-family:"Plain Digits";font-weight:%s;size-adjust:94%%;unicode-range:U+30-39;src:url(../fonts/plain-digits-%s.ttf) format("truetype")}'
                 % (w, f) for w, f in (('100 499', '400'), ('500 599', '700'), ('600 900', '800')))

def web_page(mod, name, title, h, page):
    soup = BeautifulSoup(h, "lxml")
    soup.html["lang"] = "en"
    for sc in soup.find_all("script"): sc.decompose()
    for st in soup.select('link[href$="fonts-jakarta.css"]'): st.decompose()
    t = re.sub(r"\s+", " ", title).strip().rstrip(".")
    if soup.title: soup.title.string = "%s · Module %d notes · BIO 004 Human Anatomy" % (t, mod)
    head = soup.head
    head.append(BeautifulSoup('<meta name="viewport" content="width=device-width, initial-scale=1">' + WFONTS
                              + '<style id="lsw">' + DIGITS + SCREEN_CSS + '</style>', "lxml").head.extract())
    # links: same-folder names point at the Spring site when the page exists there, otherwise the Fall site
    base = "https://drsrennie-stack.github.io/new-build-bio4-solano/" + ("site/" if name.startswith("bio004-") else "")
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if href.startswith(("http", "#", "mailto:", "data:")): 
            if href.startswith("http") and "drsrennie-stack.github.io/anatomy-spring27" not in href:
                a["target"] = "_blank"; a["rel"] = "noopener"
            else:
                a["target"] = "_top"
            continue
        f = href.split("#")[0]
        a["href"] = ("../" + href) if (SP / f).exists() else base + href
        a["target"] = "_top" if (SP / f).exists() else "_blank"
        if a["target"] == "_blank": a["rel"] = "noopener"
    body = soup.body
    main = soup.new_tag("main", id="lsw-main")
    for c in list(body.contents): main.append(c.extract())
    for m in main.find_all("main"): m.name = "div"
    pdf = "../packets/chapters/%s.pdf" % name   # tagged chapter PDF; the merged packet is print-only
    top = BeautifulSoup('<a class="lsw-skip" href="#lsw-main">Skip to the notes</a>' + CALM +
                        '<nav class="lsw-bar" aria-label="Course"><a href="../learning-guide.html" target="_top">BIO 004 Human Anatomy · Learning Guide</a>'
                        '<a class="pdf" href="%s" target="_top">Print (PDF)</a></nav>' % pdf, "lxml").body
    for c in list(top.contents): body.append(c.extract())
    body.append(main)
    body.append(BeautifulSoup(HEIGHT % name, "lxml").head.extract() if False else BeautifulSoup(HEIGHT % name, "html.parser"))
    # one h1 per page
    h1s = main.find_all("h1")
    for x in h1s[1:]: x.name = "h2"
    WEB_DIR.mkdir(exist_ok=True)
    (WEB_DIR / (name + ".html")).write_text("<!DOCTYPE html>\n" + str(soup.html))

def module_index(mod, sub, exam, starts):
    """notes/module-N.html: the chapters of one module, each an accessible web page, plus the print PDF."""
    li = "".join('<li><a href="%s.html" target="_top">%s</a> <span aria-hidden="true">·</span> <a href="../packets/chapters/%s.pdf" target="_top" aria-label="Print %s (PDF)">Print (PDF)</a></li>'
                 % (nm, html.escape(t), nm, html.escape(t)) for nm, (t, pg) in starts.items())
    doc = ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
           '<title>Module %d lecture notes · BIO 004 Human Anatomy</title>%s<style>%s%s'
           '#lsw-main ol{padding-left:1.4rem}#lsw-main ol li{margin:.5rem 0;font-size:1.1rem!important}</style></head><body>'
           '<a class="lsw-skip" href="#lsw-main">Skip to the notes</a>%s'
           '<nav class="lsw-bar" aria-label="Course"><a href="../learning-guide.html" target="_top">BIO 004 Human Anatomy · Learning Guide</a>'
           '</nav>'
           '<main id="lsw-main"><p class="eb">BIO 004 Human Anatomy · Spring 2027 · Dr. Sharilyn Rennie</p>'
           '<h1>Module %d <span class="ls-acc">lecture notes</span></h1><p>%s. %s</p>'
           '<h2>Chapters</h2><ol>%s</ol>'
           '<p><strong>You do not need to print these notes.</strong> Dr. Rennie gives you a printed copy %s.</p>'
           '<p>Each chapter opens as a web page that works with a screen reader and with Calm mode. Each Print (PDF) link is the same chapter, set up for printing.</p>'
           '</main>%s</body></html>') % (mod, WFONTS, DIGITS, SCREEN_CSS + "#lsw-main h1 .ls-acc{font-family:Outfit,system-ui,sans-serif!important;font-weight:200!important;color:#8B3A2E!important}",
                                         CALM, mod, html.escape(sub.replace(" · ", ", ")), html.escape(exam), li, "on the first day of class" if mod == 1 else "at the start of the module", HEIGHT % ("module-%d" % mod))
    WEB_DIR.mkdir(exist_ok=True)
    (WEB_DIR / ("module-%d.html" % mod)).write_text(doc)

def save_chapter(mod, name, title, pdf):
    """One tagged PDF per chapter (Chrome tags headings, tables, lists, figures).
    The merged module packet loses its tags in the merge, so these are the
    accessible copies the video pages link to."""
    d = OUT / "chapters"; d.mkdir(exist_ok=True)
    c = pikepdf.open(io.BytesIO(pdf))
    c.Root.Lang = pikepdf.String("en-US")
    c.Root.ViewerPreferences = pikepdf.Dictionary(DisplayDocTitle=True)
    c.Root.MarkInfo = pikepdf.Dictionary(Marked=True)
    with c.open_metadata() as m:
        m["dc:title"] = "%s · BIO 004 Module %d notes" % (title.rstrip("."), mod)
        m["dc:creator"] = ["Dr. Sharilyn Rennie"]
    c.save(d / ("%s.pdf" % name))
    # PDF/UA finishing (decoration as artifacts, list bodies, figure groups, PDF/UA label): tools/print_pdf.py
    sys.path.insert(0, str(SP / "tools"))
    import print_pdf
    print_pdf.finish(str(d / ("%s.pdf" % name)), "%s · BIO 004 Module %d notes" % (title.rstrip("."), mod), None)
    sys.path.insert(0, str(OUT)); import pdf_footer_artifacts
    pdf_footer_artifacts.mark_footers(str(d / ("%s.pdf" % name)))

def build(mod, pw):
    sub, exam, chaps = MODULES[mod]
    b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium")
    parts, rows, webs = [], [], []
    for kind, name in chaps:
        p = b.new_page()
        if kind == "W":
            p.goto("file://" + str(FALL / "site" / (name + "-lecture-notes.html")))
            p.wait_for_timeout(1500)
            title = p.evaluate("() => document.querySelector('h1').textContent.trim()")
            foot = "BIO 004 · Spring 2027 · Module %d lecture notes · Dr. Sharilyn Rennie" % mod
            p.evaluate(W_JS, [mod, INK + KEEP + page_css(foot)])
            comps = p.evaluate("() => [...document.querySelectorAll('section h2')].map(h => h.textContent.match(/^Competency (\\d+)/)).filter(Boolean).map(m => +m[1])")
        else:
            title, doc = topic_chapter(kind, name, mod)
            tmp = OUT / "notes-src" / ("_build-%s.html" % name)
            tmp.write_text(doc)
            p.goto("file://" + str(tmp)); p.wait_for_timeout(1200)
            tmp.unlink()
            comps = []
        webs.append((name, title, p.content()))
        p.emulate_media(media="print")
        pdf = p.pdf(prefer_css_page_size=True, print_background=False, tagged=True, outline=True)
        p.close()
        save_chapter(mod, name, title, pdf)
        parts.append(pdf); rows.append((title.rstrip("."), comps, len(pikepdf.open(io.BytesIO(pdf)).pages), name))
    b.close()
    # cover
    page, trs = 2, []
    starts = {}
    for t, c, n, nm in rows:
        trs.append((t, rng(c), str(page))); starts[nm] = (t, page); page += n
    cov = cover(mod, sub, exam, trs)
    out = pikepdf.new()
    for x in [cov] + parts: out.pages.extend(pikepdf.open(io.BytesIO(x)).pages)
    with out.open_metadata() as m:
        m["dc:title"] = "BIO 004 Module %d Lecture Notes · Spring 2027" % mod
        m["dc:description"] = "Lecture notes for Module %d: %s" % (mod, sub)
    out.Root.ViewerPreferences = pikepdf.Dictionary(DisplayDocTitle=True)
    with out.open_outline() as ol:   # bookmarks, one per chapter
        for nm, (t, pg) in starts.items():
            ol.root.append(pikepdf.OutlineItem(t, pg - 1))
    # chapter start pages, read by the video pages' Notes buttons (#page=N)
    cj = OUT / "notes-chapters.json"
    allc = json.loads(cj.read_text()) if cj.exists() else {}
    for nm, (t, pg) in starts.items(): allc[nm] = {"module": mod, "page": pg, "title": t}
    cj.write_text(json.dumps(allc, indent=1, sort_keys=True))
    for name, title, h in webs:
        web_page(mod, name, title, h, starts[name][1])
    module_index(mod, sub, exam, starts)
    target = OUT / ("BIO004-Unit%d-Lecture-Notes-Packet.pdf" % mod)
    out.save(target)
    print("Module", mod, len(out.pages), "pages")

def rng(c):
    c = sorted(set(c)); out = []; i = 0
    while i < len(c):
        j = i
        while j + 1 < len(c) and c[j + 1] == c[j] + 1: j += 1
        out.append(str(c[i]) if i == j else ("%d, %d" % (c[i], c[j]) if j == i + 1 else "%d to %d" % (c[i], c[j])))
        i = j + 1
    return ", ".join(out)

FOOT = ("These notes are for reference. Your pre-work is the <b>packet</b> and the <b>lecture video</b>, then your "
        "<b>brain dump note sheets</b>. Use these notes to fill in anything you missed and to review. The competency "
        "numbers match your competency packet and your note sheets.")
COVER_CSS = """@page{size:Letter;margin:.9in .8in .7in;@bottom-left{content:"Solano Community College · Spring 2027";font:7pt 'DM Sans';color:#555}@bottom-right{content:"Dr. Sharilyn Rennie";font:7pt 'DM Sans';color:#555}}
body{font-family:'DM Sans',sans-serif;font-weight:300;color:#111;font-size:9pt}
.eb{font-size:7pt;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:#444;margin:0 0 10pt}
h1{font-family:'Plus Jakarta Sans';font-weight:300;font-size:40pt;line-height:1.02;letter-spacing:-.025em;margin:0 0 10pt}
h1 .a{font-family:'Outfit';font-weight:200}
.sub{font-family:'Plus Jakarta Sans';font-weight:500;font-size:13pt;margin:0 0 4pt}
.meta{font-size:8.5pt;color:#444;margin:0 0 18pt}
.rule{width:110pt;border-top:2pt solid #111;margin:0 0 18pt}
table{width:100%;border-collapse:collapse;font-size:8.5pt}
th{font-size:6.5pt;font-weight:700;letter-spacing:.14em;text-transform:uppercase;text-align:left;border-bottom:1pt solid #111;padding:3pt 0}
td{border-bottom:.5pt solid #bbb;padding:5pt 0;font-weight:400}
td+td,th+th{text-align:right;padding-left:12pt;white-space:nowrap}
.foot{border-top:.6pt solid #888;margin-top:16pt;padding-top:8pt;font-size:8.5pt;line-height:1.45}
b{font-weight:700}"""

def cover(mod, sub, exam, rows):
    any_c = any(r[1] for r in rows)
    hd = ["Section", "Competencies", "Page"] if any_c else ["Section", "Page"]
    body = "".join("<tr>" + "".join("<td>%s</td>" % html.escape(x) for x in ((r[0], r[1], r[2]) if any_c else (r[0], r[2]))) + "</tr>" for r in rows)
    h = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Module %d Lecture Notes</title>%s<style>%s</style></head><body>'
         '<p class="eb">BIO 004 · Human Anatomy · Spring 2027 · Module %d</p><h1>Module %d<br><span class="a">Lecture Notes</span></h1>'
         '<p class="sub">%s</p><p class="meta">Every notes page for this module, in the order we teach it. %s</p><div class="rule"></div>'
         '<table><tr>%s</tr>%s</table><p class="foot">%s</p></body></html>'
         % (mod, FONTS, COVER_CSS, mod, mod, html.escape(sub), exam, "".join("<th>%s</th>" % x for x in hd), body, FOOT))
    return HTML(string=h).write_pdf(pdf_variant="pdf/ua-1")

# Lab reference chapters: Fall notes pages copied to Spring as web pages plus a tagged PDF.
# They are not part of the printed module packets. Spring module numbers.
EXTRA = {2: ["m2-skull", "m2-spine", "m2-upper-limb", "m2-lower-limb", "m3-arm-muscles", "m3-back-thorax"],
         3: ["m3-limb-vessels"]}

def build_extra(pw):
    b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium")
    for mod, names in EXTRA.items():
        for name in names:
            title, doc = topic_chapter("T", name, mod)
            tmp = OUT / "notes-src" / ("_build-%s.html" % name); tmp.write_text(doc)
            p = b.new_page(); p.goto("file://" + str(tmp)); p.wait_for_timeout(1200); tmp.unlink()
            h = p.content(); p.emulate_media(media="print")
            pdf = p.pdf(prefer_css_page_size=True, print_background=False, tagged=True, outline=True); p.close()
            save_chapter(mod, name, title, pdf)
            web_page(mod, name, title, h, 1)
            print("extra", name, len(pikepdf.open(io.BytesIO(pdf)).pages), "pages")
    b.close()

if __name__ == "__main__":
    if sys.argv[1:] == ["extra"]:
        with sync_playwright() as pw: build_extra(pw)
        sys.exit()
    want = [int(a) for a in sys.argv[1:]] or sorted(MODULES)
    with sync_playwright() as pw:
        for m in want: build(m, pw)
