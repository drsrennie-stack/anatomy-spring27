"""Build the L01 lecture page (student-facing) from content.py."""
import re, html, json, os
import content_l01 as content
from diagrams import DIAGRAMS
E = html.escape

GLOSS = {
 "anatomical position": "The standard reference pose: standing erect, facing forward, feet flat, arms at the sides, palms forward.",
 "supine": "Lying face up.",
 "prone": "Lying face down.",
 "plane": "An imaginary flat surface passing through the body.",
 "section": "The cut surface produced by cutting along a plane.",
 "parasagittal": "A vertical plane off the midline; makes unequal right and left parts.",
 "midsagittal": "A vertical plane exactly on the midline; makes equal right and left halves. Also called median.",
 "transverse": "A horizontal plane; makes superior and inferior parts. The cut is a cross section.",
 "proximal": "Closer to where a limb attaches to the trunk. Used for limbs only.",
 "distal": "Farther from where a limb attaches to the trunk. Used for limbs only.",
 "ipsilateral": "On the same side of the body.",
 "contralateral": "On the opposite side of the body.",
 "axial": "The head, neck and trunk.",
 "appendicular": "The upper and lower limbs.",
 "diaphragm": "The dome-shaped muscle that separates the thoracic cavity from the abdominopelvic cavity.",
 "serous membrane": "A thin, double-layered membrane lining a closed ventral cavity and covering its organs.",
 "parietal": "The layer of a serous membrane that lines the body wall.",
 "visceral": "The layer of a serous membrane that covers an organ.",
 "meninges": "Connective tissue coverings of the brain and spinal cord. Not a serous membrane.",
 "mediastinum": "The central region of the thoracic cavity, between the two lungs.",
 "sternal angle": "The ridge where the manubrium meets the body of the sternum, level with the disc between T4 and T5.",
 "thoracic inlet": "The opening at the top of the rib cage.",
 "intraperitoneal": "Wrapped in visceral peritoneum and suspended inside the peritoneal cavity.",
 "retroperitoneal": "Behind the parietal peritoneum, against the posterior abdominal wall.",
 "mesentery": "The fan-shaped fold of peritoneum that attaches the jejunum and ileum to the posterior abdominal wall.",
 "greater omentum": "A fold of peritoneum hanging from the stomach's greater curvature over the intestines.",
 "lesser omentum": "A fold of peritoneum connecting the stomach's lesser curvature and first part of the duodenum to the liver.",
 "mesocolon": "A fold of peritoneum attaching the colon to the posterior abdominal wall.",
 "hypochondriac": "Below the rib cartilage (hypo = below, chondr = cartilage).",
 "subcostal plane": "A horizontal plane just below the ribs.",
 "midclavicular": "Running vertically through the middle of the clavicle.",
}

def glossify(text, used):
    t = E(text)
    for term in sorted(GLOSS, key=len, reverse=True):
        if term in used: continue
        m = re.search(r"\b(" + re.escape(term) + r")\b", t, re.I)
        if m and "<" not in t[max(0, m.start()-60):m.start()].split(">")[-1]:
            used.add(term)
            tid = "g-" + re.sub(r"\W+", "-", term) + f"-{len(used)}-{abs(hash(text))%9999}"
            t = t[:m.start()] + f'<span class="term"><button type="button" class="term-btn" aria-expanded="false" aria-controls="{tid}">{m.group(1)}</button><span class="term-def" id="{tid}" role="note">{E(GLOSS[term])}</span></span>' + t[m.end():]
    return t


EXTRA_BOLD = {1: ["chemical", "cellular", "tissue", "organ", "organ system", "organism"], 2: ["erect", "palms face forward", "patient's right and left"],
  3: ["sagittal plane", "frontal plane", "transverse plane", "oblique plane", "cross section"], 4: ["superior", "inferior", "anterior", "posterior", "medial", "lateral", "superficial", "deep", "cranial", "caudal"],
  5: ["axial region", "appendicular region"], 6: ["dorsal cavity", "ventral cavity", "cranial cavity", "vertebral cavity", "thoracic cavity", "abdominopelvic cavity", "pelvic cavity", "abdominal cavity", "pleural cavities", "pericardial cavity"],
  7: ["parietal layer", "visceral layer", "serous cavity", "serous fluid", "pleura", "pericardium", "peritoneum", "peritonitis", "pleurisy", "pericarditis"],
  8: ["superior mediastinum", "inferior mediastinum", "anterior mediastinum", "middle mediastinum", "posterior mediastinum", "four compartments"],
  9: ["sad pucker", "intraperitoneal organs"], 10: ["four quadrants", "nine regions", "median plane", "umbilicus", "midclavicular planes", "subcostal plane"]}

def bold_terms(c):
    t = set(x.lower() for x in EXTRA_BOLD.get(c["n"], []))
    for v, _ in c["teach"]:
        if v[0] == "points":
            for l in v[2]:
                if "|" in l and len(l.split("|")[0]) > 2: t.add(re.sub(r"\s*\(.*?\)", "", l.split("|")[0]).strip().lower())
    return sorted(t, key=len, reverse=True)

def bolden(h, terms, used):
    for term in terms:
        if term in used: continue
        parts = re.split(r"(<[^>]+>)", h); depth = 0; done = False
        for i, p in enumerate(parts):
            if p.startswith("<"):
                if re.match(r"<(button|strong)\b", p) or p.startswith('<span class="term-def'): depth += 1
                elif re.match(r"</(button|strong)>", p) or (p == "</span>" and depth): depth = max(0, depth - 1)
                continue
            if depth or done: continue
            m = re.search(r"\b(" + re.escape(term) + r")\b", p, re.I)
            if m:
                parts[i] = p[:m.start()] + "<strong>" + m.group(1) + "</strong>" + p[m.end():]; done = True; used.add(term)
        h = "".join(parts)
    return h

def termline(s):
    if "|" in s:
        a, b = s.split("|", 1); return f"<strong>{E(a)}</strong>: {E(b)}"
    return E(s)

def visual(v):
    k = v[0]
    if k == "points":
        return f'<div class="vis"><p class="vis-title">{E(v[1])}</p><ul class="pts">' + "".join(f"<li>{termline(x)}</li>" for x in v[2]) + "</ul></div>"
    if k == "table":
        return f'<div class="vis tbl"><table><caption>{E(v[1])}</caption><thead><tr>' + "".join(f'<th scope="col">{E(h)}</th>' for h in v[2]) + "</tr></thead><tbody>" + \
            "".join("<tr>" + "".join((f'<th scope="row">{E(x)}</th>' if i == 0 else f"<td>{E(x)}</td>") for i, x in enumerate(r)) + "</tr>" for r in v[3]) + "</tbody></table></div>"
    if k == "nest":
        return f'<div class="vis"><p class="vis-title">{E(v[1])}</p><div class="nest">' + "".join(
            f'<div class="cav"><p class="cav-name">{E(n)}</p><ul>' + "".join(f"<li>{E(s)}</li>" for s in subs) + "</ul></div>" for n, subs in v[2]) + "</div></div>"
    if k == "quad":
        return visual(("table", "The four quadrants", ["Quadrant", "Key organs"], [["Right upper (RUQ)", "Liver, gallbladder"], ["Left upper (LUQ)", "Stomach, spleen"], ["Right lower (RLQ)", "Appendix, cecum"], ["Left lower (LLQ)", "Descending and sigmoid colon"]]))
    if k == "grid9":
        cells = [("Right hypochondriac", "Liver, gallbladder"), ("Epigastric", "Stomach"), ("Left hypochondriac", "Spleen"), ("Right lumbar", "Ascending colon"), ("Umbilical", "Small intestine"), ("Left lumbar", "Descending colon"), ("Right iliac (inguinal)", "Cecum, appendix"), ("Hypogastric", "Urinary bladder"), ("Left iliac (inguinal)", "Sigmoid colon")]
        return '<div class="vis"><p class="vis-title" id="g9t">The nine regions, as you face the patient (the patient\'s right is on your left)</p><ul class="g9" aria-labelledby="g9t">' + "".join(f"<li><strong>{E(a)}</strong><span>{E(b)}</span></li>" for a, b in cells) + "</ul></div>"
    return ""

meta = json.load(open("/home/user/lec/out/meta.json")) if os.path.exists("/home/user/lec/out/meta.json") else {}

secs, nav = [], []
for c in content.C:
    n = c["n"]; sid = f"c{n}"
    nav.append(f'<li><a href="#{sid}" target="_top"><span class="nn">#{n}</span> {E(c["name"])}</a></li>')
    used = set(); body = ""; bterms = bold_terms(c); bused = set()
    for ti, (v, sents) in enumerate(c["teach"]):
        if v[0] != "state": body += visual(v)
        body += "<p>" + bolden(" ".join(glossify(s, used) for s in sents), bterms, bused) + "</p>"
        if n in DIAGRAMS and DIAGRAMS[n][0] == ti: body += DIAGRAMS[n][1]
    m = meta.get(str(n))
    base = m["base"] if m else f"BIO004-L01-C{n:02d}"
    mins = f' &middot; {m["minutes"]} min' if m else ""
    vid = f'''<figure class="video"><video controls preload="metadata" poster="video/{base}-poster.png" aria-describedby="{sid}-vnote">
<source src="video/{base}.mp4" type="video/mp4"><track kind="captions" srclang="en" label="English" src="video/{base}.vtt" default></video>
<figcaption id="{sid}-vnote">Video lecture{mins}. Captions are on by default. The written lecture below matches the narration word for word.</figcaption></figure>'''
    qs = ""
    for qi, q in enumerate(c["questions"]):
        qid = f"{sid}q{qi}"; L = "ABCD"
        opts = "".join(f'<div class="opt"><input type="radio" name="{qid}" id="{qid}o{i}" value="{i}"><label for="{qid}o{i}"><span class="L">{L[i]}</span> {E(o)}</label></div>' for i, o in enumerate(q["opts"]))
        expl = "".join(f'<li class="{"ok" if i == q["ans"] else "no"}"><strong>{L[i]}. {"Correct" if i == q["ans"] else "Incorrect"}.</strong> {E(re.sub(r"^Correct\. ", "", q["why"][i]))}</li>' for i in range(4))
        qs += f'''<div class="q" data-ans="{q["ans"]}"><fieldset><legend><span class="qmeta">Practice question {qi+1} of 2 &middot; DOK {q["dok"]}</span>{E(q["stem"])}</legend>{opts}</fieldset>
<button type="button" class="btn check" aria-controls="{qid}fb">Check my answer</button>
<div class="fb" id="{qid}fb" aria-live="polite"></div>
<div class="expl" hidden><p class="tip"><span>How to work it</span>{E(q["tip"])}</p><ul class="why">{expl}</ul></div></div>'''
    secs.append(f'''<section class="comp" id="{sid}" aria-labelledby="{sid}h"><p class="eyebrow">Competency #{n}</p><h2 id="{sid}h">{E(c["name"])}</h2>
<div class="goal"><p class="goal-l">You should be able to</p><p>{E(c["statement"])}</p></div>{vid}
<h3>The lecture</h3>{body}<h3>Practice and study the answers</h3>{qs}<p class="top"><a href="#main" target="_top">Back to the top</a></p></section>''')

L = content.LESSON
PAGE = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>L01 Lecture: The Language of Anatomy · BIO 004 Human Anatomy</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@500;700&family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
:root{{--navy:#0B1530;--navy-d:#060A18;--tint:#ECEFF4;--gold:#B8924A;--terra-d:#8B3A2E;--maroon:#8B3A2E;--maroon-h:#6E2D24;--off:#FAFAF9;--gray:#4A5A63;--line:#DCE0E6}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--off);color:var(--navy);font:16px/1.6 "Plus Jakarta Sans",system-ui,sans-serif}}
a{{color:var(--maroon)}} a:hover{{color:var(--maroon-h)}}
.skip{{position:absolute;left:-999px;top:0;background:var(--navy);color:#fff;padding:10px 16px;z-index:9}} .skip:focus{{left:12px;top:12px}}
:focus-visible{{outline:3px solid var(--maroon);outline-offset:3px}}
.wrap{{max-width:900px;margin:0 auto;padding:0 24px}}
header.hero{{text-align:center;padding:72px 24px 40px}}
.sq{{width:22px;height:22px;background:var(--navy);margin:0 auto 22px}}
.eyebrow{{font:700 12px/1.4 "DM Sans",sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--terra-d);margin:0 0 8px}}
h1{{font-weight:800;font-size:clamp(28px,4vw,40px);line-height:1.12;margin:0 0 14px}}
.tag{{font-size:17px;color:var(--gray);margin:0 auto 20px;max-width:640px}}
.how{{font:15px/1.6 "Plus Jakarta Sans",sans-serif;color:var(--gray);max-width:660px;margin:0 auto}}
nav.toc{{padding-top:18px;margin:10px 0 36px}}
nav.toc h2{{font-size:20px;color:var(--terra-d);font-weight:600;margin:0 0 10px}}
nav.toc ol{{list-style:none;padding:0;margin:0;columns:2;column-gap:32px}}
nav.toc li{{margin:0 0 6px;break-inside:avoid}} .nn{{font-weight:800;color:var(--maroon);display:inline-block;min-width:38px}}
.comp{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:26px 30px;margin:0 0 28px;box-shadow:0 1px 3px rgba(0,0,0,.08)}}
.comp h2{{font-size:24px;font-weight:800;margin:0 0 16px;line-height:1.2}}
.comp h3{{font-size:18px;font-weight:600;color:var(--terra-d);margin:24px 0 8px}}
.goal{{border:1px solid var(--line);border-radius:10px;padding:12px 18px;margin:0 0 22px}} .goal p{{margin:0}}
.goal-l{{font:700 12px "DM Sans";letter-spacing:.12em;text-transform:uppercase;color:var(--terra-d)}}
.goal p+p{{font-weight:600}}
.video{{margin:0 0 8px}} video{{width:100%;border-radius:8px;background:var(--navy-d);display:block}}
figcaption{{font-size:14px;color:var(--gray);margin-top:6px}}
.vis{{border:1px solid var(--line);border-radius:10px;padding:16px 20px;margin:18px 0}}
.vis-title,caption{{font-weight:700;color:var(--terra-d);text-align:left;margin:0 0 8px}}
.pts{{margin:0;padding-left:20px}} .pts li{{margin:4px 0}} .pts strong{{color:var(--maroon)}}
.tbl{{overflow-x:auto}} table{{border-collapse:collapse;width:100%;font-size:14.5px}}
th,td{{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top}}
thead th{{background:var(--navy);color:#fff}} tbody th{{color:var(--maroon)}}
.nest{{display:grid;grid-template-columns:1fr 1fr;gap:14px}} .cav{{border:1px solid var(--navy);border-radius:10px;padding:10px 14px}}
.cav-name{{font-weight:800;margin:0 0 4px}} .cav ul{{margin:0;padding-left:18px}}
.g9{{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(3,1fr);border:2px solid var(--navy)}}
.g9 li{{border:1px solid var(--maroon);padding:8px;text-align:center;font-size:14px;line-height:1.3}} .g9 span{{display:block;color:var(--gray)}}
.term{{position:relative;display:inline}}
.term-btn{{font:inherit;font-weight:700;color:inherit;background:none;border:0;padding:0;border-bottom:2px dotted var(--maroon);cursor:help}}
.term-def{{display:none;position:absolute;left:0;top:1.6em;z-index:5;width:min(300px,70vw);background:var(--navy);color:#fff;font-size:15px;line-height:1.45;padding:10px 12px;border-radius:8px;box-shadow:0 8px 16px rgba(0,0,0,.10)}}
.term:hover .term-def,.term-btn:focus+.term-def,.term-btn[aria-expanded="true"]+.term-def{{display:block}}
.q{{border:1px solid var(--line);border-radius:10px;padding:20px 22px;margin:16px 0}}
fieldset{{border:0;margin:0;padding:0}} legend{{font-weight:600;margin-bottom:12px;padding:0}}
.qmeta{{display:block;font:700 12px "DM Sans";letter-spacing:.12em;text-transform:uppercase;color:var(--terra-d);margin-bottom:6px}}
.opt{{display:flex;gap:10px;align-items:flex-start;margin:8px 0}} .opt input{{margin-top:7px;width:18px;height:18px;flex:none}}
.opt label{{cursor:pointer}} .L{{font-weight:800;color:var(--maroon)}}
.btn{{font:700 16px "Plus Jakarta Sans";background:var(--maroon);color:#fff;border:0;border-radius:8px;padding:11px 20px;cursor:pointer;margin-top:8px}}
.btn:hover{{background:var(--maroon-h)}}
.fb{{font-weight:700;margin-top:10px}}
.tip{{font-size:15px;border:1px solid var(--maroon);border-radius:8px;padding:12px 16px}}
.tip span{{display:block;font:700 12px "DM Sans";letter-spacing:.12em;text-transform:uppercase;color:var(--terra-d)}}
.why{{padding-left:0;list-style:none;font-size:15px}} .why li{{padding:8px 12px;margin:6px 0;border:1px solid var(--line);border-radius:8px}}
.why li.ok{{border-color:var(--navy);background:var(--tint)}} .why li.no{{border-style:dashed;border-color:var(--maroon)}}
.dgm{{margin:18px 0;border:1px solid var(--line);border-radius:10px;padding:14px}} .dgm svg{{width:100%;height:auto;display:block}} .dgm figcaption{{font-size:13.5px;color:var(--gray);margin-top:8px}}
.top{{font-size:14px;margin:22px 0 0}}
footer{{text-align:center;color:var(--gray);font-size:15px;padding:10px 24px 60px}}
@media (max-width:640px){{nav.toc ol{{columns:1}} .comp{{padding:24px 18px}} .nest{{grid-template-columns:1fr}} .g9 li{{font-size:13px;padding:6px}}}}
@media (prefers-reduced-motion:reduce){{*{{scroll-behavior:auto!important;transition:none!important}}}}
</style></head>
<body id="bio004-l01-lecture">
<a class="skip" href="#main">Skip to the lecture</a>
<header class="hero"><div class="sq" aria-hidden="true"></div><p class="eyebrow">BIO 004 Human Anatomy &middot; Lecture {L["code"]} &middot; {E(L["date"])}</p>
<h1>{E(L["title"])}</h1><p class="tag">Ten competencies. For each one: the competency, the lecture, and two practice questions with every answer explained.</p>
<p class="how">Watch the video for a competency or read the lecture under it; they say the same thing. Then try both practice questions before you check. Read why every wrong answer is wrong, not just why the right one is right. That is how to study practice questions.</p></header>
<main id="main" class="wrap" tabindex="-1">
<nav class="toc" aria-label="Competencies in this lecture"><h2>Competencies 1 to 10</h2><ol>{"".join(nav)}</ol></nav>
{"".join(secs)}
</main>
<footer><p>Dr. Sharilyn Rennie &middot; BIO 004 Human Anatomy &middot; Solano Community College &middot; Spring 2027. Covered on {E(L["exam"])}.</p>
<p><a href="../course-map.html" target="_top">Course map</a> &middot; <a href="../learning-guide.html" target="_top">Learning Guide</a> &middot; <a href="../BIO004-M1-Slides-Foundations-Student.html" target="_top">Foundations slides</a></p></footer>
<script>
document.querySelectorAll('.term-btn').forEach(b=>{{b.addEventListener('click',()=>{{const o=b.getAttribute('aria-expanded')==='true';document.querySelectorAll('.term-btn[aria-expanded="true"]').forEach(x=>x.setAttribute('aria-expanded','false'));b.setAttribute('aria-expanded',String(!o));}});b.addEventListener('keydown',e=>{{if(e.key==='Escape'){{b.setAttribute('aria-expanded','false');}}}});}});
document.addEventListener('click',e=>{{if(!e.target.closest('.term'))document.querySelectorAll('.term-btn[aria-expanded="true"]').forEach(x=>x.setAttribute('aria-expanded','false'));}});
document.querySelectorAll('.q').forEach(q=>{{const btn=q.querySelector('.check'),fb=q.querySelector('.fb'),ex=q.querySelector('.expl'),ans=q.dataset.ans,L='ABCD';
 btn.addEventListener('click',()=>{{const s=q.querySelector('input:checked');if(!s){{fb.textContent='Choose an answer first.';return;}}
  fb.textContent=(s.value===ans?'Correct. ':'Not quite. The correct answer is '+L[ans]+'. ')+'Read the explanation for every choice below.';ex.hidden=false;btn.setAttribute('aria-expanded','true');}});}});
</script>
<script>(function(){{function send(){{parent.postMessage({{type:'resize',id:document.body.id||location.pathname,height:document.documentElement.scrollHeight}},'*')}}new ResizeObserver(send).observe(document.body);addEventListener('load',send);addEventListener('resize',send)}})();</script>
</body></html>'''
os.makedirs("/home/user/lec/site", exist_ok=True)
open("/home/user/lec/site/l01-lecture.html", "w").write(PAGE)
print("ok", len(PAGE), "em dashes:", PAGE.count("—"))
