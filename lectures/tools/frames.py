"""HTML templates for the L01 lecture video frames (1920x1080).
Matches Dr. Rennie's walkthrough slides: white slide, off-white header strip,
rust number, dark navy text, gold accents. No sage, no cream."""
import html

E = html.escape
EYEBROW = "BIO 004 Human Anatomy &middot; L01 &middot; The Language of Anatomy"

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Lora:ital,wght@1,500&family=DM+Sans:wght@600;700&display=block');
*{box-sizing:border-box;margin:0;padding:0}
:root{--navy:#0B1530;--navy-d:#060A18;--tint:#ECEFF4;--gold:#B8924A;--rust:#8B3A2E;--terra-d:#A0522D;--off:#FAFAF9;--gray:#4A5A63}
html,body{width:1920px;height:1080px;overflow:hidden;background:#fff;color:var(--navy);font-family:"Plus Jakarta Sans",system-ui,sans-serif}
.hdr{height:150px;background:var(--off);border-bottom:1px solid #E3E6EA;display:flex;align-items:center;gap:36px;padding:0 90px}
.num{font-size:84px;font-weight:800;color:var(--rust);letter-spacing:-2px;min-width:120px}
.eb{font-family:"DM Sans",sans-serif;font-size:20px;font-weight:700;letter-spacing:3px;text-transform:uppercase;color:var(--terra-d)}
.ttl{font-size:46px;font-weight:800;margin-top:6px;letter-spacing:-.5px}
.meta{margin-left:auto;font-family:"DM Sans";font-size:20px;font-weight:700;letter-spacing:2px;text-transform:uppercase;color:var(--rust);text-align:right}
.body{position:absolute;top:150px;left:0;right:0;bottom:70px;padding:56px 90px 0}
.ft{position:absolute;bottom:0;left:0;right:0;height:70px;display:flex;align-items:center;justify-content:space-between;padding:0 90px;font-size:20px;color:var(--gray);border-top:1px solid #E3E6EA}
.ft b{color:var(--navy);font-weight:700}
.sub{font-size:30px;font-weight:700;color:var(--terra-d);margin-bottom:30px}
.pts{display:grid;gap:18px}
.pt{background:#fff;border:1px solid #DCE0E6;border-left:6px solid var(--gold);border-radius:10px;padding:20px 30px;font-size:34px;line-height:1.3;box-shadow:0 1px 3px rgba(0,0,0,.08)}
.pt b{color:var(--rust);font-weight:800}
.pts.many .pt{font-size:29px;padding:13px 26px}
.pts.cols{grid-template-columns:1fr 1fr}
table{border-collapse:collapse;width:100%;font-size:31px;line-height:1.25}
th{text-align:left;background:var(--navy);color:#fff;font-weight:700;padding:16px 22px}
td{border-bottom:1px solid #DCE0E6;padding:14px 22px;vertical-align:top}
td:first-child{font-weight:800;color:var(--rust)}
table.dense{font-size:28px} table.dense td{padding:10px 22px}
.cover{position:absolute;inset:0;background:var(--navy-d);color:#fff;padding:120px 140px;display:flex;flex-direction:column;justify-content:center}
.cover .eb{color:var(--gold)}
.cover h1{font-size:110px;font-weight:800;letter-spacing:-2px;margin:24px 0 12px}
.cover h2{font-size:52px;font-weight:600;color:#fff;margin-bottom:46px}
.rule{width:140px;height:8px;background:var(--rust);margin-bottom:46px}
.cover .lbl{font-family:"DM Sans";font-size:24px;letter-spacing:3px;text-transform:uppercase;color:var(--gold);font-weight:700;margin-bottom:14px}
.cover .stmt{font-family:Lora,serif;font-style:italic;font-size:44px;line-height:1.4;max-width:1500px;color:#F2F4F8}
.cover .by{position:absolute;bottom:70px;left:140px;font-size:24px;color:#C9D0DC}
.stem{font-size:38px;line-height:1.35;font-weight:600;margin-bottom:34px;max-width:1700px}
.opts{display:grid;gap:16px}
.opt{display:flex;align-items:flex-start;gap:24px;border:2px solid #DCE0E6;border-radius:12px;padding:16px 26px;font-size:32px;line-height:1.3;background:#fff}
.opt .L{flex:0 0 52px;height:52px;border-radius:50%;background:var(--tint);color:var(--navy);font-weight:800;display:flex;align-items:center;justify-content:center;font-size:28px}
.opt.dim{opacity:.38}
.cmp .stem{font-size:33px;margin-bottom:22px}.cmp .opts{gap:10px}.cmp .opt{font-size:27px;padding:9px 22px}.cmp .opt .L{flex-basis:42px;height:42px;font-size:23px}.cmp .why,.cmp .tipbox{margin-top:18px;font-size:28px}
.opt.right{border-color:var(--navy);background:var(--tint)}
.opt.right .L{background:var(--navy);color:#fff}
.opt.wrong{border-color:var(--rust);border-style:dashed}
.opt.wrong .L{background:var(--rust);color:#fff}
.tag{margin-left:auto;font-family:"DM Sans";font-size:20px;font-weight:700;letter-spacing:2px;text-transform:uppercase;padding:6px 14px;border-radius:999px;white-space:nowrap;align-self:center}
.tag.r{background:var(--navy);color:#fff}.tag.w{background:var(--rust);color:#fff}
.why{margin-top:26px;font-size:30px;line-height:1.38;border-left:6px solid var(--gold);padding:8px 0 8px 26px;max-width:1700px}
.why b{color:var(--rust)}
.pause{position:absolute;right:90px;top:40px;background:var(--rust);color:#fff;font-weight:800;font-size:30px;padding:16px 30px;border-radius:999px}
.tipbox{margin-top:26px;border:2px solid var(--gold);border-radius:12px;padding:22px 30px;font-family:Lora,serif;font-style:italic;font-size:32px;line-height:1.4}
.tipbox span{font-family:"DM Sans";font-style:normal;font-weight:700;letter-spacing:2px;text-transform:uppercase;font-size:20px;color:var(--terra-d);display:block;margin-bottom:6px}
.nest{display:grid;grid-template-columns:1fr 1fr;gap:40px}
.cav{border:3px solid var(--navy);border-radius:18px;padding:24px 30px}
.cav h3{font-size:34px;font-weight:800;margin-bottom:18px}
.cav div{border:2px solid var(--gold);border-radius:12px;padding:14px 20px;margin-bottom:14px;font-size:28px;line-height:1.3}
.cav div.dia{border:0;border-top:5px dashed var(--rust);border-radius:0;padding:8px 0 0;color:var(--rust);font-weight:800;text-align:center}
.grid{display:flex;gap:70px;align-items:flex-start}
.g9{display:grid;grid-template-columns:repeat(3,300px);grid-template-rows:repeat(3,190px);border:4px solid var(--navy)}
.g9 div{border:2px solid var(--rust);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font-size:25px;font-weight:700;padding:8px;line-height:1.2}
.g9 div small{font-weight:500;color:var(--gray);font-size:22px;margin-top:6px}
.g4{display:grid;grid-template-columns:repeat(2,420px);grid-template-rows:repeat(2,270px);border:4px solid var(--navy)}
.g4 div{border:2px solid var(--rust);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font-size:32px;font-weight:800;padding:10px}
.g4 div small{font-weight:500;color:var(--gray);font-size:27px;margin-top:8px}
.side{font-size:28px;line-height:1.45;max-width:640px}
.side p{margin-bottom:18px}.side b{color:var(--rust)}
.cap{font-family:"DM Sans";font-size:20px;letter-spacing:2px;text-transform:uppercase;color:var(--terra-d);font-weight:700;margin-bottom:14px}
"""

def page(num, title, meta, inner):
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="hdr"><div class="num">{num}</div><div><div class="eb">{EYEBROW}</div><div class="ttl">{E(title)}</div></div><div class="meta">{meta}</div></div>
<div class="body">{inner}</div>
<div class="ft"><span><b>Dr. Sharilyn Rennie</b> &middot; Solano Community College &middot; Spring 2027</span><span>Lecture L01 &middot; Wed Jan 20</span></div>
</body></html>"""

def term_line(s):
    if "|" in s:
        t, d = s.split("|", 1)
        return f"<b>{E(t)}</b>: {E(d)}"
    return E(s)

def cover(c):
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="cover"><div class="eb">{EYEBROW}</div><h1>Competency #{c['n']}</h1><h2>{E(c['name'])}</h2><div class="rule"></div>
<div class="lbl">You should be able to</div><div class="stmt">{E(c['statement'])}</div>
<div class="by">Dr. Sharilyn Rennie &middot; BIO 004 Human Anatomy &middot; Solano Community College</div></div></body></html>"""

def points(c, title, lines):
    cls = "pts many" if len(lines) > 6 else "pts"
    if len(lines) > 7: cls += " cols"
    inner = f'<div class="sub">{E(title)}</div><div class="{cls}">' + "".join(f'<div class="pt">{term_line(l)}</div>' for l in lines) + "</div>"
    return page(f"#{c['n']}", c["name"], "Teach", inner)

def table(c, title, head, rows):
    dense = " class=\"dense\"" if len(rows) > 6 else ""
    inner = f'<div class="sub">{E(title)}</div><table{dense}><thead><tr>' + "".join(f"<th>{E(h)}</th>" for h in head) + "</tr></thead><tbody>" + \
        "".join("<tr>" + "".join(f"<td>{E(x)}</td>" for x in r) + "</tr>" for r in rows) + "</tbody></table>"
    return page(f"#{c['n']}", c["name"], "Teach", inner)

def nest(c, title, levels):
    cols = ""
    for name, subs in levels:
        cols += f'<div class="cav"><h3>{E(name)}</h3>' + "".join(
            f'<div class="dia">{E(s)}</div>' if s == "Diaphragm" else f"<div>{E(s)}</div>" for s in subs) + "</div>"
    inner = f'<div class="sub">{E(title)}</div><div class="nest">{cols}</div>'
    return page(f"#{c['n']}", c["name"], "Teach", inner)

def quad(c):
    inner = """<div class="sub">The four quadrants (patient's right is on your left)</div><div class="grid">
<div class="g4"><div>Right upper (RUQ)<small>Liver, gallbladder</small></div><div>Left upper (LUQ)<small>Stomach, spleen</small></div>
<div>Right lower (RLQ)<small>Appendix, cecum</small></div><div>Left lower (LLQ)<small>Descending and sigmoid colon</small></div></div>
<div class="side"><div class="cap">Two planes draw it</div><p><b>Median plane</b>: vertical, down the midline.</p><p><b>Transverse plane</b>: horizontal, through the umbilicus.</p><p>Quadrants are the quick clinical shorthand.</p></div></div>"""
    return page(f"#{c['n']}", c["name"], "Teach", inner)

def grid9(c):
    cells = [("Right hypochondriac", "Liver, gallbladder"), ("Epigastric", "Stomach"), ("Left hypochondriac", "Spleen"),
             ("Right lumbar", "Ascending colon"), ("Umbilical", "Small intestine"), ("Left lumbar", "Descending colon"),
             ("Right iliac (inguinal)", "Cecum, appendix"), ("Hypogastric", "Urinary bladder"), ("Left iliac (inguinal)", "Sigmoid colon")]
    g = "".join(f"<div>{E(a)}<small>{E(b)}</small></div>" for a, b in cells)
    inner = f"""<div class="sub">The nine regions (patient's right is on your left)</div><div class="grid"><div class="g9">{g}</div>
<div class="side"><div class="cap">Four planes draw it</div><p><b>Two vertical</b>: the right and left midclavicular planes.</p>
<p><b>Upper horizontal</b>: the subcostal plane, just below the ribs.</p><p><b>Lower horizontal</b>: across the tops of the hip bones, at the iliac tubercles.</p></div></div>"""
    return page(f"#{c['n']}", c["name"], "Teach", inner)

def question(c, qi, q, mode, focus=None):
    """mode: ask | tip | reveal (focus = option index being explained)"""
    L = "ABCD"
    opts = ""
    for i, o in enumerate(q["opts"]):
        cls, tag = "opt", ""
        if mode == "reveal":
            if i == focus:
                if i == q["ans"]:
                    cls += " right"; tag = '<span class="tag r">Correct</span>'
                else:
                    cls += " wrong"; tag = '<span class="tag w">Not this one</span>'
            elif i == q["ans"]:
                cls += " right"
            else:
                cls += " dim"
        opts += f'<div class="{cls}"><span class="L">{L[i]}</span><span>{E(o)}</span>{tag}</div>'
    extra = ""
    if mode == "tip":
        extra = f'<div class="tipbox"><span>How to work it</span>{E(q["tip"])}</div>'
    if mode == "reveal":
        head = "Why it is right" if focus == q["ans"] else f"Why not {L[focus]}"
        extra = f'<div class="why"><b>{head}.</b> {E(q["why"][focus])}</div>'
    pause = '<div class="pause">Pause and choose your answer</div>' if mode == "ask" else ""
    inner = f'<div class="{"cmp" if mode!="ask" else ""}">{pause}<div class="sub">Practice question {qi+1} of 2 &middot; DOK {q["dok"]}</div><div class="stem">{E(q["stem"])}</div><div class="opts">{opts}</div>{extra}</div>'
    return page(f"#{c['n']}", c["name"], "Practice", inner)
