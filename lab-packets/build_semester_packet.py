#!/usr/bin/env python3
"""One printed lab packet for the whole semester, Practical Exams I to V.

  python3 lab-packets/build_semester_packet.py [--no-reference] [--out DIR]

Source: lab-packets/practical-i.html to practical-v.html, plus the body region tables in module-1-structure-list.html.
Each topic is printed once. Where a chart already lists the structures in a checklist, the checkbox goes on the chart row
and the checklist line is not repeated. The build stops if any structure from the five packets is missing.
--final leaves off the NEW marks. --web also writes the web page students open (semester_web.py).
Then print: node lab-packets/paginate.js PAGE, and python3 tools/print_pdf.py PAGE BIO004-Lab-Packet-All-Semester.pdf
--no-reference leaves out the definition charts (muscle charts and paths stay) so the lengths can be compared.
"""
import collections, copy, html, pathlib, re, sys
from bs4 import BeautifulSoup

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import semester_additions as ADD
import semester_additions2 as ADD2  # Dec 29 audit against the 2025-2026 list and every lab competency

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
ROMAN = ["I", "II", "III", "IV", "V"]
PDATE = dict(zip(ROMAN, ["Monday, February 8", "Wednesday, March 3", "Monday, March 29", "Wednesday, April 28", "Monday, May 24"]))
FINAL = "--final" in sys.argv  # leaves off the NEW marks
NEW = "" if FINAL else ' <span class="new">NEW</span>'
NOREF = "--no-reference" in sys.argv
WEB = "--web" in sys.argv  # also writes the student web page, semester-lab-packet.html
OUT = pathlib.Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else HERE

txt = lambda e: re.sub(r"\s+", " ", re.sub(r"\s*\bNEW\b", "", e.get_text(" ", strip=True))).strip()
esc = html.escape
norm = lambda s: re.sub(r"[^a-z0-9]+", " ", re.sub(r"\(.*?\)", "", s.lower())).strip()


def inner(e):
    return re.sub(r"\s+", " ", e.decode_contents()).strip()


# Fall wording that no longer fits the Spring schedule
FIX = [
    ("Platysma and sternocleidomastoid are on Exam 3 this time. ", ""),
    ("Platysma and sternocleidomastoid are on Exam 3 this time.", ""),
    ("These are on the Unit 4 worksheets of the master list.", ""),
    ("For Module 1 you need the basic identification.", "For Practical I you need the basic identification."),
    ("The structures inside cartilage and bone come back in Module 2.", "The structures inside bone come back on Practical II."),
    ("Basic ID in Module 1 Structures in Module 2", ""),
    ("the rest is Module 2 work", "the rest comes back on Practical II"),
    ("Basic identification for Module 1.", "Basic identification for Practical I."),
    ("The sarcomere and the connective tissue wrappings come back in Module 3.", "The sarcomere and the connective tissue wrappings come back on Practical III."),
    ("The detail comes back in Module 5.", "The detail comes back on Practical V."),
    ("The detail comes back in Module 3.", "The detail comes back on Practical III."),
    ("Two questions on this sheet are hers outright:", "Two questions to be ready for:"),
    ("The trace at the end is hers, and it runs", "The trace at the end runs"),
    # from her 2025-2026 list, Posterior Antebrachium
    ("Every muscle here is supplied by the radial nerve or its deep branch.", "Every muscle here is supplied by the radial nerve or its deep branch. The radial nerve also supplies the skin on the back of the hand and parts of digits 1 to 4."),
    ("The phrenic nerve is the nerve on the Module 5 list; the other nerves here are from your earlier lab lists.", "The phrenic nerve is new here; the other nerves are from your earlier labs."),
]


def load(r):
    s = (HERE / f"practical-{r.lower()}.html").read_text()
    s = re.sub(r"Basic ID in Module 1\s*(</[^>]+>)?\s*(<[^>]+>)?\s*Structures in Module 2", "", s)
    for a, b in FIX:
        s = s.replace(a, b)
    s = s.replace("The master list", "This list").replace("the master list", "the list")
    return add(r, BeautifulSoup(s, "lxml"))


def add(r, d):
    """Put the additions into the practical, marked NEW in the draft."""
    frag = lambda h: BeautifulSoup(h, "html.parser")
    group = lambda n: next(t for t in d.select(".day .tblock") if t.select_one(".tname") and txt(t.select_one(".tname")) == n)
    chart = lambda n: next(c for c in d.select(".chartcard") if txt(c.h3) == n)
    li = lambda x: f"<li>{x}{NEW}</li>"
    for name, xs in ADD.ITEMS.get(r, {}).items():
        group(name).select_one(".idlist").append(frag("".join(map(li, xs))))
    for after, name, note, xs in reversed(ADD.GROUPS.get(r, [])):
        n = f'<p class="bnote">{note}</p>' if note else ""
        group(after).insert_after(frag(f'<div class="tblock"><p class="tname">{name}</p>{n}<ul class="idlist">{"".join(map(li, xs))}</ul></div>'))
    row = lambda c, mark: f'<tr><th scope="row">{c[0]}{mark}</th>' + "".join(f"<td>{x}</td>" for x in c[1:]) + "</tr>"
    for title, after, cells in ADD.ROWS.get(r, []):
        next(t for t in chart(title).select("tbody th") if txt(t) == after).parent.insert_after(frag(row(cells, NEW)))
    if ADD.CHART[0] == r:
        _, title, note, rows = ADD.CHART
        head = "".join(f'<th scope="col">{h}</th>' for h in ("Muscle", "Origin", "Insertion", "Action", "Nerve"))
        d.select_one(".chartcard").insert_before(frag(f'<div class="chartcard"><h3>{title}{NEW}</h3><p class="bnote">{note}</p><table><thead><tr>{head}</tr></thead><tbody>{"".join(row(x, "") for x in rows)}</tbody></table></div>'))
    return add2(r, d)


def add2(r, d):
    """The second round: semester_additions2.py. Each chart gets its own group, so its rows carry the check boxes."""
    frag = lambda h: BeautifulSoup(h, "html.parser")
    group = lambda n: next(t for t in d.select(".day .tblock") if t.select_one(".tname") and txt(t.select_one(".tname")) == n)
    block = lambda name, note, xs, more="": f'<div class="tblock"><p class="tname">{name}</p>' + (f'<p class="bnote">{note}</p>' if note else "") + (f'<ul class="idlist">{"".join(f"<li>{x}</li>" for x in xs)}</ul>' if xs else "") + more + "</div>"
    if r == "IV": group("Ventral cavity, serous membranes, and omenta").decompose()  # its boxes are all in the alimentary canal's peritoneum chart
    for after, name, note, xs in reversed(ADD2.GROUPS.get(r, [])):
        group(after).insert_after(frag(block(name, note, xs)))
    for after, name, note, xs in ADD2.FILLS.get(r, []):
        group(after).insert_after(frag(block(name, note, [], "".join(f'<div class="fi"><span class="fl">{x}</span></div>' for x in xs))))
    for name, xs in ADD2.ITEMS.get(r, {}).items():
        g = group(name)
        if not g.select_one(".idlist"): g.append(frag('<ul class="idlist"></ul>'))
        have = {txt(l).lower() for l in g.select(".idlist li")}
        g.select(".idlist")[-1].append(frag("".join(f"<li>{x}</li>" for x in xs if x.lower() not in have)))
    for title, after, c in ADD2.ROWS.get(r, []):
        chart = next(x for x in d.select(".chartcard") if txt(x.h3) == title)
        if chart.dl:
            next(t for t in chart.select("dt") if txt(t) == after).find_next_sibling("dd").insert_after(frag(f"<dt>{c[0]}</dt><dd>{c[1]}</dd>")); continue
        next(t for t in chart.select("tbody th") if txt(t) == after).parent.insert_after(frag(f'<tr><th scope="row">{c[0]}</th>' + "".join(f"<td>{x}</td>" for x in c[1:]) + "</tr>"))
    cards = []
    for after, title, note, heads, rows, tick in reversed(ADD2.CHARTS.get(r, [])):
        if after[0] == "=": PLACE[title] = after[1:]
        else:
            PLACE[title] = title
            group(after).insert_after(frag(block(title, note, [x[0] for x in rows] if tick else [])))
        cards.insert(0, f'<div class="chartcard"><h3>{title}</h3><table><thead><tr>{"".join(f"<th scope=col>{h}</th>" for h in heads)}</tr></thead><tbody>'
                     + "".join(f'<tr><th scope="row">{x[0]}</th>' + "".join(f"<td>{c}</td>" for c in x[1:]) + "</tr>" for x in rows) + "</tbody></table></div>")
    d.body.append(frag(f'<div>{"".join(cards)}</div>'))
    return d


# charts that go with a different group than the one they share the most names with
PLACE = {
    "The same structure in the CNS and the PNS": "The neuroglia",
    "The nervous tissue slides": "Multipolar neuron, on the slide and the model",
    "Fetal remnants in the abdomen": "Arteries of the pelvis",
    "The liver, gallbladder and pancreas": "The gallbladder and the biliary tree",
    "Muscles of the thoracic wall and the diaphragm": "Thoracic wall",
    "The path of food from the mouth to the anus": "Mouth, pharynx, and esophagus",
}
BOX = '<span class="b" aria-hidden="true"></span>'


def items_html(items):
    return '<ul class="it">' + "".join(f"<li>{BOX}{i}</li>" for i in items) + "</ul>" if items else ""


class Block:
    """One boxed group on the structure list."""
    def __init__(s, tb):
        s.name = txt(tb.select_one(".tname")) if tb.select_one(".tname") else ""
        s.items = [inner(l) for l in tb.select(".idlist li")]
        s.keys = [norm(txt(l)) for l in tb.select(".idlist li")]
        s.fills = [txt(f.select_one(".fl")) for f in tb.select(".fi")]
        s.notes = [inner(p) for p in tb.select(".bnote, .ask, .note-inline, .hint-line, .intro-line") if not p.find_parent(class_="fi")]
        # anything else in the group (numbered prompts and so on) is kept as it is
        known = ".idlist, .fi, .tname, .idl, .bnote, .ask, .note-inline, .hint-line, .intro-line"
        s.extra = [str(e) for e in tb.find_all(["ol", "ul", "p", "table"]) if txt(e) and not e.select_one(known)
                   and not any("idlist" in (x.get("class") or []) or x.name in ("ol", "ul", "p", "table") or set(x.get("class") or []) & set(known.replace(".", "").split(", ")) for x in [e, *e.parents] if x is not e and x is not tb and x in tb.descendants)
                   and not set(e.get("class") or []) & set(known.replace(".", "").split(", "))]
        s.charts, s.left = [], list(zip(s.items, s.keys))

    def html(s):
        fills = "".join(f'<p class="fi"><span class="fl">{f}</span><span class="ln"></span></p>' for f in s.fills)
        fills = f'<div class="fills">{fills}</div>' if fills else ""
        notes = "".join(f'<p class="n">{n}</p>' for n in s.notes)
        if s.name in ("Mediastinum", "Retroperitoneum and abdominopelvic quadrants"): fills += '<p class="wl"></p><p class="wl"></p>'
        if s.name.startswith("Retroperitoneum and"): notes += '<p class="n">The urinary bladder and the uterus sit at the midline and can be described in either lower quadrant.</p>'
        notes += "".join(f'<div class="x">{x}</div>' for x in s.extra if s.charts)
        fills += "".join(f'<div class="x">{x}</div>' for x in s.extra if not s.charts)
        left = [i for i, _ in s.left]
        if not s.charts and not left and not fills:
            return f'<div class="g"><div class="gl"><h5>{"" if notes else BOX}{esc(s.name)}</h5></div><div class="gr">{notes}</div></div>'
        if not s.charts:
            return f'<div class="g"><div class="gl"><h5>{esc(s.name)}</h5>{notes}</div><div class="gr">{items_html(left)}{fills}</div></div>' if 'class="wl' in fills else f'<div class="g"><div class="gl"><h5>{esc(s.name)}</h5>{notes}</div><div class="gr">{fills}{items_html(left)}</div></div>'
        also = f'<div class="also">{items_html(left)}</div>' if left else ""
        charts = [c for c in s.charts if c]
        if not charts:  # every structure in this group has its box in the chart next to it
            return f'<div class="c"><h5>{esc(s.name)}</h5>{notes}{fills}</div>' if notes or fills else ""
        same = lambda c: len(set(norm(c.title).split()) & set(norm(s.name).split()) - {"the", "of", "and", "in", "on"}) > 0
        kind = "reference" if any(c.kind == "reference" for c in charts) else "muscle"
        head = "" if len(charts) == 1 and same(charts[0]) else f"<h5>{esc(s.name)}</h5>"
        if head: return f'<div class="c {kind}">{head}{notes}{fills}{also}' + "".join(c.html() for c in charts) + "</div>"
        c = charts[0]
        return f'<div class="c {kind}"><h5>{esc(c.title)}{c.new}</h5>{notes}{fills}{also}{c.html(False)}</div>'


class Chart:
    def __init__(s, c):
        s.title = txt(c.h3)
        s.new = NEW if c.h3.select_one(".new") else ""
        s.note = [inner(p) for p in c.select(".bnote, .hint-line, .note-inline")]
        s.table, s.dl, s.ol = c.find("table"), c.find("dl"), c.find("ol")
        s.rows = [norm(txt(x)) for x in c.select("tbody th, dt, ol.flow b")]
        if s.title == "The cranial nerves":  # the list says "CN I, Olfactory"; the chart has the number and the name in two columns
            for tr in s.table.tbody.find_all("tr"):
                th, td = tr.find("th"), tr.find("td")
                th.string = f"{txt(th)}, {txt(td)}"; td.decompose()
            s.table.thead.find_all("th")[1].decompose()
            s.table.thead.th.string = "Nerve"
            s.rows = [norm(txt(x)) for x in s.table.select("tbody th")]
        s.muscle = bool(s.table and "origin" in txt(s.table.thead).lower())
        s.path = bool(s.ol)
        s.kind = "muscle" if s.muscle else "path" if s.path else "reference"
        s.ticks = set()

    def html(s, title=True):
        h = f'<div class="ch {s.kind}">' + (f"<h5>{esc(s.title)}{s.new}</h5>" if title else "") + "".join(f'<p class="n">{n}</p>' for n in s.note)
        if s.table:
            t = copy.copy(s.table)
            t.attrs = {"aria-label": s.title}
            cols = len(t.thead.find_all("th"))
            for td in t.select("tbody td"):  # an empty cell loses its tag in the PDF, so the row no longer matches its headings
                if not txt(td): td.string = "The layer itself" if "alimentary canal" in s.title else "None"
            t["class"] = ["mus" if s.muscle else f"k{cols}"]
            for th in t.select("tbody th"):
                if norm(txt(th)) in s.ticks:
                    th.insert(0, BeautifulSoup(BOX, "html.parser"))
            h += str(t)
        elif s.dl:
            h += '<ul class="dl">' + "".join(
                f'<li>{BOX if norm(txt(dt)) in s.ticks else ""}<b>{inner(dt)}</b> {inner(dt.find_next_sibling("dd"))}</li>' for dt in s.dl.find_all("dt")) + "</ul>"
        else:
            h += '<ol class="fl">' + "".join(f"<li>{inner(li)}</li>" for li in s.ol.find_all("li", recursive=False)) + "</ol>"
        return h + "</div>"


def regions():
    d = BeautifulSoup((ROOT / "module-1-structure-list.html").read_text(), "lxml")
    out = []
    for tw in d.select("#intro-anatomy-lab .tw")[:2]:
        rows = [[txt(c) for c in tr.find_all(["td", "th"])] for tr in tw.select("tbody tr")]
        pairs = [(r[k], r[k + 1]) for k in (0, 2) for r in rows if len(r) > k + 1 and r[k]]
        out.append([f"<b>{esc(a)}</b> {esc(b[0].lower() + b[1:])}" for a, b in pairs])
    return out


def section_nodes(day):
    """(title, [Block or note html]) for each h4 section of a lab day."""
    secs = []
    for e in day.find("div", recursive=False).find_all(True, recursive=False):
        if e.name == "h4":
            secs.append([txt(e), []]); continue
        if not secs: secs.append(["", []])
        body = secs[-1][1]
        if "tblock" in (e.get("class") or []): body.append(Block(e))
        elif e.select(".tblock"):
            for x in e.find_all(True):
                if "tblock" in (x.get("class") or []): body.append(Block(x))
        elif e.name == "h3": body.append(f'<p class="sub">{esc(txt(e))}</p>')
        elif e.name == "ol": body.append(e)
        elif txt(e) or e.select(".blank"): body.append(f'<p class="n{" q" if e.select(".blank") else ""}">{inner(e)}</p>')
    return secs


def practical(r, log):
    d = load(r)
    want = [norm(txt(l)) for l in d.select(".day .idlist li")]
    days = [(txt(x.select_one(".dmeta")).replace(" · lab", ""), txt(x.h3), x, section_nodes(x)) for x in d.select(".day")]
    charts = [Chart(c) for c in d.select(".chartcard")]
    log["charts"] += len(charts)
    blocks = [(b, sec) for *_, secs in days for sec in secs for b in sec[1] if isinstance(b, Block)]
    # the same box twice inside one practical is printed once
    seen, dropped = [], []
    for b, sec in blocks:
        ks = set(b.keys)
        twin = next((s for s in seen if len(ks) >= 3 and ks <= set(s.keys) and s.name == b.name), None)
        if twin: dropped.append((sec, b, twin))
        else: seen.append(b)
    for sec, b, twin in dropped:
        i = sec[1].index(b)
        sec[1][i] = f'<p class="n"><b>{esc(b.name)}:</b> same structures as {esc(next(s[0] for x, s in blocks if x is twin))}. Check them off there.</p>'
        log["same"].append(f"{r}: {b.name}")
    blocks = [(b, s) for b, s in blocks if not any(b is x for _, x, _ in dropped)]
    # give each chart to the box it overlaps most
    flows = collections.defaultdict(list)
    for c in charts:
        rows = set(c.rows)
        if c.kind == "reference" and NOREF:
            log["left out"].append(f"{r}: {c.title}"); continue
        def score(b):
            exact = len(rows & {k for _, k in b.left})
            near = sum(any(k.startswith(x) or x.startswith(k) for x in rows) for _, k in b.left)
            words = len(set(norm(c.title).split()) & set(norm(b.name).split()) - {"the", "of", "and", "in", "its", "on"})
            return exact * 2 + near + words * .5
        best = max(blocks, key=lambda x: score(x[0]))
        if c.title in PLACE: best = next(x for x in blocks if x[0].name == PLACE[c.title])
        if '--show' in sys.argv: print(f'{r:4}{score(best[0]):6} {c.kind[:4]} {c.title[:60]:60} -> {best[1][0]} / {best[0].name}')
        if c.path:
            flows[id(best[1])].append(c); continue
        for b, sec in blocks:
            if sec is not best[1] and score(b) < 6: continue
            hit = [k for _, k in b.left if k in rows]
            if b is best[0] or (len(b.left) and len(hit) / len(b.left) >= .6):
                if hit:
                    c.ticks |= set(hit); b.left = [(i, k) for i, k in b.left if k not in hit]
                if b is not best[0] and not b.left and not b.fills: b.charts.append(None)
        best[0].charts.append(c)
    out = []
    for date, title, x, secs in days:
        comps = " ".join(txt(p) for p in x.select(".comps"))
        nums = re.findall(r"(?:^|[;:] )(\d+) ", comps.split("Competencies")[-1])
        home = "".join(f'<p class="n">{esc(txt(p))}</p>' for p in x.select(".comps") if "Competencies" not in txt(p))
        head = f'<div class="day"><h3><span class="dt">{date}</span> {esc(title)}</h3><p class="cp">Competencies {", ".join(nums)}</p>{home}</div>'
        out.append(head)
        for sec in secs:
            name, body = sec
            if name == "Introduction to Anatomy":
                a, p = regions()
                out.append(f'<h4>{name}</h4><div class="g"><div class="gl"><h5>Anterior regions</h5><p class="n">Know the term, and point to it on a model and on yourself.</p></div><div class="gr">{items_html(a)}</div></div>'
                           f'<div class="g"><div class="gl"><h5>Posterior regions</h5></div><div class="gr">{items_html(p)}</div></div>'
                           f'<div class="g"><div class="gl"><h5>The microscope</h5></div><div class="gr">{items_html([m + NEW for m in ADD.MICROSCOPE])}<p class="n">Name each part, and be able to calculate total magnification.</p><p class="wl"></p></div></div>')
                log["intro"] += 1
                continue
            h = [f"<h4>{esc(name)}</h4>"] if name else []
            for b in body:
                if isinstance(b, Block):
                    h.append(b.html())
                elif isinstance(b, str): h.append(b)
                else: h.append(f'<ol class="sl">{b.decode_contents()}</ol>')
            for c in flows[id(sec)]: h.append(f'<div class="c path">{c.html()}</div>')
            out.append("".join(h))
    body = "".join(out)
    soup = BeautifulSoup(body, "lxml")
    got = {norm(txt(l)) for l in soup.select(".it li")} | {norm(txt(b.parent) if b.parent.name == "th" else txt(b.parent.find("b") or b.parent)) for b in soup.select("th > .b, .dl .b")}
    miss = sorted(set(want) - got)
    if miss: raise SystemExit(f"Practical {r}: missing from the packet: {miss}")
    have = norm(txt(soup)) + " " + " ".join(norm(re.sub(r"\(|\)", "", txt(e))) for e in soup.select("li, p, td"))
    for e in d.select(".day p, .day li"):
        if e.find(["p", "li", "ol", "ul"]) or e.select(".blank") or {"dmeta", "comps", "idl"} & set(e.get("class") or []): continue
        if norm(txt(e)) and norm(txt(e)) not in have: log["text not carried over"].append(f"{r}: {txt(e)[:150]}")
    log["structures"] += len(set(want))
    qs = "".join(f'<div class="qc"><h4>{esc(txt(q.h3))}</h4><ol>{"".join(f"<li>{inner(li)}</li>" for li in q.select(".qlist > li"))}</ol></div>' for q in d.select(".qcard"))
    log["questions"] += len(d.select(".qlist > li"))
    labs = [(a, b) for a, b, *_ in days]
    return (f'<section class="prac" id="p{r}"><h2>Practical Exam {r}<span>{PDATE[r]}</span></h2>{body}'
            f'<div class="qs"><h3>Questions you could be asked on Practical Exam {r}</h3><p class="n">Bring a pen to the practical. No pencils.</p><div class="qg">{qs}</div></div></section>'), labs


CSS = (HERE / "semester-packet.css").read_text()


def build():
    log = collections.defaultdict(int); log["same"] = []; log["left out"] = []; log["text not carried over"] = []
    parts = [(r, *practical(r, log)) for r in ROMAN]
    toc = "".join(f'<div class="tr"><h2>Practical Exam {r}<span>{PDATE[r]}</span><span data-p="p{r}"></span></h2><ul>{"".join(f"<li><b>{a}</b> {esc(b)}</li>" for a, b in labs)}</ul></div>' for r, _, labs in parts)
    rounds = (f'<section class="rounds"><h3>{esc(ADD2.ROUNDS[0])}</h3><p class="n">{esc(ADD2.ROUNDS[1])}</p><ol>'
              + "".join(f"<li><b>{a}</b> {b}</li>" for a, b in ADD2.ROUNDS[2]) + f'</ol><p class="n">{esc(ADD2.ROUNDS[3])}</p></section>')
    page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lab Packet, All Semester · BIO 004 Human Anatomy · Spring 2027</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&amp;family=Plus+Jakarta+Sans:wght@300..800&amp;display=swap"><style>{CSS}</style></head><body><main>
<section class="cover"><p class="k">BIO 004 Human Anatomy · Spring 2027 · Dr. Sharilyn Rennie</p><h1>Lab packet</h1>
<p class="lead">Every structure for all five lab practicals. Bring it to every class.</p>
<p class="who"><span>Name</span><span class="ln"></span><span>Lab section</span><span class="ln s"></span></p>
<div class="how"><p><b>In lab.</b> Check a box only when you can find the structure on the model, the cadaver, or the slide without looking at a label.</p>
<p><b>Charts.</b> Cover one column and quiz yourself. A box beside a name in a chart is a structure you need to find.</p>
<p><b>Questions.</b> Each practical ends with questions you could be asked at a station. Answer them out loud with a partner.</p></div>
<p class="rule"><b>Bring a pen to every lab practical.</b> A pen is required. Pencils are not allowed.</p>
<div class="toc">{toc}</div></section>
{"".join(b for _, b, _ in parts)}{rounds}</main></body></html>"""
    f = OUT / ("semester-packet-lists.html" if NOREF else "semester-packet.html")
    f.write_text(page)
    if WEB:
        import semester_web
        (HERE / "semester-lab-packet.html").write_text(semester_web.build(page))
    print(f, dict(log))


build()
