#!/usr/bin/env python3
"""BIO 004 Spring 2027 Unit Study Guide builder.

Everything in the guide is copied from material Dr. Rennie already wrote; nothing is generated:
  competencies .......... bio004-solano-competencies-master.csv
  drawing prompts ....... BIO004-M#-Note-Sheet-Packet.html (Part A), matched by competency name
  organize the reading .. m#-*-worksheet.html, Panel 1 chunks
  questions ............. m#-*-worksheet.html, Panel 3 (worked example and question sets)
  charts to complete .... the tables in her notes pages (new-build-bio4-solano/*-notes.html),
                          header row and first column kept, every other cell left blank
  organelle chart ....... the numbered structures on the Module 1 cell model slide
Output: study-guide-unit-1.html (web) and study-guide-unit-1.pdf (print, with the Unit 1 note
sheets placed after each part).

Run from the repo root:  python3 tools/build_study_guide.py
Needs: beautifulsoup4, lxml, playwright with Chrome, pikepdf, and a clone of
new-build-bio4-solano beside this repo (for the notes tables)."""
import csv, re, html, json, sys, asyncio, pathlib
from bs4 import BeautifulSoup
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from study_guide_plain import FORMAT, ORGANIZE, SET_TITLES, PROMPT_FIX
import study_guide_key_u1 as KEY

ROOT = pathlib.Path(__file__).resolve().parent.parent
FALL = ROOT.parent / 'new-build-bio4-solano'
FALL_URL = 'https://drsrennie-stack.github.io/new-build-bio4-solano/'

UNIT = 1
EXAM, EXAM_DATE = 'Midterm Exam I', 'Wed Feb 10'
PRAC, PRAC_DATE = 'Practical Exam I', 'Mon Feb 8'
TOPICS = 'Foundations, the cell, tissues, and skin, plus three blood competencies that are on Practical Exam I'

# part, title, competencies, class days, chapter, worksheet, notes page, charts [(notes file, table index)]
PARTS = [
 (1, 'Foundations and body cavities', range(1, 11), 'Wed Jan 20', 'Chapter 1', 'm1-intro-worksheet.html', 'm1-intro-notes.html',
     [('m1-intro-notes.html', 'Planes and what each one divides the body into'), ('m1-intro-notes.html', 'Paired directional terms'), ('m1-cavities-notes.html', 'The three named serous membrane pairs'), ('m1-cavities-notes.html', 'The four quadrants and their key organs')]),
 (2, 'The cell', range(11, 15), 'Mon Jan 25', 'Chapter 2', 'm1-cell-worksheet.html', 'm1-cell-notes.html',
     [('m1-cell-notes.html', 'Membrane components'), ('m1-cell-notes.html', 'Structures of the nucleus'), ('ORGANELLES', 0), ('m1-cell-notes.html', 'Three cytoskeletal components')]),
 (3, 'Tissues', range(15, 22), 'Wed Jan 27 and Mon Feb 1', 'Chapter 4', 'm1-tissues-worksheet.html', 'm1-tissues-notes.html',
     [('m1-tissues-notes.html', 'Junction, protein, location, function'), ('m1-tissues-notes.html', 'Epithelial types, function, and location'), ('m1-tissues-notes.html', 'Collagen, reticular, and elastic fibers'), ('m1-tissues-notes.html', 'Survey of the remaining tissue types'), ('m1-tissues-notes.html', 'The three muscle tissue types')]),
 (4, 'The skin', range(22, 26), 'Wed Feb 3', 'Chapter 5', 'm1-integumentary-worksheet.html', 'm1-integumentary-notes.html',
     [('m1-integumentary-notes.html', 'Cells of the epidermis'), ('m1-integumentary-notes.html', 'The two principal layers of the dermis'), ('m1-integumentary-notes.html', 'The five glands compared'), ('m1-integumentary-notes.html', 'Structural differences')]),
 # Part 5 (cartilage and bone) moved to Module 2, her call Dec 28: bone is on Midterm II.
 (6, 'Blood, for Practical I', [81, 82, 83], 'Lab on Mon Feb 1, lecture on Mon Mar 1', 'Chapter 18', 'm3-vessels-blood-worksheet.html', 'm1-tissues-notes.html',
     [('LAB:The formed elements, part 1: what it is', 0), ('LAB:Where the cells come from', 0)]),
]
# Part 6 is on Practical Exam I but its lecture test is Midterm Exam II, so it borrows only the blood
# pieces of the Module 3 vessels and blood worksheet (picked by hand) and the Practical I lab packet charts.
ONLY = {6: {'chunks': ['Blood, composition', 'The five leukocytes'],
            'questions': [(0, 4), (1, 3), (2, 2)], 'worked': False,
            'note': 'These three are on Practical Exam I in lab. You are tested on them in lecture later, on Midterm Exam II.'}}
SHEETS = {6: f'BIO004-Unit2-Note-Sheet-Packet.pdf'}

def T(e): return re.sub(r'\s+', ' ', e.get_text(' ')).strip() if e else ''
def E(t): return html.escape(t, quote=True)

# ---------- sources ----------
ROWS = {int(r['Number']): r for r in csv.DictReader(open(ROOT / 'bio004-solano-competencies-master.csv', encoding='utf-8'))}

def prompts():
    out = {}
    byname = {r['Competency'].strip().lower(): n for n, r in ROWS.items()}
    for f in ('BIO004-M1-Note-Sheet-Packet.html', 'BIO004-M2-Note-Sheet-Packet.html', 'BIO004-M3-Note-Sheet-Packet.html'):
        soup = BeautifulSoup(open(ROOT / f, encoding='utf-8').read(), 'lxml')
        for a in soup.select('#prompts article.comp'):
            name = T(a.find('h4')).replace(T(a.find('h4').select_one('.vh')), '').strip()
            n = byname.get(name.lower())
            if not n or n in out: continue
            opts = []
            for o in a.select('.opt'):
                vh = o.select_one('.vh')
                if vh: vh.decompose()
                ps = o.find_all('p')
                form = T(o.select_one('.form'))
                main = [T(p) for p in ps if not set(p.get('class') or []) & {'k', 'form', 'push'}]
                then = T(o.select_one('.push')).replace('Then:', '').strip()
                opts.append({'form': form, 'text': ' '.join(main), 'then': then})
            out[n] = opts
    return out

def worksheet(f):
    soup = BeautifulSoup(open(ROOT / f, encoding='utf-8').read(), 'lxml')
    p1, p3 = soup.select('section.panel')[0], soup.select('section.panel')[2]
    chunks = [{'shape': T(li.select_one('.vb-shape')), 'title': T(li.find('h3')),
               'text': T(li.find('p', class_=lambda c: c != 'vb-shape'))} for li in p1.select('li.vbrief')]
    w = p3.select_one('.worked')
    worked = [str(p) for p in w.find_all('p') if 'wl' not in (p.get('class') or [])]
    sets = []
    for h in p3.select('.panel-body > h3'):
        ol = h.find_next_sibling('ol')
        items = []
        for li in ol.find_all('li', recursive=False):
            for s in li.select('span.blank'): s.replace_with(BeautifulSoup('<span class="blank"><span class="sr">blank</span></span>', 'lxml').span)
            for s in li.select('span.rule'): s.decompose()
            items.append(li.decode_contents().strip())
        t0 = T(h).split('·', 1)[-1].strip()
        if t0 not in SET_TITLES: sys.exit(f'No plain title for question set: {t0}')
        sets.append({'title': SET_TITLES[t0], 'items': items})
    return chunks, worked, sets

def notes_path(src):
    """The Spring copy of a notes page when there is one (it carries the Spring additions), else the Fall page."""
    return ROOT / src if (ROOT / src).exists() else FALL / src

def table_by_caption(soup, cap):
    hits = [t for t in soup.find_all('table') if t.find('caption') and T(t.find('caption')) == cap]
    if len(hits) != 1: sys.exit(f'Expected one table captioned {cap!r}, found {len(hits)}')
    return hits[0]

def chart_full(src, idx):
    """The same chart with every cell filled, straight from the notes table (or the instructor deck)."""
    if src == 'ORGANELLES':
        soup = BeautifulSoup(open(ROOT / 'BIO004-M1-Slides-Cell.html', encoding='utf-8').read(), 'lxml')
        art = [a for a in soup.select('article.slide') if a.get('aria-label') == 'The cell model'][0]
        rows = []
        for b in art.select('.box'):
            name = re.sub(r'^\d+\s*', '', T(b.find('b')))
            txt = T(b)
            m = re.search(r'Job:\s*(.*?)(?:\s+(?:Where it is rich|Next stop|Two processes|Look|Special|Clinical|Do not confuse|Variations|In the pathway|Rule|Pores|Inside|Structure|Model|Carries):|$)', txt)
            if not m:
                m = re.search(r'What:\s*(.*?)(?:\s+(?:Structure|Model|Carries|Pores|Inside|Job):|$)', txt)
            rows.append([name, m.group(1).strip() if m else ''])
        return {'title': 'The structures on the cell model', 'head': ['Structure', 'What it does'], 'rows': rows}
    if src.startswith('LAB:'):
        soup = BeautifulSoup(open(ROOT / 'lab-packets' / 'practical-i.html', encoding='utf-8').read(), 'lxml')
        h = [x for x in soup.find_all('h3') if T(x) == src[4:]][0]
        t = h.find_next('table'); title = src[4:]
    else:
        soup = BeautifulSoup(open(notes_path(src), encoding='utf-8').read(), 'lxml')
        t = table_by_caption(soup, idx)
        prev = T(t.find_previous(['h2', 'h3', 'h4'])); cap = T(t.find('caption')) if t.find('caption') else ''
        title = prev if prev and len(prev) < 60 else cap
    head = [T(x) for x in (t.select('thead th') or t.find('tr').find_all(['th', 'td']))]
    rows = [[T(c) for c in r.find_all(['th', 'td'])] for r in t.select('tbody tr')]
    return {'title': title, 'head': head, 'rows': rows}

def chart(src, idx):
    if src == 'ORGANELLES':
        soup = BeautifulSoup(open(ROOT / 'BIO004-M1-Slides-Cell.html', encoding='utf-8').read(), 'lxml')
        art = [a for a in soup.select('article.slide') if a.get('aria-label') == 'The cell model'][0]
        rows = [re.sub(r'^\d+\s*', '', T(b)) for b in art.select('.box > b')]
        return {'title': 'The structures on the cell model', 'head': ['Structure', 'What it does'], 'rows': rows}
    if src.startswith('LAB:'):
        soup = BeautifulSoup(open(ROOT / 'lab-packets' / 'practical-i.html', encoding='utf-8').read(), 'lxml')
        h = [x for x in soup.find_all('h3') if T(x) == src[4:]][0]
        t = h.find_next('table')
        return {'title': src[4:], 'head': [T(x) for x in t.select('thead th')], 'rows': [T(r.find(['th', 'td'])) for r in t.select('tbody tr')]}
    soup = BeautifulSoup(open(notes_path(src), encoding='utf-8').read(), 'lxml')
    t = table_by_caption(soup, idx)
    cap = T(t.find('caption')) if t.find('caption') else ''
    prev = T(t.find_previous(['h2', 'h3', 'h4']))
    head = [T(x) for x in (t.select('thead th') or t.find('tr').find_all(['th', 'td']))]
    rows = [T(r.find(['th', 'td'])) for r in t.select('tbody tr')]
    title = prev if prev and len(prev) < 60 else cap
    return {'title': title, 'head': head, 'rows': rows}

# ---------- page ----------
# Competencies 26 to 32 (cartilage and bone) count as Module 2 (her call Dec 28)
MOVE_TO = {n: 2 for n in range(26, 33)}
# Competencies 72 to 80 (muscle microanatomy, fascicles, levers) count as Module 3 (her call Dec 28: Midterm III)
MOVE_TO.update({n: 3 for n in list(range(72, 81)) + [95, 96]})  # 95, 96: neck and eye muscles, L09
UNIT_OF = {'Midterm Exam I': 1, 'Midterm Exam II': 2, 'Midterm Exam III': 3, 'Midterm Exam IV': 4, 'Final Lecture Exam': 5}
SHORT = {'Midterm Exam I': 'Midterm I', 'Midterm Exam II': 'Midterm II', 'Midterm Exam III': 'Midterm III', 'Midterm Exam IV': 'Midterm IV', 'Final Lecture Exam': 'Final'}

def checklist(P):
    groups = {}
    for n, r in sorted(ROWS.items()):
        g = MOVE_TO.get(int(r['Number']), UNIT_OF.get(r['Lecture exam'], 6))
        groups.setdefault(g, []).append(n)
    names = {g: f'Unit {g}' for g in range(1, 6)}; names[6] = 'Lab only (on a practical, not a lecture exam)'
    h = ''
    for g in sorted(groups):
        ns = groups[g]
        h += f'<details class="ugrp"{" open" if g == UNIT else ""}><summary>{E(names[g])} <span class="cnt">{len(ns)} competencies</span></summary>'
        h += f'<table class="clist"><caption class="sr">{E(names[g])} competencies</caption><thead><tr><th scope="col"><span class="sr">I can do this</span></th><th scope="col">#</th><th scope="col">Competency</th><th scope="col">You should be able to</th><th scope="col">Tested on</th></tr></thead><tbody>'
        for n in ns:
            r = ROWS[n]
            tested = ' · '.join(x for x in (SHORT.get(r['Lecture exam'], ''), r['Practical exam'].replace(' Exam', '')) if x)
            h += (f'<tr><td><input type="checkbox" id="ck{n}" data-n="{n}"><label class="sr" for="ck{n}">I can do competency {n} from memory</label><span class="pbox" aria-hidden="true"></span></td>'
                  f'<td>{n}</td><th scope="row">{E(r["Competency"])}</th><td>{E(r["You should be able to"])}</td><td>{E(tested)}</td></tr>')
        h += '</tbody></table></details>'
    return h

def part_html(p, PR):
    n, title, comps, day, chap, wsf, notes, charts = p
    chunks, worked, sets = worksheet(wsf)
    only = ONLY.get(n)
    if only:
        chunks = [c for c in chunks if c['title'] in only['chunks']]
        sets = [{'title': 'Questions', 'items': [sets[a]['items'][b] for a, b in only['questions']]}]
        if not only['worked']: worked = []
    h = f'<section class="part" id="part{n}" aria-labelledby="part{n}H" data-part="{n}">'
    h += f'<h2 id="part{n}H"><span class="pn">Part {n}</span> {E(title)}</h2>'
    h += f'<p class="when">Class: {E(day)} · Read {E(chap)} first · Competencies {comps[0]} to {comps[-1]}</p>'
    if only: h += f'<p class="when"><b>{E(only["note"])}</b></p>'
    # 1 organize
    h += f'<h3>1. Organize the reading</h3><p class="do">After you read {E(chap)}, make one small drawing for each item below, in the format shown. Each one should take about three minutes. If it takes longer, you are probably copying the book instead of organizing it.</p><ul class="chunks">'
    for c in chunks:
        plain = ORGANIZE.get((wsf, c['title']))
        if not plain: sys.exit(f'No plain wording for {wsf}: {c["title"]}')
        h += f'<li><span class="shape">{E(FORMAT[c["shape"]])}</span><b>{E(c["title"])}</b><span class="ct">{E(plain)}</span></li>'
    h += '</ul>'
    # 2 draw
    h += f'<h3>2. Draw each competency</h3><p class="do">Pick one prompt for each competency and draw it from your notes, in one color. After class, correct it in a second color.</p>'
    h += '<div class="comps">'
    for k in comps:
        r = ROWS[k]
        h += f'<article class="comp" aria-labelledby="c{k}H"><h4 id="c{k}H"><span class="cn">{k}</span> {E(r["Competency"])}</h4><p class="able">{E(r["You should be able to"])}</p><div class="opts">'
        for i, o in enumerate(PR.get(k, [])):
            o = dict(o)
            for f in ('form', 'text', 'then'):
                o[f] = PROMPT_FIX.get((k, 'AB'[i], f), o[f])
            h += f'<div class="opt"><p class="ol">Prompt {"AB"[i]} · {E(o["form"])}</p><p>{E(o["text"])}</p>' + (f'<p class="then"><b>Then:</b> {E(o["then"])}</p>' if o['then'] else '') + '</div>'
        h += '</div><div class="box" aria-hidden="true"><span>Draw it here</span></div></article>'
    h += '</div>'
    # 3 questions
    h += '<h3>3. Answer these questions</h3><p class="do">First time through, keep your notes closed. Then open them and check your answers in a second color.</p>'
    if worked: h += '<div class="worked"><p class="wl">Worked example</p>' + ''.join(worked) + '</div>'
    q = 0
    for s in sets:
        h += (f'<h4 class="seth">{E(s["title"])}</h4>' if not only else '') + f'<ol class="qs" start="{q+1}">'
        for it in s['items']:
            h += f'<li>{it}<span class="lines" aria-hidden="true"></span></li>'; q += 1
        h += '</ol>'
    # 4 charts
    h += '<h3>4. Complete these charts</h3><p class="do">Fill in every empty box from memory, then check it against your notes.</p>'
    for src, idx in charts:
        c = chart(src, idx)
        h += f'<div class="chartwrap"><table class="chart"><caption>{E(c["title"])}</caption><thead><tr>' + ''.join(f'<th scope="col">{E(x)}</th>' for x in c['head']) + '</tr></thead><tbody>'
        for rw in c['rows']:
            h += f'<tr><th scope="row">{E(rw)}</th>' + ''.join('<td><span class="sr">Fill in</span></td>' for _ in c['head'][1:]) + '</tr>'
        h += '</tbody></table></div>'
    return h + '</section>'

CSS = (ROOT / 'tools' / 'study-guide.css').read_text(encoding='utf-8')

def page(PR):
    nav = ''.join(f'<li><a href="#part{p[0]}">Part {p[0]} · {E(p[1])}</a></li>' for p in PARTS)
    body = ''.join(part_html(p, PR) for p in PARTS)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Unit {UNIT} Study Guide · BIO 004 Human Anatomy · Spring 2027</title>
<meta name="description" content="Unit {UNIT} study guide for BIO 004 Human Anatomy: every competency on {EXAM}, with drawing prompts, questions to answer and charts to complete.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Plus+Jakarta+Sans:wght@200;300;400;500;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style>
<link rel="stylesheet" href="s27-student.css">


</head>
<body class="s27 f-guide">
<a class="skip" href="#main">Skip to the study guide</a>
<nav class="s27-bar" aria-label="Course"><a class="s27-course" href="learning-guide.html" target="_top">BIO 004 Human Anatomy</a><span class="s27-links"><a href="course-map.html" target="_top">This week</a><a href="learning-guide.html#tools" target="_top">All study tools</a></span></nav>
<div class="wrap">
<header class="top">
  <h1>Unit {UNIT} Study Guide</h1>
  <p>{E(TOPICS)}. {EXAM}, {EXAM_DATE}. {PRAC}, {PRAC_DATE}.</p>
  <p class="btns"><a class="btn solid" href="study-guide-unit-{UNIT}.pdf" target="_top">Print the study guide (PDF)</a><a class="btn" href="study-guide-unit-{UNIT}-answers.html" target="_top">Answer key</a><a class="btn" href="notes/module-{UNIT}.html" target="_top">Lecture notes, Module {UNIT}</a></p>
</header>
<main id="main">
<section class="how" aria-labelledby="howH">
  <h2 id="howH">How to use this study guide</h2>
  <ol>
    <li>Before each class, read the chapter and do that part: organize, draw, answer, and fill in the charts.</li>
    <li>Draw one prompt for each competency in one color, then correct it in a second color after class.</li>
    <li>Check off each competency in the list below once you can do it from memory, without your notes.</li>
  </ol>
</section>
<section class="front" aria-labelledby="listH">
  <h2 id="listH">Every competency in this course</h2>
  <p class="do">The exams are written from this list. Unit {UNIT} is open below; tap a unit to open it. Check one off only when you can do it from memory. Your checks save on this device.</p>
  {checklist(PARTS)}
</section>
<nav class="parts" aria-label="Parts of this study guide"><h2 class="sr">Parts</h2><ul>{nav}</ul></nav>
{body}
</main>
<footer><p>Dr. Sharilyn Rennie · BIO 004 Human Anatomy · Solano Community College · Spring 2027</p></footer>
</div>
<script>
(function(){{
  var K='bio004-sp27-sg{UNIT}';
  var saved={{}}; try{{ saved=JSON.parse(localStorage.getItem(K)||'{{}}'); }}catch(e){{}}
  document.querySelectorAll('.clist input[type=checkbox]').forEach(function(b){{
    if (saved[b.dataset.n]) b.checked=true;
    b.addEventListener('change',function(){{ saved[b.dataset.n]=b.checked; try{{ localStorage.setItem(K,JSON.stringify(saved)); }}catch(e){{}} }});
  }});
  function openAll(){{ document.querySelectorAll('details').forEach(function(d){{ d.open=true; }}); }}
  window.addEventListener('beforeprint', openAll);
  if (new URLSearchParams(location.search).get('print')) openAll();
  var only=null;
  if (only){{ document.body.classList.add('printonly'); document.querySelectorAll('[data-print]').forEach(function(x){{}});
    document.querySelectorAll('.part').forEach(function(s){{ if (s.dataset.part!==only) s.remove(); }});
    if (only!=='front'){{ ['.top','.how','.front','nav.parts','footer'].forEach(function(q){{ var e=document.querySelector(q); if(e) e.remove(); }}); }}
    else {{ document.querySelectorAll('.part, nav.parts').forEach(function(e){{ e.remove(); }}); }}
  }}
}})();
</script>
<script>
/* iframe height sender for Canvas embeds */
(function(){{
  var FRAME_ID = 'bio004-study-guide-unit{UNIT}-sp27';
  function send(){{
    var h = Math.max(document.body.scrollHeight, document.documentElement.scrollHeight);
    try {{ window.parent.postMessage({{ id: FRAME_ID, type: 'resize', height: h }}, '*'); }} catch(e) {{}}
  }}
  window.addEventListener('load', send);
  window.addEventListener('resize', send);
  if ('ResizeObserver' in window) {{ new ResizeObserver(send).observe(document.body); }}
  send();
}})();
</script>
</body>
</html>
'''

def key_html():
    body = ''
    for p in PARTS:
        n, title, comps = p[0], p[1], p[2]
        _, worked, sets = worksheet(p[5])
        only = ONLY.get(n)
        if only: sets = [{'title': 'Questions', 'items': [sets[a]['items'][b] for a, b in only['questions']]}]
        h = f'<section class="part" id="part{n}" aria-labelledby="part{n}H"><h2 id="part{n}H"><span class="pn">Part {n}</span> {E(title)}</h2>'
        h += '<h3>Drawings</h3><p class="do">Check each item your drawing has. Anything you did not check is what to study next.</p><div class="comps">'
        for k in comps:
            r = ROWS[k]
            h += f'<article class="comp kcomp" aria-labelledby="k{k}H"><h4 id="k{k}H"><span class="cn">{k}</span> {E(r["Competency"])}</h4><div class="opts">'
            for L in 'AB':
                items = KEY.DRAW[k][L]
                gid = f'k{k}{L}'
                h += f'<fieldset class="opt" id="{gid}"><legend class="ol">If you drew Prompt {L}</legend><ul class="ck">'
                for i, it in enumerate(items):
                    h += f'<li><input type="checkbox" id="{gid}-{i}"><label for="{gid}-{i}">{E(it)}</label><span class="pbox" aria-hidden="true"></span></li>'
                h += f'</ul><p class="score" aria-live="polite" data-of="{len(items)}">0 of {len(items)} checked</p></fieldset>'
            h += '</div></article>'
        h += '</div><h3>Questions</h3><ol class="qs ans">'
        q = 0
        for s_ in sets:
            for it in s_['items']:
                q += 1
                a, why = KEY.ANSWERS[(n, q)]
                stem = re.sub(r'<span class="blank">.*?</span></span>', '____', it)
                h += f'<li><span class="stem">{stem}</span><span class="a"><b>Answer:</b> {E(a)}</span><span class="why"><b>Why:</b> {E(why)}</span></li>'
        h += '</ol><h3>Charts</h3>'
        for src, idx in p[7]:
            c = chart_full(src, idx)
            h += f'<div class="chartwrap"><table class="chart full"><caption>{E(c["title"])}</caption><thead><tr>' + ''.join(f'<th scope="col">{E(x)}</th>' for x in c['head']) + '</tr></thead><tbody>'
            for rw in c['rows']:
                h += f'<tr><th scope="row">{E(rw[0])}</th>' + ''.join(f'<td>{E(x)}</td>' for x in rw[1:]) + '</tr>'
            h += '</tbody></table></div>'
        body += h + '</section>'
    nav = ''.join(f'<li><a href="#part{p[0]}">Part {p[0]} · {E(p[1])}</a></li>' for p in PARTS)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Unit {UNIT} Study Guide Answer Key · BIO 004 Human Anatomy · Spring 2027</title>
<meta name="description" content="Answer key for the Unit {UNIT} study guide: a checklist for every drawing prompt, answers to the questions with the reason, and the completed charts.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Plus+Jakarta+Sans:wght@500;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
<link rel="stylesheet" href="s27-student.css">
</head>
<body class="s27 f-guide key">
<a class="skip" href="#main">Skip to the answer key</a>
<nav class="s27-bar" aria-label="Course"><a class="s27-course" href="learning-guide.html" target="_top">BIO 004 Human Anatomy</a><span class="s27-links"><a href="course-map.html" target="_top">This week</a><a href="learning-guide.html#tools" target="_top">All study tools</a></span></nav>
<div class="wrap">
<header class="top">
  <h1>Unit {UNIT} Study Guide: Answer Key</h1>
  <p>Try each part from memory first. Then check your work here and tick what you got.</p>
  <p class="btns"><a class="btn solid" href="study-guide-unit-{UNIT}-answers.pdf" target="_top">Print the answer key (PDF)</a><a class="btn" href="study-guide-unit-{UNIT}.html" target="_top">Back to the study guide</a></p>
</header>
<main id="main">
<nav class="parts" aria-label="Parts of this answer key"><h2 class="sr">Parts</h2><ul>{nav}</ul></nav>
{body}
</main>
<footer><p>Dr. Sharilyn Rennie · BIO 004 Human Anatomy · Solano Community College · Spring 2027</p></footer>
</div>
<script>
(function(){{
  var K='bio004-sp27-key{UNIT}', saved={{}};
  try{{ saved=JSON.parse(localStorage.getItem(K)||'{{}}'); }}catch(e){{}}
  function tally(fs){{ var b=fs.querySelectorAll('input'), n=0; b.forEach(function(x){{ if(x.checked) n++; }}); var s=fs.querySelector('.score'); s.textContent=n+' of '+b.length+' checked'; }}
  document.querySelectorAll('fieldset.opt').forEach(function(fs){{
    fs.querySelectorAll('input').forEach(function(b){{
      if (saved[b.id]) b.checked=true;
      b.addEventListener('change',function(){{ saved[b.id]=b.checked; try{{ localStorage.setItem(K,JSON.stringify(saved)); }}catch(e){{}} tally(fs); }});
    }});
    tally(fs);
  }});
}})();
</script>
<script>
(function(){{
  var FRAME_ID = 'bio004-study-guide-key-unit{UNIT}-sp27';
  function send(){{ var h = Math.max(document.body.scrollHeight, document.documentElement.scrollHeight);
    try {{ window.parent.postMessage({{ id: FRAME_ID, type: 'resize', height: h }}, '*'); }} catch(e) {{}} }}
  window.addEventListener('load', send); window.addEventListener('resize', send);
  if ('ResizeObserver' in window) {{ new ResizeObserver(send).observe(document.body); }}
  send();
}})();
</script>
</body>
</html>
'''

async def pdf_of(page, out):
    from playwright.async_api import async_playwright
    import http.server, threading, functools
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8799), functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page()
        await pg.goto(f'http://127.0.0.1:8799/{page}?print=1', wait_until='networkidle')
        await pg.emulate_media(media='print')
        label = 'Answer Key' if 'answers' in page else 'Study Guide'
        pdf = await pg.pdf(format='Letter', margin={'top': '0.5in', 'bottom': '0.55in', 'left': '0.55in', 'right': '0.55in'},
                           print_background=False, display_header_footer=True, header_template='<span></span>',
                           footer_template=f'<div style="font-size:7.5px;width:100%;padding:0 0.55in;display:flex;justify-content:space-between;color:#333"><span>BIO 004 Human Anatomy · Unit {UNIT} {label} · Spring 2027</span><span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>',
                           tagged=True, outline=True)
        await b.close()
    srv.shutdown()
    (ROOT / out).write_bytes(pdf)
    import pikepdf
    with pikepdf.open(ROOT / out, allow_overwriting_input=True) as d:
        d.docinfo['/Title'] = f'Unit {UNIT} {label} · BIO 004 Human Anatomy · Spring 2027'
        d.docinfo['/Author'] = 'Dr. Sharilyn Rennie'
        d.Root.Lang = pikepdf.String('en-US')
        d.save(ROOT / out)
        return len(d.pages)

async def make_pdf():
    from playwright.async_api import async_playwright
    import http.server, threading, functools
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8799), functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page()
        await pg.goto(f'http://127.0.0.1:8799/study-guide-unit-{UNIT}.html?print=1', wait_until='networkidle')
        await pg.emulate_media(media='print')
        pdf = await pg.pdf(format='Letter', margin={'top': '0.5in', 'bottom': '0.55in', 'left': '0.55in', 'right': '0.55in'},
                           print_background=False, display_header_footer=True, header_template='<span></span>',
                           footer_template=f'<div style="font-size:7.5px;width:100%;padding:0 0.55in;display:flex;justify-content:space-between;color:#333"><span>BIO 004 Human Anatomy · Unit {UNIT} Study Guide · Spring 2027</span><span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>',
                           tagged=True, outline=True)
        await b.close()
    srv.shutdown()
    (ROOT / f'study-guide-unit-{UNIT}.pdf').write_bytes(pdf)
    import pikepdf
    with pikepdf.open(ROOT / f'study-guide-unit-{UNIT}.pdf', allow_overwriting_input=True) as d:
        d.docinfo['/Title'] = f'Unit {UNIT} Study Guide · BIO 004 Human Anatomy · Spring 2027'
        d.docinfo['/Author'] = 'Dr. Sharilyn Rennie'
        d.Root.Lang = pikepdf.String('en-US')
        d.save(ROOT / f'study-guide-unit-{UNIT}.pdf')
        return len(d.pages)

if __name__ == '__main__':
    PR = prompts()
    missing = [n for p in PARTS for n in p[2] if n not in PR]
    if missing: sys.exit(f'No drawing prompts found for competencies {missing}')
    (ROOT / f'study-guide-unit-{UNIT}.html').write_text(page(PR), encoding='utf-8')
    (ROOT / f'study-guide-unit-{UNIT}-answers.html').write_text(key_html(), encoding='utf-8')
    print('html written')
    if '--no-pdf' not in sys.argv:
        print('pdf pages', asyncio.run(make_pdf()))
        print('key pdf pages', asyncio.run(pdf_of(f'study-guide-unit-{UNIT}-answers.html', f'study-guide-unit-{UNIT}-answers.pdf')))
