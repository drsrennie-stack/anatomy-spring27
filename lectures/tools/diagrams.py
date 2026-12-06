"""Inline SVG diagrams for the L01 lecture page. Navy, maroon, gray only.
Each entry: competency number -> (teach index to place after, svg html)."""

NAVY, MAR, GRAY, TINT, LINE = "#0B1530", "#8B3A2E", "#4A5A63", "#ECEFF4", "#C9D0DC"
FONT = 'font-family="Plus Jakarta Sans, system-ui, sans-serif"'

def fig(svg, cap):
    return f'<figure class="dgm">{svg}<figcaption>{cap}</figcaption></figure>'

def levels():
    items = [("Chemical", "atoms and molecules", "water, DNA"), ("Cellular", "cells", "a smooth muscle cell"),
             ("Tissue", "similar cells", "smooth muscle"), ("Organ", "2 or more tissues", "the stomach"),
             ("Organ system", "related organs", "digestive system"), ("Organismal", "all systems", "the whole person")]
    w, gap, x0 = 144, 18, 4
    g = ""
    for i, (a, b, c) in enumerate(items):
        x = x0 + i * (w + gap)
        g += f'<rect x="{x}" y="10" width="{w}" height="92" rx="10" fill="#fff" stroke="{NAVY}" stroke-width="1.5"/>'
        g += f'<text x="{x+w/2}" y="40" text-anchor="middle" font-size="15" font-weight="800" fill="{MAR}">{a}</text>'
        g += f'<text x="{x+w/2}" y="62" text-anchor="middle" font-size="12.5" fill="{NAVY}">{b}</text>'
        g += f'<text x="{x+w/2}" y="84" text-anchor="middle" font-size="11" fill="{GRAY}">{c}</text>'
        if i < 5:
            ax = x + w + 2
            g += f'<path d="M{ax} 56 h{gap-6}" stroke="{MAR}" stroke-width="2" marker-end="url(#ah)"/>'
    svg = f'''<svg viewBox="0 0 960 118" role="img" aria-labelledby="dl1t dl1d" {FONT}><title id="dl1t">Levels of structural organization flow chart</title>
<desc id="dl1d">Six boxes in order, each built from the one before: chemical (atoms and molecules), cellular, tissue, organ, organ system, organismal.</desc>
<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{MAR}"/></marker></defs>{g}</svg>'''
    return fig(svg, "Each level is made of the level to its left. Read it left to right as \"is built into.\"")

def cavities():
    def box(x, y, w, h, t, sub="", strong=False):
        s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{TINT if strong else "#fff"}" stroke="{NAVY}" stroke-width="1.5"/>'
        s += f'<text x="{x+w/2}" y="{y+(20 if sub else h/2+5)}" text-anchor="middle" font-size="13.5" font-weight="800" fill="{NAVY}">{t}</text>'
        if sub: s += f'<text x="{x+w/2}" y="{y+38}" text-anchor="middle" font-size="12" fill="{GRAY}">{sub}</text>'
        return s
    def ln(x1, y1, x2, y2): return f'<path d="M{x1} {y1} V{(y1+y2)/2} H{x2} V{y2}" fill="none" stroke="{MAR}" stroke-width="1.5"/>'
    g = box(350, 6, 200, 34, "Body cavities", strong=True)
    g += ln(450, 40, 170, 66) + ln(450, 40, 620, 66)
    g += box(70, 66, 200, 34, "Dorsal (posterior)", strong=True) + box(520, 66, 200, 34, "Ventral (anterior)", strong=True)
    g += ln(170, 100, 110, 126) + ln(170, 100, 235, 126)
    g += box(40, 126, 140, 48, "Cranial", "brain") + box(190, 126, 150, 48, "Vertebral", "spinal cord")
    g += ln(620, 100, 470, 126) + ln(620, 100, 770, 126)
    g += box(390, 126, 160, 34, "Thoracic") + box(680, 126, 180, 34, "Abdominopelvic")
    g += f'<text x="620" y="152" text-anchor="middle" font-size="12" font-weight="800" fill="{MAR}">diaphragm</text><path d="M560 143 h120" stroke="{MAR}" stroke-width="2" stroke-dasharray="5 4"/>'
    g += ln(470, 160, 410, 186) + ln(470, 160, 530, 186)
    g += box(350, 186, 120, 48, "Pleural (2)", "each lung") + box(478, 186, 120, 48, "Mediastinum", "between lungs")
    g += ln(538, 234, 538, 252) + box(470, 252, 136, 48, "Pericardial", "heart")
    g += ln(770, 160, 715, 186) + ln(770, 160, 830, 186)
    g += box(650, 186, 130, 48, "Abdominal", "stomach, liver") + box(788, 186, 104, 48, "Pelvic", "bladder")
    svg = f'''<svg viewBox="0 0 900 306" role="img" aria-labelledby="dl6t dl6d" {FONT}><title id="dl6t">Body cavities tree</title>
<desc id="dl6d">Body cavities divide into dorsal and ventral. Dorsal: cranial (brain) and vertebral (spinal cord). Ventral: thoracic and abdominopelvic, separated by the diaphragm. Thoracic: two pleural cavities and the mediastinum, which contains the pericardial cavity. Abdominopelvic: abdominal and pelvic.</desc>{g}</svg>'''
    return fig(svg, "Read down the tree. Every cavity sits inside the one above it. The pericardial cavity is inside the mediastinum; the pleural cavities are beside it.")

def serous():
    g = f'<rect x="20" y="20" width="400" height="260" rx="30" fill="#fff" stroke="{NAVY}" stroke-width="10"/>'
    g += f'<rect x="26.5" y="26.5" width="387" height="247" rx="25" fill="{TINT}" stroke="{MAR}" stroke-width="3"/>'
    g += f'<rect x="58" y="58" width="324" height="184" rx="16" fill="#fff" stroke="{MAR}" stroke-width="3"/>'
    g += f'<rect x="64" y="64" width="312" height="172" rx="13" fill="{GRAY}" opacity=".85"/>'
    g += f'<text x="220" y="156" text-anchor="middle" font-size="22" font-weight="800" fill="#fff">ORGAN</text>'
    for px, py, t, ty in [(425, 70, "Body wall", 60), (413, 110, "Parietal layer: lines the wall", 110), (398, 160, "Serous cavity: thin film of serous fluid", 160), (382, 210, "Visceral layer: covers the organ", 210)]:
        g += f'<path d="M{px} {py} L470 {ty}" stroke="{NAVY}" stroke-width="1.2"/><circle cx="{px}" cy="{py}" r="3.5" fill="{NAVY}"/>'
        g += f'<text x="478" y="{ty+5}" font-size="15" font-weight="700" fill="{NAVY}">{t}</text>'
    g += f'<path d="M455 300 H40" stroke="{MAR}" stroke-width="2.5" marker-end="url(#ah7)"/><text x="470" y="305" font-size="14" fill="{MAR}" font-weight="700">needle path: parietal, then cavity, then visceral</text>'
    svg = f'''<svg viewBox="0 0 900 320" role="img" aria-labelledby="dl7t dl7d" {FONT}><title id="dl7t">Serous membrane layers</title>
<desc id="dl7d">From outside in: the body wall, the parietal layer lining it, the thin serous cavity with serous fluid, the visceral layer on the organ, then the organ.</desc>
<defs><marker id="ah7" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{MAR}"/></marker></defs>{g}</svg>'''
    return fig(svg, "The same four layers in every serous membrane. Swap in pleura and lung, pericardium and heart, or peritoneum and an abdominal organ. The gap is drawn wide here; in the body it is only a thin film of fluid.")

def mediastinum():
    g = f'<rect x="150" y="30" width="600" height="300" fill="#fff" stroke="{NAVY}" stroke-width="2"/>'
    g += f'<text x="450" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Superior boundary: thoracic inlet</text>'
    g += f'<text x="450" y="352" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Inferior boundary: diaphragm</text>'
    g += f'<text x="70" y="180" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Sternum</text><text x="70" y="197" text-anchor="middle" font-size="12" fill="{GRAY}">anterior</text>'
    g += f'<text x="830" y="172" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">Vertebral</text><text x="830" y="188" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}">column</text><text x="830" y="204" text-anchor="middle" font-size="12" fill="{GRAY}">posterior</text>'
    g += f'<path d="M150 120 H750" stroke="{MAR}" stroke-width="2" stroke-dasharray="7 5"/><text x="160" y="113" font-size="12" font-weight="700" fill="{MAR}">sternal angle</text><text x="740" y="113" text-anchor="end" font-size="12" font-weight="700" fill="{MAR}">T4/T5 disc</text>'
    g += f'<text x="450" y="70" text-anchor="middle" font-size="16" font-weight="800" fill="{NAVY}">SUPERIOR</text><text x="450" y="92" text-anchor="middle" font-size="12.5" fill="{GRAY}">thymus, aortic arch, superior vena cava, trachea, esophagus</text>'
    g += f'<ellipse cx="420" cy="225" rx="150" ry="95" fill="{TINT}" stroke="{NAVY}" stroke-width="2"/>'
    g += f'<text x="420" y="220" text-anchor="middle" font-size="16" font-weight="800" fill="{NAVY}">MIDDLE</text><text x="420" y="240" text-anchor="middle" font-size="12.5" fill="{GRAY}">heart in its pericardium</text>'
    g += f'<text x="210" y="220" text-anchor="middle" font-size="14" font-weight="800" fill="{NAVY}">ANTERIOR</text><text x="210" y="238" text-anchor="middle" font-size="11.5" fill="{GRAY}">fat, nodes</text>'
    g += f'<text x="660" y="214" text-anchor="middle" font-size="14" font-weight="800" fill="{NAVY}">POSTERIOR</text><text x="660" y="232" text-anchor="middle" font-size="11.5" fill="{GRAY}">esophagus, descending</text><text x="660" y="246" text-anchor="middle" font-size="11.5" fill="{GRAY}">aorta, thoracic duct,</text><text x="660" y="260" text-anchor="middle" font-size="11.5" fill="{GRAY}">azygos vein</text>'
    svg = f'''<svg viewBox="0 0 900 362" role="img" aria-labelledby="dl8t dl8d" {FONT}><title id="dl8t">Mediastinum compartments, side view</title>
<desc id="dl8d">Side view with the sternum on the left and the vertebral column on the right. A line from the sternal angle to the T4 T5 disc separates the superior mediastinum above from the inferior mediastinum below. Below the line, the heart in its pericardium forms the middle compartment, with the anterior compartment in front of it and the posterior compartment behind it.</desc>{g}</svg>'''
    return fig(svg, "Side view, patient facing left. Above the dashed line is superior. Below it, the heart splits the space into anterior, middle and posterior.")

def peritoneum():
    g = f'<ellipse cx="450" cy="170" rx="330" ry="150" fill="#fff" stroke="{NAVY}" stroke-width="10"/>'
    g += f'<path d="M140 170 A310 130 0 0 1 760 170 L700 240 Q450 210 200 240 Z" fill="{TINT}" stroke="{MAR}" stroke-width="3"/>'
    g += f'<circle cx="450" cy="285" r="22" fill="{GRAY}"/><text x="450" y="290" text-anchor="middle" font-size="11" fill="#fff" font-weight="700">spine</text>'
    g += f'<ellipse cx="300" cy="262" rx="38" ry="22" fill="{GRAY}"/><text x="300" y="267" text-anchor="middle" font-size="11.5" fill="#fff" font-weight="700">kidney</text>'
    g += f'<ellipse cx="600" cy="262" rx="38" ry="22" fill="{GRAY}"/><text x="600" y="267" text-anchor="middle" font-size="11.5" fill="#fff" font-weight="700">kidney</text>'
    g += f'<path d="M440 222 C440 190 420 160 430 135 M460 222 C460 190 480 160 470 135" stroke="{MAR}" stroke-width="2.5" fill="none"/>'
    g += f'<circle cx="450" cy="115" r="34" fill="#fff" stroke="{MAR}" stroke-width="3"/><text x="450" y="112" text-anchor="middle" font-size="11.5" font-weight="700" fill="{NAVY}">small</text><text x="450" y="126" text-anchor="middle" font-size="11.5" font-weight="700" fill="{NAVY}">intestine</text>'
    notes = [(820, 70, "Intraperitoneal: wrapped, hanging", 484, 105), (820, 110, "Parietal peritoneum lines the wall", 762, 125),
             (820, 150, "Peritoneal cavity", 690, 180), (820, 190, "Mesentery: double fold to the back wall", 462, 195),
             (820, 230, "Retroperitoneal: behind the peritoneum", 638, 262)]
    for tx, ty, t, px, py in notes:
        g += f'<path d="M{px} {py} L{tx-10} {ty-5}" stroke="{NAVY}" stroke-width="1"/><circle cx="{px}" cy="{py}" r="3" fill="{NAVY}"/><text x="{tx}" y="{ty}" font-size="13" font-weight="700" fill="{NAVY}">{t}</text>'
    svg = f'''<svg viewBox="0 0 1130 330" role="img" aria-labelledby="dl9t dl9d" {FONT}><title id="dl9t">Intraperitoneal and retroperitoneal organs, cross section</title>
<desc id="dl9d">Cross section of the abdomen. The parietal peritoneum lines the wall and encloses the peritoneal cavity. The small intestine hangs inside the cavity on a mesentery, so it is intraperitoneal. The kidneys sit behind the peritoneum against the back wall beside the spine, so they are retroperitoneal.</desc>{g}</svg>'''
    return fig(svg, "Schematic cross section, anterior at the top. Inside the maroon line is the peritoneal cavity. The kidneys are outside it, behind it.")

DIAGRAMS = {1: (0, levels()), 6: (0, cavities()), 7: (0, serous()), 8: (1, mediastinum()), 9: (0, peritoneum())}
