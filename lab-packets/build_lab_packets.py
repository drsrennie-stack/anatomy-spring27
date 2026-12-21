#!/usr/bin/env python3
"""Spring 2027 BIO 004 lab packets, one per practical exam.
Part A lab structure list (by Spring lab day), Part B charts, Part C lab exam questions.
Sources: Fall 2026 M3/M4/M5 lab packets, module 1 and 2 structure lists, lab sprint pages.
Output: anatomy-spring27/lab-packets/practical-N.html (web) and BIO004-Practical-N-Lab-Packet.pdf"""
import sys, json, csv, copy, pathlib, re
sys.path.insert(0, "/home/user/drsrennie-stack/new-build-bio4-solano/tools")
import make_pdf as M
from bs4 import BeautifulSoup
from weasyprint import HTML

S = "/tmp/claude-0/-home-user/e746e6e4-480e-5c4a-944a-b48af0449800/scratchpad/"
NB = pathlib.Path("/home/user/drsrennie-stack/new-build-bio4-solano")
OUT = pathlib.Path("/home/user/anatomy-spring27/lab-packets"); OUT.mkdir(exist_ok=True)
days = json.load(open(S + "days2.json"))["days"]
# Her call, Nov 28: eye, head and neck muscles move from Practical IV (Apr 12) to Practical V (May 17, with the cranial nerves)
_MOVE = {93, 94, 95, 96}
_a = next(x for x in days if x["date"] == "2027-04-12"); _b = next(x for x in days if x["date"] == "2027-05-17")
_b["labc"] = _b["labc"] + [c for c in _a["labc"] if c[0] in _MOVE]; _a["labc"] = [c for c in _a["labc"] if c[0] not in _MOVE]
SRC = {k: BeautifulSoup(open(NB / f), "lxml") for k, f in {
    "M1": "module-1-structure-list.html", "M2": "module-2-structure-list.html",
    "M3": "BIO004-M3-Lab-Packet.html", "M4": "BIO004-M4-Lab-Packet.html", "M5": "BIO004-M5-Lab-Packet.html"}.items()}
# Her Fall M5 lab packet PDF (uploaded Nov 28) is newer than the repo HTML: it adds the rootlets. Match it.
def _rootlets(doc):
    sec = doc.find(id="peripheral-nerves-lab"); ul = sec.select(".tblock")[0].select_one(".idlist")
    if "Rootlets" not in ul.get_text():
        li = doc.new_tag("li"); li.string = "Rootlets"; ul.append(li)
    t = [c for c in doc.select("#charts .tcard") if c.h3 and c.h3.get_text().startswith("The spinal nerve and its parts")][0]
    if "Rootlets" not in t.get_text():
        t.tbody.insert(0, BeautifulSoup('<table><tr><th scope="row">Rootlets</th><td>The fine bundles that attach to the cord in a row and join to form a root</td><td>Sensory axons (dorsal rootlets) or motor axons (ventral rootlets)</td></tr></table>', "html.parser").tr)
    q = doc.find(string=lambda x: x and "Identify the structure at the pointer: dorsal root, ventral root" in x)
    if q: q.replace_with(q.replace("pointer: dorsal root,", "pointer: rootlets, dorsal root,"))
_rootlets(SRC["M5"])
_sprint = {}
def sprint(name):
    if name not in _sprint: _sprint[name] = BeautifulSoup(open(NB / (name + "-lab-sprint.html")), "lxml")
    return _sprint[name]

ROMAN = ["I", "II", "III", "IV", "V"]
PDATE = {"I": "Monday, February 8", "II": "Wednesday, March 3", "III": "Monday, March 29", "IV": "Wednesday, April 28", "V": "Monday, May 24"}

# ---------- Part A plan: Spring lab date -> list of (source, section id, tblock names or None)
# ("SP", sprint page, [category names] or None) pulls a lab sprint category list.
PLAN = {
 "I": {
  "2027-01-20": [("M1", "intro-anatomy-lab", None), ("SP", "body-cavities", ["Orientation and direction", "Body planes and sections", "Body cavities", "Mediastinum", "Serous membranes and cavities", "Retroperitoneum and abdominopelvic quadrants"])],
  "2027-01-25": [("M1", "epithelial-lab", None)],
  "2027-01-27": [("M1", "connective-lab", None)],
  "2027-02-01": [("M1", "muscle-lab", None), ("M1", "nerve-lab", None), ("M1", "blood-lab", None), ("M3", "blood-lab", None)],
  "2027-02-03": [("M1", "integ-lab", None)],
 },
 "II": {
  "2027-02-10": [("M2", "bone-tissue-lab", None), ("M2", "upper-lab", None)],
  "2027-02-17": [("M2", "lower-lab", None)],
  "2027-02-22": [("M2", "spine-lab", None)],
  "2027-02-24": [("M2", "skull-lab", None)],
  "2027-03-01": [("M2", "joints-lab", None)],
 },
 "III": {
  "2027-03-08": [("M3", "heart-lab", None), ("M3", "vessel-histo", None)],
  "2027-03-10": [("M4", "respiratory-lab", None), ("M3", "back-thorax-lab", ["Thoracic wall", "The diaphragm"])],
  "2027-03-15": [("M3", "muscle-histo", None), ("M3", "back-thorax-lab", ["Anterior thorax"]), ("M3", "upper-limb-lab", ["Arm, anterior compartment", "Arm, posterior compartment"])],
  "2027-03-17": [("M3", "upper-limb-lab", ["Forearm, anterior compartment", "Forearm, posterior compartment", "Hand, intrinsic muscles", "Landmarks and retinacula"])],
  "2027-03-22": [("M3", "back-thorax-lab", ["Superficial back"]), ("M3", "upper-limb-lab", ["Rotator cuff", "Scapulohumeral, other"]), ("M3", "thorax-limb-arteries", None), ("M3", "upper-limb-nerves", None)],
 },
 "IV": {
  "2027-03-31": [("M4", "lower-limb-lab", ["Anterior, medial and lateral thigh", "Gluteal region and posterior thigh"])],
  "2027-04-12": [("M4", "lower-limb-lab", ["The leg", "Nerves and vessels of the lower limb"]), ("M4", "endocrine-lab", ["Locating the glands", "The thyroid and parathyroid glands", "Thyroid tissue, on the slide"])],
  "2027-04-14": [("SP", "abdominal-wall", None), ("M4", "alimentary-lab", None)],
  "2027-04-19": [("M4", "accessory-lab", None), ("M4", "endocrine-lab", ["The adrenal gland", "The endocrine pancreas"])],
  "2027-04-21": [("M4", "abdominal-vessels-lab", None), ("M4", "lymphatic-lab", None)],
 },
 "V": {
  "2027-05-03": [("M5", "urinary-lab", None)],
  "2027-05-05": [("M5", "male-repro-lab", None), ("M5", "female-repro-lab", None)],
  "2027-05-10": [("M5", "brain-lab", None), ("M5", "brainstem-cerebellum-lab", None), ("M5", "meninges-csf-lab", None)],
  "2027-05-12": [("M5", "nervous-tissue-lab", None), ("M5", "spinal-cord-lab", None), ("M5", "peripheral-nerves-lab", None)],
  "2027-05-17": [("M5", "cranial-nerves-lab", None), ("M3", "head-neck", None), ("M4", "anterior-neck-lab", None)],
 },
}

# ---------- Part B charts: (source, [chart h3 titles]) ; prefix match on the h3 text
CHARTS = {
 "I": [("M3", ["The formed elements, part 1", "The formed elements, part 2", "Where the cells come from", "Blood terms"])],
 "II": [],
 "III": [("M3", ["Superficial muscles of the back", "Muscles of the thoracic wall and the diaphragm", "Anterior thoracic muscles", "Rotator cuff and other muscles", "Muscles of the arm", "Anterior forearm", "Posterior forearm", "Intrinsic muscle of the hand"]),
         ("M4", ["The path of air", "The regions of the pharynx", "The cartilages of the larynx", "The two lungs compared", "The diaphragm and its openings"])],
 "IV": [("M4", ["Muscles of the anterior, medial and lateral thigh", "Muscles of the gluteal region", "Muscles of the leg", "Nerves and vessels of the lower limb"]),
        ("M4", ["The endocrine glands"]),
        ("M4", ["The path of food", "The wall of the alimentary canal", "The peritoneum and its folds", "Features of the stomach and intestines", "The salivary glands", "The liver, gallbladder and pancreas", "Blood flow through the liver", "Bile flow", "The branches of the abdominal aorta", "Veins of the abdomen and pelvis", "Fetal remnants in the abdomen", "Lymph, from tissue fluid", "The lymphatic organs", "The lymph node"])],
 "V": [("M5", None), ("M3", ["Muscles of facial expression", "Muscles of mastication"]), ("M4", ["Muscles of the neck", "Vessels of the anterior neck"])],
}
QRNOTE = {"III": "", "IV": "In the app, the lower limb muscles are under Hip, Knee, Ankle, and Toes.", "V": "In the app, the eye muscles are under Eye (Extrinsic)."}
SKIP_CHARTS = {"Interactive Muscle Charts", "Muscle charts"}

# ---------- Part C questions: (source, [question card titles]) ; NEW = written for Spring
QS = {
 "I": [("NEW", None), ("M3", ["Blood"])],
 "II": [("NEW", None)],
 "III": [("M3", ["The heart", "Blood vessels", "Muscle tissue and microanatomy", "Muscles of the back and thorax", "Muscles of the upper extremity", "Nerves of the upper limb"]), ("M4", ["The Respiratory System"])],
 "IV": [("M4", ["Muscles, Nerves and Vessels of the Lower Limb"]), ("M4", ["The Endocrine System", "The Alimentary Canal", "The Accessory Digestive Organs", "Vessels of the Abdomen and Pelvis", "The Lymphatic System"])],
 "V": [("M5", None), ("M3", ["Muscles of the head and neck"]), ("M4", ["The Anterior Neck"])],
}

# New station questions for Practicals I and II, in the style of the Fall packets.
# Lines marked with (sprint) are copied from the Fall lab sprint pages.
NEWQ = {
 "I": [
  ("The language of anatomy and the microscope", [
   "Name the body region at the pointer, using its anatomical term.",
   "Use a directional term to describe where one tagged structure sits in relation to another.",
   "Name the plane that would produce the section shown.",
   "Name the body cavity at the pointer. Is it part of the dorsal or the ventral body cavity?",
   "Name the serous membrane layer at the pointer: parietal or visceral. Which organ or wall does it line?",
   "Name the abdominopelvic region or quadrant at the pointer.",
   "Name a structure that sits in the mediastinum.",
   "Name the part of the microscope at the pointer.",
   "Calculate total magnification."]),
  ("Epithelial tissue", [
   "Identify the epithelial tissue on the slide.",
   "Is it simple or stratified? What shape are the cells at the apical surface?",
   "Name the structure at the pointer: apical surface, basal surface, basement membrane, nucleus, cilia, microvilli, or goblet cell.",
   "Name the cell junction at the pointer.",
   "Which tissues typically contain cilia? What is their function?",
   "Which tissues contain microvilli? What is their function?",
   "Which tissues contain goblet cells? What is their function?",
   "For each epithelial tissue, know its general function and a typical location."]),
  ("Connective tissue and cartilage", [
   "Identify the connective tissue on the slide.",
   "Name the cell or fiber at the pointer.",
   "Identify the nuclei in connective tissue.",
   "Is the cartilage on the slide hyaline, elastic, or fibrocartilage?",
   "For each connective tissue, know the listed structures, function, and location.",
   "Articular cartilage: what type of cartilage is it?",
   "Epiphyseal plate: what type of cartilage is it?"]),
  ("Muscle tissue, nervous tissue, and the formed elements", [
   "Identify the muscle tissue on the slide: skeletal, cardiac, or smooth. Is it voluntary or involuntary?",
   "Name the feature at the pointer that told you which muscle tissue it is.",
   "Distinguish neurons from neuroglia under the microscope.",
   "Identify the formed element at the pointer.",
   "What are the functions of the white blood cells (leukocytes)?",
   "What is the function of erythrocytes?",
   "What is the function of thrombocytes?"]),
  ("The integumentary system", [
   "Name the layer at the pointer: epidermis, dermis, or hypodermis.",
   "Name the stratum of the epidermis at the pointer.",
   "Name the layer of the dermis at the pointer: papillary or reticular.",
   "Name the accessory structure of the skin at the pointer.",
   "Know thick skin from thin skin. Which layer is missing in thin skin?",
   "Name the three structures found within dermal papillae."]),
 ],
 "II": [
  ("Bone tissue and the long bone", [
   "Classify the bone at the station by shape.",
   "Name the part of the long bone at the pointer.",
   "Name the structure of compact or spongy bone at the pointer.",
   "Name the bone cell at the pointer."]),
  ("The pectoral girdle and upper limb", [
   "Name the bone at the station. Is it from the right or the left side?",
   "Name the bone marking at the pointer and the bone it belongs to.",
   "Name the carpal bone at the pointer.",
   "Is the marking at the pointer a projection, a depression, or an opening? Use the bone marking term for it."]),
  ("The pelvic girdle and lower limb", [
   "Name the bone at the station. Is it from the right or the left side?",
   "Name the bone marking at the pointer and the bone it belongs to.",
   "Name the tarsal bone at the pointer.",
   "Name the arch of the foot at the pointer."]),
  ("The vertebral column and thoracic cage", [
   "Name the region the vertebra at the station comes from, and name the feature that told you.",
   "Name the part of the vertebra at the pointer.",
   "Name the part of the sternum at the pointer.",
   "Is the rib at the station a true, false, or floating rib?"]),
  ("The skull", [
   "Name the skull bone at the pointer. Is it a cranial or a facial bone?",
   "Name the bone marking at the pointer and the bone it belongs to.",
   "Name the suture or fontanelle at the pointer.",
   "Name the foramen at the pointer and what passes through it.",
   "Name the paranasal sinus at the pointer.",
   "What structure sits in the hypophyseal fossa?",
   "What three structures travel through the superior orbital fissure?"]),
  ("Joints", [
   "Classify the joint at the station as fibrous, cartilaginous, or synovial.",
   "Name the type of synovial joint.",
   "Classify it by movement: synarthrosis, amphiarthrosis, or diarthrosis.",
   "Name the specific movements that occur there, if any.",
   "Name the ligament, meniscus, or other structure of the knee or shoulder at the pointer."]),
 ],
}

KEEP_ATTR = {"class", "colspan", "rowspan", "scope", "aria-labelledby", "aria-hidden"}
def clean(node):
    n = copy.copy(node)
    for e in [n] + n.find_all(True):
        for a in list(e.attrs):
            if a not in KEEP_ATTR: del e.attrs[a]
    for e in n.select(".comp-line, script, button, svg, .tw, .qrbox"): e.decompose()
    for e in n.find_all("a"): e.unwrap()
    return n

def _walk(node):
    """Section content in document order: whole .tblock elements, plus every other leaf block (asks, fill-ins, notes)."""
    for ch in node.find_all(True, recursive=False):
        cl = ch.get("class") or []
        if "tblock" in cl: yield ("tb", ch)
        elif ch.name in ("h2",) or "comp-line" in cl: continue
        elif ch.find(class_="tblock"): yield from _walk(ch)
        else: yield ("x", ch)

def section_part(src, sid, picks):
    if src == "SP":
        s = sprint(sid); out = []
        for b in s.select(".prep-body"):
            cat = b.find_previous_sibling(class_="prep-cat")
            name = re.sub(r"\s*\d+$", "", cat.get_text(" ", strip=True)) if cat else ""
            if picks and name not in picks: continue
            items = "".join("<li>%s</li>" % li.decode_contents() for li in b.select(".prep-list li"))
            asks = "".join('<p class="ask">%s</p>' % li.decode_contents() for li in b.select(".prep-ask li"))
            out.append('<div class="tblock"><p class="tname"><span class="tick" aria-hidden="true"></span>%s</p><p class="idl">Structures to identify</p><ul class="idlist">%s</ul>%s</div>' % (name, items, asks))
        title = s.title.get_text().split("·")[-1].replace("Lab Sprint", "").strip()
        return title, "", "".join(out)
    sec = SRC[src].find(id=sid)
    title = sec.find("h2").get_text(" ", strip=True)
    out = []; keep = not picks; got = 0
    for kind, e in _walk(sec):
        if kind == "tb":
            nm = e.select_one(".tname").get_text(" ", strip=True)
            keep = (not picks) or nm in picks
            if keep: got += 1; out.append(str(clean(e)))
        elif keep or (not picks):
            # with picks, section-level lines before the first picked block (chap-sub, intro) are left to the full section
            if picks and got == 0: continue
            out.append(str(clean(e)))
    if picks and got != len(picks): raise SystemExit("missing blocks %s %s %s" % (src, sid, picks))
    return title, "", "".join(out)

def chart_cards(src, picks):
    s = SRC[src]; out = []
    cards = [c for c in s.select("#charts .tcard, #blood-charts .tcard") if c.find("h3")]
    if picks is None:
        sel = [c for c in cards if not any(c.h3.get_text(" ", strip=True).startswith(k) for k in SKIP_CHARTS)]
    else:
        sel = []
        for p in picks:
            m = [c for c in cards if c.h3.get_text(" ", strip=True).startswith(p)]
            if not m: raise SystemExit("no chart %s %s" % (src, p))
            sel.append(m[0])
    for c in sel:
        c2 = clean(c)
        c2.h3.name = "h3"; c2["class"] = ["chartcard"]
        out.append(str(c2))
    return out

def q_cards(src, picks, prac):
    if src == "NEW":
        return ['<div class="qcard"><h3>%s</h3><ol class="qlist">%s</ol></div>' % (t, "".join("<li>%s</li>" % q for q in qs)) for t, qs in NEWQ[prac]]
    s = SRC[src]; cards = s.select("#questions .qcard"); out = []
    sel = cards if picks is None else []
    if picks is not None:
        for p in picks:
            m = [c for c in cards if c.h3.get_text(" ", strip=True) == p]
            if not m: raise SystemExit("no qcard %s %s" % (src, p))
            sel.append(m[0])
    for c in sel:
        c2 = clean(c); c2["class"] = ["qcard"]; out.append(str(c2))
    return out

CSS = """@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;700&family=Plus+Jakarta+Sans:wght@300;500;600&display=swap');
:root{--navy:#1B1B1D;--gray:#4A4A4F;--rule:#D4D4D8;--terra:#8B3A2E;--gold:#C9A14A;--maroon:#8B3A2E}
html{background:#FAFAF9}
body{font-family:'Plus Jakarta Sans',system-ui,sans-serif;color:var(--navy);font-size:15px;line-height:1.55;margin:0;-webkit-font-smoothing:antialiased}
.skip{position:absolute;left:-9999px}.skip:focus{left:16px;top:16px;background:#fff;padding:8px 12px;border:2px solid var(--navy);z-index:5}
main{max-width:980px;margin:0 auto;padding:56px 24px 72px}
a{color:var(--navy);text-decoration-color:var(--terra);text-underline-offset:3px}
:focus-visible{outline:3px solid var(--maroon);outline-offset:2px}
.kick{font-size:11.5px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--terra);margin:0 0 12px}
.mark{width:40px;height:40px;background:var(--navy);border-radius:4px;margin:0 0 22px}
h1{font-family:'Plus Jakarta Sans',sans-serif;font-weight:300;font-size:clamp(36px,6vw,58px);line-height:1.03;letter-spacing:-.02em;margin:0 0 14px}
.tagline{font-size:18px;font-weight:300;margin:0 0 6px}.meta{color:var(--gray);margin:0}
hr.thick{width:150px;border:0;border-top:3px solid var(--navy);margin:30px 0}
.labs{list-style:none;margin:0 0 26px;padding:0;border-top:1px solid var(--navy)}
.labs li{display:grid;grid-template-columns:120px 1fr;gap:12px;padding:9px 0;border-bottom:1px solid var(--rule)}
.labs .d{font-weight:500}.labs .c{display:block;color:var(--gray);font-size:13px}
.parts{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;margin:8px 0 0}
.parts div{border-top:2px solid var(--navy);padding-top:10px}.parts div:nth-child(2){border-top-color:var(--terra)}.parts div:nth-child(3){border-top-color:var(--gold)}
.parts b{display:block;font-size:11.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--terra);margin-bottom:4px}
.parts p{margin:0;font-weight:300}
.btns{margin:26px 0 0;display:flex;gap:10px;flex-wrap:wrap}
.btn{display:inline-block;padding:10px 18px;border-radius:4px;background:var(--maroon);color:#fff;text-decoration:none;font-weight:500;border:1px solid var(--maroon)}
.btn:hover{background:#6F2D23}.btn.ghost{background:transparent;color:var(--navy);border-color:var(--navy)}.btn.ghost:hover{background:var(--navy);color:#fff}
.part{margin:64px 0 0}
.part > .kick{margin-bottom:6px}
h2.ph{font-family:'Plus Jakarta Sans',sans-serif;font-weight:300;font-size:34px;letter-spacing:-.02em;margin:0 0 6px;padding-bottom:12px;border-bottom:3px solid var(--navy)}
.lede{font-weight:300;margin:0 0 20px}
.day{margin:34px 0 0}
h3.dh{font-family:'Plus Jakarta Sans',sans-serif;font-weight:500;font-size:21px;margin:0 0 2px}
.dmeta{font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--terra);margin:0 0 4px}
.comps{color:var(--gray);font-size:13px;margin:0 0 12px}
h4.sh{font-family:'Plus Jakarta Sans',sans-serif;font-weight:500;font-size:16px;margin:20px 0 4px;padding-top:8px;border-top:1px solid var(--navy)}
.intro-line,.chap-sub,.hint-line,.note-inline{font-weight:300;margin:0 0 8px}
.cols{columns:2 300px;column-gap:32px}
.tblock{break-inside:avoid;margin:0 0 12px;border:1px solid var(--navy);padding:10px 12px}
.tname{font-weight:600;margin:0 0 2px}
.tick{display:inline-block;width:9px;height:9px;border:1.2px solid var(--navy);border-radius:2px;margin-right:7px;vertical-align:-1px}
.idl{font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--gray);margin:4px 0 2px}
.idlist{margin:2px 0 4px;padding:0;list-style:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));column-gap:16px;row-gap:2px}.idlist li{position:relative;padding-left:18px;break-inside:avoid}.idlist li::before{content:'';position:absolute;left:0;top:.32em;width:9px;height:9px;border:1.2px solid var(--navy);border-radius:1px}
.bnote{font-size:13.5px;border-left:2px solid var(--gold);padding-left:8px;margin:4px 0 6px}.ask{font-size:14px;margin:10px 0 12px}
.figrid .fi{display:flex;gap:8px;margin:4px 0}.fl{font-size:12px;font-weight:700;color:var(--gray);min-width:64px}.fr{flex:1;border-bottom:1px solid var(--gray);min-height:1.2em}
.blank{display:inline-block;min-width:90px;border-bottom:1px solid var(--gray);height:1.1em}.blank.long{min-width:240px}.blank.full{display:block;width:100%;height:1.7em}
.how{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:24px;margin:40px 0 0;padding-top:12px;border-top:1px solid var(--navy)}.how h3{font-family:'Plus Jakarta Sans',sans-serif;font-weight:500;font-size:16px;margin:0 0 4px}.how p{margin:0;font-weight:300}.how .kick{grid-column:1/-1;margin:0}
.qr{display:flex;gap:16px;align-items:center;border:1px solid var(--navy);padding:12px;margin:0 0 24px}.qr svg{width:92px;height:92px;flex:none}.qr .qrline{stroke:#000}.qr p{margin:0 0 3px}.qr h3{font-family:'Plus Jakarta Sans',sans-serif;font-weight:500;font-size:16px;margin:0 0 3px}.qr .ql{font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--terra)}
.sub,.slist{margin:0 0 6px;padding-left:1.2em}
.chartcard{margin:0 0 30px}
.chartcard h3,.qcard h3{font-family:'Plus Jakarta Sans',sans-serif;font-weight:500;font-size:17px;margin:0 0 6px;padding-top:8px;border-top:2px solid var(--navy)}
.tablewrap{overflow-x:auto}
table{width:100%;border-collapse:collapse;font-size:13px}
th,td{text-align:left;vertical-align:top;padding:5px 8px 5px 0;border-bottom:1px solid var(--rule)}
thead th{font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--gray);border-bottom:1.5px solid var(--navy)}
tbody th{font-weight:600}
ol.flow{padding-left:1.3em}ol.flow li{margin:0 0 2px}
dl.terms{margin:0}dl.terms dt{font-weight:600;margin-top:6px}dl.terms dd{margin:0 0 0 0}
.qcard{break-inside:avoid;margin:0 0 22px}
.qlist{margin:0;padding-left:1.3em}.qlist li{margin:0 0 4px}
.foot{margin:72px 0 0;padding-top:14px;border-top:1px solid var(--rule);font-size:13px;color:var(--gray);display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
@media (max-width:640px){.parts{grid-template-columns:1fr}.labs li{grid-template-columns:1fr;gap:2px}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
@media print{
 @page{size:letter;margin:0.5in 0.5in 0.6in;
  @bottom-left{content:"BIO 004 · Spring 2027 · Practical Exam %(R)s lab packet";font:300 7pt 'Plus Jakarta Sans',sans-serif;color:#4A4A4F}
  @bottom-right{content:counter(page) " / " counter(pages);font:300 7pt 'Plus Jakarta Sans',sans-serif;color:#4A4A4F}}
 :root{--navy:#111;--gray:#555;--rule:#BBB;--terra:#444;--gold:#999;--maroon:#111}
 html,body{background:#fff}
 body{font-size:8.8pt;line-height:1.4;color:#111}
 .mark{background:#111}
 .tblock{padding:5pt 7pt;margin:0 0 6pt;border-width:.6pt}
 .idlist{display:block;column-count:3;column-gap:10pt}.idlist li{padding-left:11pt;margin:0 0 1.5pt}.idlist li::before{width:6.5pt;height:6.5pt;border-width:.6pt;top:.15em}
 .ask{font-size:8.8pt;margin:6pt 0 8pt}.blank.full{height:15pt}
 .how{margin-top:20pt;display:block;column-count:3;column-gap:14pt}.how .kick{column-span:all;margin-bottom:6pt}.how>div{break-inside:avoid}.qr{padding:6pt}.qr svg{width:64pt;height:64pt}
 main{max-width:none;padding:0}
 .skip,.btns,.noprint{display:none}
 .cover{min-height:9.3in}
 .mark{margin-top:0.4in}
 h1{font-size:40pt}
 .part{margin:0;break-before:page}
 h2.ph{font-size:22pt}
 .day{margin:14pt 0 0}
 .figrid .fi{margin:2pt 0}
 h3.dh{font-size:13pt;break-after:avoid}
 .dmeta,.comps{break-after:avoid}
 h4.sh{font-size:10pt;margin:8pt 0 2pt;break-after:avoid}
 .cols{column-count:2;column-gap:0.28in;column-fill:auto}
 .chartcard{margin:0 0 12pt;break-inside:avoid}
 .chartcard h3,.qcard h3{font-size:10.5pt}
 table{font-size:7.4pt}
 th,td{padding:2pt 4pt 2pt 0}
 .qcard{margin:0 0 10pt}
 .foot{margin-top:18pt}
}"""

HS = """<script>
(function(){var ID='bio004-lab-packet-%s';function send(){var h=document.documentElement.scrollHeight;try{window.parent.postMessage({id:ID,height:h},'*');window.parent.postMessage({type:'setHeight',id:ID,height:h},'*');}catch(e){}}
window.addEventListener('load',send);window.addEventListener('resize',send);if(window.ResizeObserver){new ResizeObserver(send).observe(document.body);}send();})();
</script>"""

def esc(t): return t.replace("&", "&amp;")

def build(R):
    labdays = [x for x in days if x.get("prac") == "Practical Exam " + R and x.get("labc")]
    plan = PLAN[R]
    assert sorted(plan) == sorted(x["date"] for x in labdays), (R, sorted(plan))
    # cover
    lis = "".join('<li><span class="d">%s</span><span>%s<span class="c">Competencies %s</span></span></li>' % (
        x["nice"], esc(x["lab"]), ", ".join(str(n) for n, _ in x["labc"])) for x in labdays)
    nums = sorted(n for x in labdays for n, _ in x["labc"])
    hasB = bool(CHARTS[R])
    parts = [("Part A", "Lab structure list", "Every structure you need to find, by lab day. Tick each one as you find it.")]
    if hasB: parts.append(("Part B", "Charts", "Origins, insertions, actions, nerves, and the paths and summaries that tie the structures together."))
    parts.append(("Part %s" % ("C" if hasB else "B"), "Lab exam questions", "The kinds of questions that go with a pinned or pointed structure at a station."))
    cover = """<section class="cover" aria-labelledby="t">
<p class="kick">BIO 004 Human Anatomy · Spring 2027 · Dr. Sharilyn Rennie</p>
<div class="mark" aria-hidden="true"></div>
<h1 id="t">Practical Exam %s lab packet</h1>
<p class="tagline">Everything you will be asked to find, name, and explain at the stations.</p>
<p class="meta">Practical Exam %s is %s, in lab. Competencies %s.</p>
<hr class="thick">
<h2 class="kick">The labs on this practical</h2>
<ol class="labs">%s</ol>
<div class="parts">%s</div>
__HOW__<div class="btns"><a class="btn" href="BIO004-Practical-%s-Lab-Packet.pdf" target="_top">Download the printable PDF</a><a class="btn ghost" href="../course-map.html" target="_top">Back to the course map</a></div>
</section>""" % (R, R, PDATE[R], ", ".join(map(str, nums)), lis,
        "".join('<div><b>%s</b><p><strong>%s.</strong> %s</p></div>' % p for p in parts), R)
    how = ['<div class="how"><p class="kick">How to use this packet</p>',
           '<div><h3>In lab</h3><p>Bring Part A to every lab. Check off a structure only when you can find it on the model, the cadaver, or the slide without looking at a label. Say the name out loud to your team as you point to it.</p></div>']
    if hasB: how.append('<div><h3>The charts</h3><p>For every muscle, the lab exam can ask where it starts (origin), where it ends (insertion), what it does (action), and which nerve supplies it. Cover the chart and quiz yourself one column at a time. Trace each flow chart with your finger on the model, then cover it and say the route from memory.</p></div>' if R != "I" else '<div><h3>The charts</h3><p>Identify every cell by the shape of its nucleus first and its granules second. Cover the chart and quiz yourself one column at a time.</p></div>')
    how.append('<div><h3>The questions</h3><p>Part %s shows the kinds of questions that come with a pinned or pointed structure. Practice them out loud with a partner, with the structure in front of you.</p></div></div>' % ("C" if hasB else "B"))
    cover = cover.replace("__HOW__", "".join(how))
    # Part A
    A = ['<section class="part" aria-labelledby="pa"><p class="kick">Part A</p><h2 class="ph" id="pa">Lab structure list</h2><p class="lede">These are the lab structures and concepts to learn for Practical Exam ' + R + '. Be prepared to identify structures on models, images, the cadaver, and slides. They are organized by the day we cover them in lab, but any structure from any of these labs can be at a station.</p>']
    for x in labdays:
        A.append('<div class="day"><p class="dmeta">%s · lab</p><h3 class="dh">%s</h3><p class="comps">Competencies: %s</p><div>' % (
            x["nice"], esc(x["lab"]), "; ".join("%d %s" % (n, esc(t)) for n, t in x["labc"])))
        for src, sid, picks in plan[x["date"]]:
            title, intro, blocks = section_part(src, sid, picks)
            A.append('<h4 class="sh">%s</h4>%s%s' % (esc(title), intro, blocks))
        A.append("</div></div>")
    A.append("</section>")
    # Part B
    B = []
    if hasB:
        cards = []
        for src, picks in CHARTS[R]: cards += chart_cards(src, picks)
        B = ['<section class="part" aria-labelledby="pb"><p class="kick">Part B</p><h2 class="ph" id="pb">Charts</h2><p class="lede">%s</p>' % ("Identify every cell by the shape of its nucleus first and its granules second. The counts are typical adult ranges; labs vary slightly." if R == "I" else "Muscle charts first, grouped the way you will find the muscles in lab, then the flow charts and reference charts.")]
        if R in QRNOTE:
            q = copy.copy(SRC["M4"].select_one(".qrbox"))
            for b in q.find_all("b"): b.parent.decompose()
            if QRNOTE[R]: q.select_one(".qurl").insert_before(BeautifulSoup("<p><b>%s</b></p>" % QRNOTE[R], "html.parser"))
            for a in q.find_all("a"): a.attrs = {"href": a["href"], "target": "_blank", "rel": "noopener"}
            q.attrs = {"class": ["qr"]}
            B.append(str(q))
        for c in cards: B.append(c.replace("<table", '<div class="tablewrap"><table').replace("</table>", "</table></div>"))
        B.append("</section>")
    # Part C
    qc = []
    for src, picks in QS[R]: qc += q_cards(src, picks, R)
    L = "C" if hasB else "B"
    C = ['<section class="part" aria-labelledby="pc"><p class="kick">Part %s</p><h2 class="ph" id="pc">Questions you could be asked on the lab exam</h2><p class="lede">At each station a structure will be pinned or pointed to. These are the kinds of questions that go with it. Practice answering them out loud with a partner, with the structure in front of you.</p><div class="cols">' % L]
    C += qc; C.append("</div></section>")
    foot = '<footer class="foot"><span>BIO 004 Human Anatomy · Solano Community College · Spring 2027</span><span>Dr. Sharilyn Rennie</span></footer>'
    html = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Practical Exam %s Lab Packet · BIO 004 Human Anatomy · Spring 2027</title>
<meta name="description" content="BIO 004 Human Anatomy, Spring 2027, Practical Exam %s lab packet: the lab structure list by lab day, charts, and the questions you could be asked at each station.">
<style>%s</style>

</head><body>
<a class="skip" href="#main" target="_top">Skip to the packet</a>
<main id="main">%s%s%s%s%s</main>
%s</body></html>""" % (R, R, CSS.replace("%(R)s", R), cover, "".join(A), "".join(B), "".join(C), foot, HS % R)
    hp = OUT / ("practical-%s.html" % R.lower()); hp.write_text(html)
    pdf = OUT / ("BIO004-Practical-%s-Lab-Packet.pdf" % R)
    HTML(string=html, base_url=str(OUT) + "/", media_type="print").write_pdf(pdf, pdf_variant="pdf/ua-1")
    M.stamp(pdf, "Practical Exam %s Lab Packet · BIO 004 Human Anatomy · Spring 2027" % R, "Lab structure list, charts and lab exam questions for Practical Exam %s" % R)
    print(R, hp.name, pdf.name, M.audit(pdf))

COMPACT = """@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;700&family=Plus+Jakarta+Sans:wght@300;500;600&display=swap');
@page{size:letter;margin:0.4in 0.4in 0.5in;
 @bottom-left{content:"BIO 004 · Spring 2027 · Lab structure list, all five practicals";font:300 6.5pt 'Plus Jakarta Sans',sans-serif;color:#555}
 @bottom-right{content:counter(page) " / " counter(pages);font:300 6.5pt 'Plus Jakarta Sans',sans-serif;color:#555}}
body{font-family:'Plus Jakarta Sans',sans-serif;font-size:7pt;line-height:1.28;color:#111;margin:0}
.kick{font-size:6pt;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#444;margin:0 0 3pt}
h1{font-family:'Plus Jakarta Sans',sans-serif;font-weight:300;font-size:22pt;letter-spacing:-.02em;margin:0 0 3pt}
.lede{font-weight:300;margin:0 0 6pt;font-size:7.5pt}
.prac{break-before:page}.prac:first-of-type{break-before:auto}
h2{font-family:'Plus Jakarta Sans',sans-serif;font-weight:300;font-size:15pt;margin:0 0 4pt;padding-bottom:3pt;border-bottom:1.5pt solid #111}
.cols{column-count:2;column-gap:12pt;column-fill:balance}
h3{font-size:7.5pt;font-weight:600;margin:3pt 0 1pt;break-after:avoid}
h3.d{font-family:'Plus Jakarta Sans',sans-serif;font-weight:500;font-size:8.5pt;margin:5pt 0 1pt}
.comps{font-size:6pt;color:#555;margin:0 0 2pt;break-after:avoid}
h4{font-size:7pt;font-weight:700;margin:4pt 0 1pt;padding-top:2pt;border-top:.5pt solid #111;break-after:avoid}
.tblock{border:.5pt solid #333;padding:2.5pt 4pt;margin:0 0 3pt;break-inside:avoid}
.tname{font-weight:600;margin:0 0 1pt}.tick{display:none}
.idl{display:none}
.idlist{margin:0;padding:0;list-style:none;column-count:2;column-gap:6pt}
.idlist li{padding-left:8pt;position:relative;margin:0 0 .5pt}
.idlist li::before{content:'';position:absolute;left:0;top:.2em;width:4.5pt;height:4.5pt;border:.5pt solid #111}
.bnote,.ask,.intro-line,.chap-sub,.hint-line,.note-inline{font-size:6.4pt;color:#333;margin:1pt 0 2pt}
.chap-sub{text-transform:uppercase;letter-spacing:.1em;font-size:5.6pt}
.figrid .fi{display:inline-block;margin:0 8pt 0 0}.fl{font-size:6pt;font-weight:700;color:#555}.fr{display:inline-block;width:60pt;border-bottom:.5pt solid #555}
.blank{display:inline-block;min-width:40pt;border-bottom:.5pt solid #555;height:.9em}.blank.full{display:block;width:100%;height:9pt}
ol.sub,.slist{margin:0 0 2pt;padding-left:1.1em}
"""

def build_all():
    out = ['<header><p class="kick">BIO 004 Human Anatomy · Spring 2027 · Dr. Sharilyn Rennie</p><h1>Lab structure list</h1><p class="lede">Every structure for all five lab practicals, by practical and lab day. Check off a structure only when you can find it on the model, the cadaver, or the slide without looking at a label.</p></header>']
    for R in ROMAN:
        labdays = [x for x in days if x.get("prac") == "Practical Exam " + R and x.get("labc")]
        out.append('<section class="prac"><h2>Practical Exam %s · %s</h2><div class="cols">' % (R, PDATE[R]))
        for x in labdays:
            out.append('<h3 class="d">%s · %s</h3><p class="comps">Competencies %s</p>' % (x["nice"], esc(x["lab"]), ", ".join(str(n) for n, _ in x["labc"])))
            for src, sid, picks in PLAN[R][x["date"]]:
                title, intro, blocks = section_part(src, sid, picks)
                out.append('<h4>%s</h4>%s%s' % (esc(title), intro, blocks))
        out.append("</div></section>")
    html = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Lab Structure List, All Practicals · BIO 004 · Spring 2027</title><style>%s</style></head><body><main>%s</main></body></html>' % (COMPACT, "".join(out))
    pdf = OUT / "BIO004-Lab-Structure-List-All-Practicals.pdf"
    HTML(string=html, base_url=str(OUT) + "/").write_pdf(pdf, pdf_variant="pdf/ua-1")
    M.stamp(pdf, "Lab Structure List, All Five Practicals · BIO 004 Human Anatomy · Spring 2027", "Every lab structure for Practical Exams I to V on one compact list")
    print("ALL", pdf.name, M.audit(pdf))

if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["all"]: build_all()
    else:
        for R in (args or ROMAN): build(R)
        if not args: build_all()
