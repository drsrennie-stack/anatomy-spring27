"""Turns the printed semester packet into the page students open: real checkboxes, typed answers, one practical open at a time.
Called by build_semester_packet.py --web. Nothing is sent anywhere: checks and answers are saved in the student's own browser."""
import copy, hashlib, html, pathlib, re
from bs4 import BeautifulSoup

HERE = pathlib.Path(__file__).resolve().parent
PDF = "BIO004-Lab-Packet-All-Semester.pdf"
ENDS = {"pI": "2027-02-08", "pII": "2027-03-03", "pIII": "2027-03-29", "pIV": "2027-04-28", "pV": "2027-05-24"}
txt = lambda e: re.sub(r"\s+", " ", e.get_text(" ", strip=True)).strip()


def build(page):
    d = BeautifulSoup(page, "lxml")
    used = {}

    def key(*a):
        k = "k" + hashlib.md5("|".join(a).lower().encode()).hexdigest()[:9]
        used[k] = used.get(k, 0) + 1
        return k if used[k] == 1 else f"{k}-{used[k]}"

    def tag(n, **a):
        return d.new_tag(n, attrs={k.rstrip("_").replace("_", "-"): v for k, v in a.items()})

    def field(k, label, big=False):
        t = tag("textarea", rows="2") if big else tag("input", type="text", autocomplete="off")
        t["id"] = k; t["aria-label"] = label
        return t

    for prac in d.select(".prac"):
        r = prac["id"]
        near = lambda e: next((txt(h) for h in [*[b.find("h5") for b in e.parents if set(b.get("class") or []) & {"g", "c"}], e.find_previous(["h4", "h3"])] if h), "")
        for b in prac.select("span.b"):  # printed box -> checkbox with the structure name as its label
            host = b.parent
            b.extract()
            lab = tag("label", class_="ck")
            if host.name == "li" and host.find_parent(class_="dl"):
                parts = [host.find("b")]
            else:
                parts = list(host.contents)
            first = parts[0]
            first.insert_before(lab)
            name = " ".join(x.get_text(" ", strip=True) if hasattr(x, "get_text") else str(x) for x in parts)
            lab.append(tag("input", type="checkbox", id=key(r, near(host), name)))
            s = tag("span")
            for x in parts: s.append(x.extract())
            lab.append(s)
        for f in prac.select(".fi"):
            name = txt(f.select_one(".fl"))
            f.select_one(".fl")["aria-hidden"] = "true"
            f.select_one(".ln").replace_with(field(key(r, near(f), name), f"{name}, {near(f)}"))
        for w in prac.select(".wl"):
            if w.find_previous_sibling() is not None and w.find_previous_sibling().name == "textarea": w.decompose(); continue
            w.replace_with(field(key(r, near(w), "notes"), f"Your answer, {near(w)}", True))
        for w in prac.select(".blank"):
            q = txt(w.find_parent(["p", "li"]) or w.parent)
            f = field(key(r, near(w), q), q or f"Your answer, {near(w)}")
            f["class"] = "full" if "full" in w["class"] else "long" if "long" in w["class"] else "short"
            w.replace_with(f)
        for t in prac.find_all("table"):
            t.wrap(tag("div", class_="tw", role="group", aria_label=t.get("aria-label", "Chart")))
        # one lab day per fold
        days, cur, qs = [], None, None
        for e in list(prac.find_all(True, recursive=False)):
            c = e.get("class") or []
            if e.name == "h2": continue
            if "day" in c:
                cur = tag("details", class_="lab"); days.append(cur)
                sm = tag("summary"); sm.append(e.h3.extract()); sm.append(tag("span", class_="ct")); cur.append(sm); cur.append(e.extract())
            elif "qs" in c:
                qs = tag("details", class_="lab qs"); sm = tag("summary"); sm.append(e.h3.extract()); qs.append(sm); e["class"] = "qbody"; qs.append(e.extract())
            else: cur.append(e.extract())
        h2 = prac.h2
        date = h2.span.extract().get_text()
        box = tag("details", class_="prac", id=r, data_date=ENDS[r])
        sm = tag("summary"); h2.string = txt(h2); sm.append(h2)
        x = tag("span", class_="when"); x.string = date; sm.append(x); sm.append(tag("span", class_="ct")); box.append(sm)
        for x in [*days, qs]: box.append(x)
        prac.replace_with(box)
    body = "".join(str(x) for x in d.select("details.prac"))
    rounds = d.select_one(".rounds"); rounds.h3.name = "h2"
    n = len(d.select("details.prac input[type=checkbox]"))
    calm = re.search(r'<script id="ls-calm-js">.*?</script>', (HERE / "practical-ii.html").read_text(), re.S).group(0)
    font = re.search(r'(@font-face\{font-family:"Plain Digits".*?\}\s*)+', (HERE / "practical-ii.html").read_text(), re.S).group(0)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lab Packet, All Semester · BIO 004 Human Anatomy · Spring 2027</title>
<meta name="description" content="BIO 004 Human Anatomy, Spring 2027. Every structure for all five lab practicals, sorted by practical and lab day, with charts and practice questions.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&amp;family=Outfit:wght@200&amp;family=Plus+Jakarta+Sans:wght@400;600;700;800&amp;display=swap">
<style>{font}
{(HERE / "semester-web.css").read_text()}</style></head><body>
<a class="skip" href="#main" target="_top">Skip to the packet</a>
<div id="ls-calm-bar"><button type="button" id="ls-calm" aria-pressed="false">Calm mode: Off</button></div>{calm}
<main id="main">
<p class="eb">BIO 004 Human Anatomy · Spring 2027 · Dr. Sharilyn Rennie</p>
<h1>Lab <span class="ls-acc">packet</span></h1>
<p class="lead">Every structure you need to identify for the five lab practicals, sorted by practical and by lab day.</p>
<ol class="steps"><li>Open the practical you are studying for, then the lab day.</li><li>Check a structure only when you can find it on the model, the cadaver or the slide without looking at a label.</li><li>Answer the practice questions at the end of each practical.</li></ol>
<p class="pen"><b>Bring a pen to every lab practical.</b> A pen is required. Pencils are not allowed.</p>
<p><a class="btn" href="{PDF}" target="_top">Print the packet (PDF, PAGES pages)</a></p>
<p class="small">You get a printed copy in class on Wednesday, January 20. Bring it to every class. Use this page if you lose your copy or want to study on a screen. Your checks and typed answers are saved only in this browser, on this device.</p>
{body}
{rounds}
<p class="clear"><button type="button" id="clr">Clear my checks and answers</button> <span id="msg" role="status"></span></p>
<p><a href="../learning-guide.html" target="_top">Back to the Learning Guide</a></p>
</main>
<script>{(HERE / "semester-web.js").read_text()}</script>
</body></html>
"""
