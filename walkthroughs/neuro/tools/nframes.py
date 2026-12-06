"""Frame renderer (1920x1080 HTML) for the BIO 004 neuro walkthrough videos.
Kinds: title, photo (image or drawn diagram + numbered list), cards (fill-in rows or drawing checklist).
Style: dark navy text, maroon accents, no italics, no bookend bars, thin full borders only."""
import html, base64, os
E = html.escape
NAVY, DEEP, TINT, MAROON, GOLD, GRAY, LINE = "#0B1530", "#060A18", "#ECEFF4", "#8B3A2E", "#B8924A", "#4A5A63", "#DCE0E6"
DECK = {"NT": "Nervous Tissue", "BR": "The Brain", "NV": "Cranial and Spinal Nerves"}
EYEBROW = "BIO 004 Human Anatomy &middot; Module 5 &middot; Walkthrough"

CSS = f"""<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&family=DM+Sans:wght@500;700&display=swap');
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1920px;height:1080px;overflow:hidden;background:#FAFAF9;color:{NAVY};font-family:'Plus Jakarta Sans',Arial,sans-serif;font-style:normal}}
.eb{{font:700 20px 'DM Sans',Arial,sans-serif;letter-spacing:.22em;text-transform:uppercase;color:{MAROON}}}
.hd{{position:absolute;left:80px;top:56px;right:80px}}
h1{{font-size:50px;font-weight:800;letter-spacing:-.01em;margin-top:10px;line-height:1.1}}
.ft{{position:absolute;left:80px;right:80px;bottom:34px;display:flex;justify-content:space-between;font-size:19px;color:{GRAY}}}
.media{{position:absolute;left:80px;top:200px;width:1180px;height:800px;background:#fff;border:1px solid {LINE};border-radius:14px;display:flex;align-items:center;justify-content:center;overflow:hidden}}
.media img{{max-width:100%;max-height:100%;object-fit:contain}}
.list{{position:absolute;left:1300px;top:200px;width:540px;height:800px;overflow:hidden}}
.list ol{{list-style:none;counter-reset:n}}
.list li{{counter-increment:n;display:flex;gap:14px;align-items:center;padding:9px 14px;margin-bottom:7px;border:1px solid transparent;border-radius:10px;font-size:25px;line-height:1.25}}
.list li::before{{content:counter(n);flex:0 0 40px;height:40px;border-radius:50%;border:1px solid {NAVY};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:20px}}
.list li.on{{background:{TINT};border-color:{NAVY};font-weight:800}}
.list li.on::before{{background:{MAROON};border-color:{MAROON};color:#fff}}
.list.tight li{{font-size:21px;padding:6px 12px;margin-bottom:4px}} .list.tight li::before{{flex-basis:34px;height:34px;font-size:17px}}
.banner{{position:absolute;right:80px;top:120px;font-size:26px;font-weight:800;color:#fff;background:{MAROON};padding:10px 22px;border-radius:10px}}
.list li.hide{{color:transparent}} .list li.hide::after{{content:'';position:absolute}}
.list li .ln{{display:inline-block;width:300px;border-bottom:2px solid #9AA3AF;height:26px}}
.cards{{position:absolute;left:80px;right:80px;top:200px}}
.row{{display:grid;grid-template-columns:1fr 1fr;border:1px solid {LINE};border-radius:12px;margin-bottom:12px;background:#fff;font-size:28px;line-height:1.3}}
.row>div{{padding:16px 24px}} .row .a{{border-left:1px solid {LINE};font-weight:700;color:{MAROON}}}
.row.on{{border-color:{NAVY};background:{TINT}}} .row.on .q{{font-weight:800}}
.row .blank{{color:#9AA3AF;font-weight:500}}
.cards.tight .row{{font-size:23px;margin-bottom:8px}} .cards.tight .row>div{{padding:10px 20px}}
.draw li{{list-style:none;border:1px solid {LINE};background:#fff;border-radius:12px;padding:12px 22px;margin-bottom:9px;font-size:26px;display:flex;gap:16px;align-items:center}}
.draw li b{{color:{MAROON};min-width:34px}} .draw li.on{{border-color:{NAVY};background:{TINT};font-weight:700}}
.draw.tight li{{font-size:22px;padding:8px 18px;margin-bottom:6px}}
.note{{font-size:24px;color:{GRAY};margin:0 0 18px}}
</style>"""

def _foot(deck):
    return f'<div class="ft"><span><b>Dr. Sharilyn Rennie</b> &middot; Solano Community College &middot; Spring 2027</span><span>{E(DECK.get(deck, ""))}</span></div>'

def _img(path):
    ext = os.path.splitext(path)[1].lstrip(".").replace("jpg", "jpeg")
    return f'<img alt="" src="data:image/{ext};base64,{base64.b64encode(open(path, "rb").read()).decode()}">'

def title(deck, video_title, subtitle):
    return f"""<!doctype html><html><head><meta charset="utf-8">{CSS}</head><body style="background:{DEEP};color:#fff">
<div style="position:absolute;left:140px;top:300px;right:140px">
<div class="eb" style="color:{GOLD}">{EYEBROW}</div>
<h1 style="font-size:84px;margin-top:24px;color:#fff">{E(video_title)}</h1>
<p style="font-size:32px;margin-top:28px;color:#C9D1DD;max-width:1400px;line-height:1.4">{E(subtitle)}</p>
<p style="font-size:26px;margin-top:70px;color:#fff;font-weight:700">Dr. Sharilyn Rennie</p></div></body></html>"""

def photo(deck, img, name, items, hi, banner, diagram=None):
    media = diagram if diagram else (_img(img) if img else "")
    tight = " tight" if len(items) > 9 else ""
    if banner:  # blank stage: numbers only, words kept out
        lis = "".join('<li><span class="ln"></span></li>' for _ in items)
    else:
        lis = "".join(f'<li class="{"on" if i == hi else ""}">{E(t)}</li>' for i, t in enumerate(items))
    b = f'<div class="banner">{E(banner)}</div>' if banner else ""
    return f"""<!doctype html><html><head><meta charset="utf-8">{CSS}</head><body>
<div class="hd"><div class="eb">{EYEBROW}</div><h1>{E(name)}</h1></div>
<div class="media">{media}</div><div class="list{tight}"><ol>{lis}</ol></div>{b}{_foot(deck)}</body></html>"""

def cards(deck, name, grp, rows, j, shown, draw):
    if draw:
        tight = " tight" if len(rows) > 7 else ""
        lis = "".join(f'<li class="{"on" if i == j else ""}"><b>{i+1}</b>{E((r[1] or r[0]) if isinstance(r, (list, tuple)) else r)}</li>' for i, r in enumerate(rows) if i <= j)
        body = f'<p class="note">Draw it on your drawing sheet. Your drawing must show:</p><ol class="draw{tight}">{lis}</ol>'
    else:
        tight = " tight" if len(rows) > 6 else ""
        out = []
        for i, (q, a) in enumerate(rows):
            if i < j or (i == j and shown): ans = f'<div class="a">{E(a)}</div>'
            else: ans = '<div class="a blank">?</div>'
            out.append(f'<div class="row{" on" if i == j else ""}"><div class="q">{E(q)}</div>{ans}</div>')
        body = f'<div class="{tight.strip()}">' + "".join(out) + "</div>"
        body = f'<div class="cards{tight}">' + "".join(out) + "</div>"
        return f"""<!doctype html><html><head><meta charset="utf-8">{CSS}</head><body>
<div class="hd"><div class="eb">{EYEBROW}</div><h1>{E(name)}</h1></div>{body}{_foot(deck)}</body></html>"""
    return f"""<!doctype html><html><head><meta charset="utf-8">{CSS}</head><body>
<div class="hd"><div class="eb">{EYEBROW}</div><h1>{E(name)}</h1></div><div class="cards">{body}</div>{_foot(deck)}</body></html>"""

# ---------------------------------------------------------------- drawn diagrams
def _mk(n, x, y, tx, ty, on):
    fill, col = (MAROON, "#fff") if on else ("#fff", NAVY)
    stroke = MAROON if on else NAVY
    return (f'<line x1="{tx}" y1="{ty}" x2="{x}" y2="{y}" stroke="{stroke}" stroke-width="{3 if on else 2}"/>'
            f'<circle cx="{x}" cy="{y}" r="5" fill="{stroke}"/>'
            f'<circle cx="{tx}" cy="{ty}" r="26" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
            f'<text x="{tx}" y="{ty+9}" text-anchor="middle" font-size="25" font-weight="800" fill="{col}" font-family="Plus Jakarta Sans,Arial">{n}</text>')

def neuron_svg(hi):
    # markers sit at the tail end of each leader, in white space; the line ends on the structure
    M = [(150, 255, 70, 90), (262, 392, 150, 690), (305, 330, 330, 110), (398, 382, 430, 110),
         (622, 382, 620, 690), (530, 360, 520, 110), (612, 380, 680, 110), (775, 352, 780, 110),
         (868, 352, 900, 110), (940, 410, 900, 690), (1080, 330, 1100, 690)]
    seg = ""
    for x0 in (450, 625, 800):
        seg += f'<rect x="{x0}" y="352" width="160" height="56" rx="26" fill="#F4E9DA" stroke="{NAVY}" stroke-width="2"/>'
    seg += f'<ellipse cx="775" cy="350" rx="22" ry="11" fill="{NAVY}"/>'          # Schwann cell nucleus
    seg += f'<rect x="796" y="346" width="168" height="68" rx="32" fill="none" stroke="{GRAY}" stroke-width="2" stroke-dasharray="7 6"/>'  # endoneurium
    dend = ""
    for (x1, y1, x2, y2) in [(200, 330, 120, 230), (150, 255, 80, 210), (150, 255, 150, 170), (190, 420, 100, 520), (100, 520, 60, 590),
                             (100, 520, 150, 600), (260, 290, 250, 170), (250, 170, 200, 120), (250, 170, 310, 130), (240, 470, 230, 560)]:
        dend += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{NAVY}" stroke-width="9" stroke-linecap="round"/>'
    term = ""
    for dy in (-70, -25, 25, 70):
        term += f'<path d="M985 380 Q1030 380 1070 {380+dy}" stroke="{NAVY}" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="1076" cy="{380+dy}" r="13" fill="{NAVY}"/>'
    nissl = "".join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="5" fill="{MAROON}" transform="rotate({r} {x} {y})"/>'
                    for x, y, r in [(305, 330, 20), (215, 335, -30), (300, 430, 40), (225, 430, 10), (330, 385, 70), (190, 385, 80), (265, 315, 0)])
    body = (f'<path d="M340 340 L415 368 L415 392 L340 420 Z" fill="#DCD3E6" stroke="{NAVY}" stroke-width="2"/>'
            f'<line x1="415" y1="380" x2="985" y2="380" stroke="{NAVY}" stroke-width="10" stroke-linecap="round"/>'
            f'<circle cx="262" cy="380" r="95" fill="#DCD3E6" stroke="{NAVY}" stroke-width="3"/>'
            f'<circle cx="262" cy="385" r="36" fill="#fff" stroke="{NAVY}" stroke-width="3"/><circle cx="262" cy="385" r="10" fill="{NAVY}"/>')
    marks = "".join(_mk(i + 1, *m, on=(i == hi)) for i, m in enumerate(M))
    return f'<svg viewBox="0 0 1160 780" width="1140" height="770" role="img" aria-label="Multipolar neuron diagram">{dend}{body}{nissl}{seg}{term}{marks}</svg>'

def nerve_svg(hi):
    fasc = [(470, 330, 120), (720, 300, 105), (640, 520, 115), (430, 560, 85), (850, 500, 80)]
    out = f'<circle cx="640" cy="420" r="350" fill="#F4E9DA" stroke="{NAVY}" stroke-width="4"/>'
    for (x, y, r) in [(560, 430, 26), (790, 410, 22), (540, 700, 30), (330, 440, 24), (900, 330, 20), (760, 680, 24)]:
        out += f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{int(r*.8)}" fill="#fff" stroke="{GRAY}" stroke-width="2"/>'
    import random; rnd = random.Random(4)
    for (x, y, r) in fasc:
        out += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#E9E1F0" stroke="{MAROON}" stroke-width="7"/>'
        for _ in range(int(r * r / 120)):
            a, d = rnd.random() * 6.283, (rnd.random() ** .5) * (r - 16)
            import math
            out += f'<circle cx="{x + d*math.cos(a):.0f}" cy="{y + d*math.sin(a):.0f}" r="5" fill="#fff" stroke="{NAVY}" stroke-width="1.5"/>'
    M = [(640, 520, 160, 120), (712, 410, 1150, 140), (975, 470, 1180, 620), (560, 430, 150, 740)]
    marks = "".join(_mk(i + 1, *m, on=(i == hi)) for i, m in enumerate(M))
    return f'<svg viewBox="80 40 1160 800" width="1140" height="780" role="img" aria-label="Peripheral nerve cross section diagram">{out}{marks}</svg>'

DIAGRAMS = {"Neuron model": neuron_svg, "Peripheral nerve, cross section": nerve_svg}

def render_frame(deck, f, video_title="", subtitle=""):
    k = f[0]
    if k == "title": return title(deck, video_title, subtitle)
    if k == "photo":
        _, img, name, items, hi, banner = f
        dg = DIAGRAMS.get(name)
        return photo(deck, img, name, items, hi, banner, diagram=dg(hi) if dg else None)
    if k == "cards":
        _, name, grp, rows, j, shown, draw = f
        return cards(deck, name, grp, rows, j, shown, draw)
    raise ValueError(k)
