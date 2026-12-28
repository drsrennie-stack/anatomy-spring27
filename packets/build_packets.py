#!/usr/bin/env python3
"""Spring 2027 BIO 004 unit packets, one unit per lecture exam:
   Lecture Notes Packet (cover + the notes PDFs for that unit, in teaching order)
   Note Sheet Packet (cover + one drawing sheet per lecture competency on that exam)
Minimal style covers. Sheets come from the Fall module note sheet pages."""
import sys, json, asyncio, re, pathlib, io
sys.path.insert(0, "/home/user/drsrennie-stack/new-build-bio4-solano/tools")
import make_pdf as M
from weasyprint import HTML
from bs4 import BeautifulSoup
import pikepdf
S = "/tmp/claude-0/-home-user/e746e6e4-480e-5c4a-944a-b48af0449800/scratchpad/"
NB = pathlib.Path("/home/user/drsrennie-stack/new-build-bio4-solano")
OUT = pathlib.Path("/home/user/anatomy-spring27/packets")
d = json.load(open(S + "days2.json")); days = d["days"]; EX = {e["name"]: e for e in d["exams"]}
import csv
_rows = list(csv.DictReader(open("/home/user/anatomy-spring27/bio004-solano-competencies-master.csv")))
MODOF = {int(r["Number"]): r["Fall 2026 module"] for r in _rows}
BYNAME = {(r["Fall 2026 module"], r["Competency"].strip().lower()): int(r["Number"]) for r in _rows}
# Note sheets are now built by packets/build_note_sheets_spring.py (tagged PDFs plus web pages). Do not rebuild them here.
UNITS = [
 (1, "Midterm Exam I", "Foundations · Cell · Tissues · Skin", ["m1-intro","m1-cavities","m1-cell","m1-tissues","m1-integumentary"]),
 (2, "Midterm Exam II", "Bone · Joints · Muscle · Blood · Heart", ["m2-bone","m2-joints","m3-fascicles","m3-muscle","m3-blood","m3-heart","m3-conduction"]),
 (3, "Midterm Exam III", "Vessels · Lymphatic · Respiratory · Digestive", ["m3-vessels","m3-vessel-disorders","m4-lymphatic","m4-respiratory","m4-alimentary","m4-accessory"]),
 (4, "Midterm Exam IV", "Endocrine · Urinary · Reproductive", ["m4-endocrine","m4-urinary","m4-male-repro","m4-female-repro","m4-pregnancy"]),
 (5, "Final Lecture Exam", "Nervous tissue · Brain · Spinal cord · Nerves · ANS", ["m5-nervous-tissue","m5-meninges","m5-brain","m5-brainstem","m5-cord","m5-plexus","m5-cranial","m5-pns","m5-ans","m5-integration"]),
]
CSS = """@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;700&family=Plus+Jakarta+Sans:wght@300;500;600&display=swap');
@page{size:letter;margin:0.75in 0.8in}
body{font-family:'Plus Jakarta Sans',sans-serif;color:#1B1B1D;font-size:10.5px;line-height:1.5}
.k{font-size:8px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:#8B3A2E;margin:0 0 10px}
.mark{width:40px;height:40px;background:#1B1B1D;border-radius:4px;margin:0.5in 0 18px}
h1{font-family:'Plus Jakarta Sans',sans-serif;font-weight:300;font-size:46px;line-height:1.02;letter-spacing:-.02em;margin:0 0 12px}
.tag{font-size:15px;margin:0 0 6px}.sub{font-size:10px;color:#4A4A4F;margin:0}
hr{width:150px;border:0;border-top:3px solid #1B1B1D;margin:26px 0}
ol{margin:0;padding:0;list-style:none}li{display:flex;justify-content:space-between;gap:12px;padding:5px 0;border-bottom:.6px solid #D4D4D8}
li b{font-weight:500}li span{color:#4A4A4F}
.how{border-top:1.5px solid #8B3A2E;padding-top:8px;margin-top:22px}.how p{margin:0 0 6px;font-weight:300}
.foot{position:absolute;bottom:0;left:0;right:0;display:flex;justify-content:space-between;font-size:8.5px;color:#4A4A4F;border-top:.6px solid #D4D4D8;padding-top:6px}"""
def cover(kind, u, label, items, how):
    n, exam, topics, _ = u
    lis = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in items)
    h = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Module {n} {kind} · BIO 004 Spring 2027</title><style>{CSS}</style>

</head><body>
<div class="mark"></div><p class="k">BIO 004 · Human Anatomy · Spring 2027 · Module {n}</p><h1>Module {n}<br>{kind}</h1>
<p class="tag">{topics}</p><p class="sub">{label}. {exam}, {EX[exam]['nice']}.</p><hr>
<ol>{lis}</ol><div class="how">{how}</div>
<div class="foot"><span>Solano Community College · Spring 2027</span><span>Dr. Sharilyn Rennie</span></div></body></html>"""
    return HTML(string=h).write_pdf(pdf_variant='pdf/ua-1')

def merge(parts, target, title, desc):
    out = pikepdf.new()
    for p in parts:
        src = pikepdf.open(io.BytesIO(p) if isinstance(p, bytes) else p)
        out.pages.extend(src.pages)
    out.save(target); M.stamp(target, title, desc)

sheet_cache = {}
async def sheets_html(mod):
    return await M.render(f"BIO004-M{mod}-Note-Sheet-Packet.html", ".sheetpage")

def main():
    want = [int(a) for a in sys.argv[1:]] or [1,2,3,4,5]
    for u in UNITS:
        n, exam, topics, notes = u
        if n not in want: continue
        comps = []
        for x in days:
            if x.get("lecExam") == exam: comps += x["lec"]
        names = dict(comps); nums = [c for c, _ in comps]
        # lecture notes packet
        items = []
        for f in notes:
            title = re.search(r"<h1[^>]*>(.*?)</h1>", open(NB / (f + "-notes.html")).read(), re.S)
            items.append((re.sub(r"<[^>]+>|\s+", " ", title.group(1)).strip().rstrip("."), "Module " + f[1]))
        pdfs = []
        for f in notes:
            b = f[:-0] if False else f
            pdf = NB / ("BIO004-M%s-%s-Notes.pdf" % (f[1], "-".join(w.capitalize() for w in f[3:].split("-"))))
            pdfs.append(str(pdf))
        cv = cover("Lecture Notes", u, "Every notes page for this module, in the order we teach it", items,
                   "<p>Read the notes before class, then work the worksheet. The competency numbers in the notes match your competency packet and the note sheets.</p>")
        merge([cv] + pdfs, OUT / f"BIO004-Unit{n}-Lecture-Notes-Packet.pdf", f"BIO 004 Module {n} Lecture Notes · Spring 2027", f"Notes for Module {n}: {topics}")
        # note sheet packet
        mods = sorted(set(int(MODOF[c]) for c in nums))
        got = {}
        for m in mods:
            if m not in sheet_cache: sheet_cache[m] = asyncio.run(sheets_html(m))
            soup = BeautifulSoup(sheet_cache[m], "lxml")
            for sp in soup.select(".sheetpage"):
                t = sp.select_one(".ptitle").get_text(" ", strip=True)
                mm = re.search(r"Competency (\d+)\.\s*(.*?)\s*You should be able to", t)
                if not mm: continue
                c = BYNAME.get((str(m), mm.group(2).strip().lower()))
                if c is None or c not in nums: continue
                nb = sp.select_one(".numbox")
                if nb: nb.string = str(c)
                for tx in sp.find_all(string=re.compile(r"Competency %s\." % mm.group(1))):
                    tx.replace_with(tx.replace("Competency %s." % mm.group(1), "Competency %d." % c))
                got[c] = (m, str(sp))
        missing = [c for c in nums if c not in got]
        order = [c for c in nums if c in got]
        base = BeautifulSoup(sheet_cache[mods[0]], "lxml")
        holder = base.body; holder.clear()
        frag = "".join(got[c][1] for c in order)
        for i, c in enumerate(order, 1):
            frag = frag.replace(re.search(r"BIO 004 · Module \d+ · Note sheet \d+ of \d+", got[c][1]).group(0) if re.search(r"BIO 004 · Module \d+ · Note sheet \d+ of \d+", got[c][1]) else "@@none@@",
                                f"BIO 004 · Spring 2027 · Module {n} · Note sheet {i} of {len(order)}", 1)
        holder.append(BeautifulSoup(frag, "lxml").body)
        bs = re.sub(r"Module \d+ Note Sheets", f"Module {n} Note Sheets", str(base))
        sh = HTML(string=bs, base_url=str(NB) + "/").write_pdf(pdf_variant='pdf/ua-1')
        cv2 = cover("Note Sheets", u, f"One drawing sheet per competency, {len(order)} sheets", [(f"#{c}", names[c]) for c in order][:12] + ([("and more", f"{len(order)-12} more sheets, in competency order")] if len(order) > 12 else []),
                    "<p>1. Pick one of the two prompts and draw it in the box from your notes, in one color.</p><p>2. After the concept video, add and fix things in a second color, in the same box.</p><p>3. Check your drawing with the QR code on each sheet.</p>")
        merge([cv2, sh], OUT / f"BIO004-Unit{n}-Note-Sheet-Packet.pdf", f"BIO 004 Module {n} Note Sheets · Spring 2027", f"One drawing sheet per Module {n} competency")
        print(f"Module {n}: notes {len(notes)} pages-files, sheets {len(order)}, missing sheets {missing}", flush=True)

main()
