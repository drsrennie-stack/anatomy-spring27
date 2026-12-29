"""Walkthrough spec: L03 Epithelial and connective tissues (Wed Jan 27, 2027). Competencies 15, 16, 17, 18, 21, Midterm Exam I.

Dec 28, 2026 rebuild at her request: lab pictures to point at AND the regular lecture material (cell borders, basement
membrane, the five junctions, glands, connective tissue parts, germ layers, membranes, repair), with mind maps and progression maps.
Order and wording follow the Module 1 tissue notes (packets/notes-src/m1-tissues-notes.html). Added facts were checked against
OpenStax Anatomy and Physiology 2e chapter 4, the Leeds Histology Guide and the UW WWAMI epithelium notes, not Marieb.
Photos: her slides and Loops images (l03-figures/closeups.py). Drawings: l03-figures/draw.py.
Muscle and nervous tissue are L04. Osteon detail is L06 (Bone).
"""

LESSON = {
    "id": "l03", "file": "walk-l03-tissues",
    "eyebrow": "BIO 004 · Walkthrough · Wed Jan 27",
    "title": "Epithelial and connective", "accent": "tissues",
    "due": "Wednesday, January 27, before class",
    "competencies": "15, 16, 17, 18, 21", "exam": "Midterm Exam I",
    "day_page": "walkthroughs/l03-epithelial-tissues-and-connective-tissue.html",
    "img_dir": "img/walk/l03", "fig_h": 150,
}


def photo(key, alt):
    return f"t-{key}.jpg", 1060, 693, alt


IMAGES = {
    # drawings
    "four": ("four.jpg", 1240, 470, "Hand-drawn mind map with empty boxes: one box at the top and four below it, each over a small sketch of a tissue"),
    "germ": ("germ.jpg", 1240, 674, "Hand drawing of three stacked layers of an embryo. Arrows lead from the top layer to a brain and skin with hair, from the middle layer to bone, muscle, blood cells and a kidney, and from the bottom layer to a stomach, lungs and a liver"),
    "biopsy": ("biopsy.jpg", 1240, 330, "Hand-drawn sequence: a needle taking a sample, the sample in a jar of fluid, a block cut into thin slices, and a stained slice under a microscope lens"),
    "borders": ("borders.jpg", 1260, 720, "Hand drawing of four tall cells side by side on a thick band, with tissue, a blood vessel and a nerve fiber below them"),
    "bm": ("bm.jpg", 1200, 620, "Hand drawing of the bottom edge of an epithelial cell, very close up: anchors reach down to a thick sheet, a thin mesh lies under it, and thick fibers lie below that"),
    "surface": ("surface.jpg", 1260, 520, "Hand drawing of four cells. Three have projections on top: short and even, longer and bent, or very long and branching. The fourth has deep folds along its bottom edge"),
    "jtight": ("jtight.jpg", 940, 600, "Hand drawing. A small picture of two cells with a circle near the top of their shared border, and a close view: the two membranes touch at three points and dots cannot pass"),
    "jadherens": ("jadherens.jpg", 940, 600, "Hand drawing. A circle just below the first junction, and a close view: thin parallel filaments on both sides, joined by paired proteins across the gap"),
    "jdesmo": ("jdesmo.jpg", 940, 600, "Hand drawing. A circle partway down the shared border, and a close view: two dark plaques with thick filaments, joined by interlocking proteins"),
    "jgap": ("jgap.jpg", 940, 600, "Hand drawing. A circle on the shared border, and a close view: three channels through both membranes with dots passing across"),
    "jhemi": ("jhemi.jpg", 940, 600, "Hand drawing. A circle at the bottom edge of one cell, and a close view: one dark plaque with thick filaments above it and anchors reaching down into a tan sheet"),
    "jobs": ("jobs.jpg", 1240, 560, "Hand-drawn mind map with empty boxes: one box at the top, three below it, and five at the bottom, each over a small junction sketch"),
    "naming": ("naming.jpg", 1240, 510, "Hand-drawn progression map with three empty boxes joined by arrows. Under them: sketches of one layer, many layers and uneven nuclei; flat, cube and tall cells; and short projections, longer projections and flat dead layers on the surface"),
    "formglands": ("formglands.jpg", 1240, 520, "Hand-drawn sequence. A cord of cells grows down from a surface epithelium. It becomes either a gland that opens to the surface through a tube, or a ball of cells beside a blood vessel with no tube"),
    "simpleglands": ("simpleglands.jpg", 940, 470, "Hand drawing of three glands, each with one unbranched duct: a straight tube, a coiled tube, and three round sacs"),
    "compoundglands": ("compoundglands.jpg", 940, 430, "Hand drawing of three glands, each with a branched duct: ending in tubes, in round sacs, and in both"),
    "release": ("release.jpg", 1240, 440, "Hand drawing of three rows of gland cells: small bubbles opening at the top, tops of cells pinching off, and whole cells bursting"),
    "ctcells": ("ctcells.jpg", 1240, 730, "Hand drawing of loose connective tissue with fibers, a blood vessel, and several kinds of cells"),
    "matrix": ("matrix.jpg", 1240, 710, "Hand-drawn mind map with empty boxes: one box splits into two, and the right one splits into two more, over sketches of cells, a feathery gel, and three kinds of fibers"),
    "family": ("family.jpg", 1240, 650, "Hand-drawn progression map: one star-shaped cell on the left, arrows to five rows of two empty boxes, and a tissue sketch at the end of each row"),
    "membranes": ("membranes.jpg", 1260, 450, "Hand drawing of four membranes in section, side by side"),
    "repair": ("repair.jpg", 1240, 500, "Hand-drawn progression map: a fresh cut, a cut filling with new vessels under a scab, then two possible endings, each with an empty box"),
    # photos
    "squamous": ("squamous.jpg", 1500, 844, "Two tissue photos: thin walls between air spaces in the lung, and a thin-walled capsule around a ball of capillaries in the kidney"),
    "duct": photo("duct", "Tissue photo: a round tube in cross section with one ring of cells and round nuclei"),
    "columnar": photo("columnar", "Tissue photo: tall pink cells with oval nuclei near the bottom and pale oval cells between them"),
    "airway": photo("airway", "Tissue photo: tall cells with nuclei at many heights and a fringe along the top"),
    "keratin": photo("keratin", "Tissue photo: a thick band of flat pink sheets over layers of cells with nuclei"),
    "wetsquam": photo("wetsquam", "Tissue photo: many layers of cells that get flatter toward the surface"),
    "sweat": photo("sweat", "Tissue photo: an open duct with a wall two cells thick"),
    "stratcol": photo("stratcol", "Tissue photo: a surface with more than one layer of nuclei and taller cells on top"),
    "transitional": photo("transitional", "Tissue photo: a thick lining with large rounded cells on the surface"),
    "spread": photo("spread", "Tissue photo: pink ribbons and thin dark threads crossing each other, with a few dark cells"),
    "mast": photo("mast", "Tissue photo: one large cell packed with dark granules"),
    "areolar": photo("areolar", "Tissue photo: loose mix of pink fibers, dark threads and scattered cells"),
    "adipose": photo("adipose", "Tissue photo: large empty-looking cells with thin edges"),
    "reticular": photo("reticular", "Tissue photo: a black branching net with many small round cells"),
    "regular": photo("regular", "Tissue photo: pink fibers all running the same way"),
    "irregular": photo("irregular", "Tissue photo: thick pink bundles running in different directions"),
    "elastic": photo("elastic", "Tissue photo: dark wavy lines in parallel rows"),
    "mesenchyme": photo("mesenchyme", "Tissue photo: a few irregular cells in a pale, open background"),
    "mucous": photo("mucous", "Tissue photo: a pale jelly-like tissue with thin fibers and one small blood vessel"),
    "hyaline": photo("hyaline", "Tissue photo: smooth pale matrix with cells in small spaces under a fibrous edge"),
    "elcart": photo("elcart", "Tissue photo: cells in small spaces with many dark red fibers between them"),
    "fibrocart": photo("fibrocart", "Tissue photo: thick wavy pink bundles with a few small cells"),
    "bone": photo("bone", "Tissue photo: rings of hard matrix around a bright canal"),
    "rbc": photo("rbc", "Blood smear photo: many pale-centered round cells"),
    "neut": photo("neut", "Blood smear photo: one cell with a nucleus in several lobes"),
    "lymph": photo("lymph", "Blood smear photo: one cell almost filled by a round dark nucleus"),
    "mono": photo("mono", "Blood smear photo: one large cell with a bent nucleus"),
    "eos": photo("eos", "Blood smear photo: one cell packed with orange-red granules"),
    "baso": photo("baso", "Blood smear photo: one cell packed with dark purple granules, and one tiny purple piece to the right"),
}

STOPS = [
    {"id": "start", "name": "Start"},
    {"id": "germ", "name": "Four tissues, three germ layers", "cols": 3, "fig_h": 270, "dump": "brain dump sheet **15** (Embryonic germ layers)."},
    {"id": "borders", "name": "The borders of an epithelial cell", "fig_h": 185},
    {"id": "junc", "name": "The five cell junctions", "fig_h": 158, "dump": "brain dump sheet **17** (Cell junctions)."},
    {"id": "simple", "name": "Simple epithelia", "cols": 3, "closeups": True},
    {"id": "strat", "name": "Stratified epithelia", "cols": 3, "closeups": True, "fig_h": 140},
    {"id": "glands", "name": "Glands", "cols": 3, "fig_h": 200, "dump": "brain dump sheet **16** (Epithelial tissue identification). Draw one gland on it too."},
    {"id": "parts", "name": "What connective tissue is made of", "fig_h": 165},
    {"id": "proper", "name": "Connective tissue proper", "cols": 3, "closeups": True, "fig_h": 112},
    {"id": "support", "name": "Cartilage and bone", "cols": 3, "fig_h": 118, "closeups": True},
    {"id": "blood", "name": "Blood", "cols": 3, "closeups": True, "fig_h": 115, "dump": "brain dump sheet **18** (Connective tissue identification)."},
    {"id": "memb", "name": "Body membranes", "fig_h": 262, "dump": "brain dump sheet **21** (Body membranes)."},
    {"id": "heal", "name": "How tissues repair"},
    {"id": "end", "name": "Check it"},
]

STEPS_BODY, _n = [], [0]


def box(stop, img, name, rows, **k):
    _n[0] += 1
    STEPS_BODY.append({"stop": stop, "n": _n[0], "img": img, "name": name, "rows": [list(r) for r in rows], **k})


def notes(stop, img, name, rows, **k):
    STEPS_BODY.append({"stop": stop, "kind": "notes", "img": img, "name": name, "rows": [list(r) for r in rows], **k})


def at(side, x, y):
    """The number sits beside the photo and its arrow ends at x, y."""
    return {"side": side, "arrow": {"x": x, "y": y}}


def m(x, y, ax, ay):
    """The number sits in white space at x, y and its arrow ends at ax, ay."""
    return {"mark": {"x": x, "y": y}, "arrow": {"x": ax, "y": ay}}


T, B, LF, RT = "top", "bottom", "left", "right"

INTRO = [
    {"stop": "start", "kind": "intro", "img": "four", "name": "A tissue is a team of cells",
     "lead": "A **tissue** is a group of similar cells doing a specific job. Four types build every organ: **epithelial, connective, muscle, nervous**.",
     "list": ["Today: **epithelial** and **connective**. Muscle and nervous tissue come next.",
              "**Numbered boxes** are things you can point to on a picture or a slide",
              "**Lecture notes** are things you need to know but do not point to"],
     "write": "Fill in your note packet as you watch. Every number on the screen matches a numbered box in the packet. After each topic, draw it on the brain dump sheet named in the packet.",
     "note": "Pre-work for Wednesday, January 27."},
]

# ------------------------------------------------------------------ four tissues, germ layers, biopsy
notes("germ", "four", "Mind map: the four tissues", [
    ("Epithelial:", "**Covers** surfaces, **lines** cavities and tubes, and **forms glands**"),
    ("Connective:", "**Supports**, **binds** and **protects**. It is also blood, fat, cartilage and bone."),
    ("Muscle:", "**Contracts** to make movement and heat"),
    ("Nervous:", "**Detects** changes and **sends** electrical signals"),
    ("Cells that stay, cells that move:", "Most cells stay put. White blood cells travel to injury and infection."),
], fig_h=205, write="Fill in the empty boxes on the mind map: tissues at the top, then the four types.")
box("germ", "germ", "Ectoderm", [
    ("Position:", "**Outer** layer"),
    ("Becomes:", "**Epidermis**, hair, nails, skin glands, and all **nervous tissue**"),
], **m(37, 6, 30.3, 12))
box("germ", "germ", "Mesoderm", [
    ("Position:", "**Middle** layer"),
    ("Becomes:", "All **connective tissue** (with bone, cartilage, blood), all **muscle**, dermis, kidneys, lining of vessels and serous membranes"),
], **m(37, 37, 30.3, 43))
box("germ", "germ", "Endoderm", [
    ("Position:", "**Inner** layer"),
    ("Becomes:", "The **lining** of the digestive and respiratory tracts and bladder, and glands such as the **liver** and **pancreas**"),
], note="Muscle in the gut wall is mesoderm. Only the lining is endoderm.", **m(37, 71, 30.3, 77))
notes("germ", "germ", "The one tissue from all three layers", [
    ("Which tissue:", "**Epithelium**"),
    ("An example from each layer:", "Epidermis (ectoderm), lining of the vessels (mesoderm), lining of the gut (endoderm)"),
])
notes("germ", "biopsy", "Progression map: a biopsy", [
    ("What a biopsy is:", "Taking a **sample of tissue** to look at under a microscope"),
    ("1. Collect:", "With a needle, scalpel or endoscope"),
    ("2. Preserve:", "In a **fixative**, such as formalin"),
    ("3. Section:", "Cut it into very **thin slices**"),
    ("4. Stain:", "Add dye so the cells and fibers show up"),
], fig_h=130)

# ------------------------------------------------------------------ borders
box("borders", "borders", "Apical surface", [
    ("Where:", "The **free** surface. It faces the outside or an open space (the **lumen**)."),
    ("Special features:", "**Microvilli**, **cilia**, **stereocilia**, or a coat of **keratin**"),
    ("Function:", "Meets the outside first: absorbs, secretes, moves mucus, protects"),
], **m(6, 8, 18, 17))
box("borders", "borders", "Lateral surface", [
    ("Where:", "The **sides**, facing the neighboring cells"),
    ("Special features:", "Most of the **cell junctions**: tight, adherens, desmosome, gap"),
    ("Function:", "Holds neighbors together, seals the space between them, lets them communicate"),
], **m(6, 40, 15, 42))
box("borders", "borders", "Basal surface", [
    ("Where:", "The **bottom** of the cell, facing the basement membrane"),
    ("Special features:", "**Hemidesmosomes**. In some cells, deep **infoldings**."),
    ("Function:", "**Anchors** the cell and trades nutrients and waste with the tissue below"),
], **m(6, 62, 15.8, 69.5))
box("borders", "borders", "Basement membrane", [
    ("Where:", "Between the epithelium and the connective tissue"),
    ("Made of:", "Two layers: **basal lamina** + **reticular lamina**"),
    ("Function:", "**Supports** and **anchors** the epithelium, **filters** (kidney), and guides cells during **healing**"),
    ("Not the same as:", "The plasma membrane. The basement membrane is **outside** the cells and has **no cells** in it."),
], **m(95, 60, 86, 71.5))
box("borders", "bm", "Basal lamina", [
    ("Where:", "The layer right under the epithelial cells"),
    ("Made by:", "The **epithelial cells**"),
    ("Proteins:", "**Type IV collagen**, **laminin** and other glycoproteins"),
    ("Two zones in an electron microscope:", "**Lamina lucida** (pale, next to the cell) and **lamina densa** (dark)"),
], **at(RT, 97, 52.5))
box("borders", "bm", "Reticular lamina", [
    ("Where:", "The deeper layer, next to the connective tissue"),
    ("Made by:", "The **connective tissue** cells (fibroblasts)"),
    ("Proteins:", "**Reticular fibers** (type III collagen)"),
], **at(RT, 95, 67))
box("borders", "surface", "Microvilli", [
    ("Border:", "Apical"),
    ("Core protein:", "**Actin** (microfilaments). They do not beat."),
    ("Function:", "**More surface area** for absorption"),
    ("Location:", "Small intestine, kidney tubules. Packed together they are the **brush border**."),
], **m(13, 10, 13, 32))
box("borders", "surface", "Cilia", [
    ("Border:", "Apical"),
    ("Core protein:", "**Microtubules** (tubulin) in a **9 + 2** pattern, on a **basal body**"),
    ("Function:", "**Beat** to sweep fluid and mucus along the surface"),
    ("Location:", "Trachea and bronchi, uterine tubes"),
], **m(37, 5, 37, 20))
box("borders", "surface", "Stereocilia", [
    ("Border:", "Apical"),
    ("Core protein:", "**Actin**. They are very long microvilli, **not** true cilia, and do not beat."),
    ("Function:", "Absorb fluid (epididymis); sense movement (inner ear)"),
    ("Location:", "**Epididymis**, hair cells of the **inner ear**"),
], note="The name is the trap. The core is actin, so they belong with microvilli.", **m(75, 10, 69.5, 18))
box("borders", "surface", "Basal infoldings", [
    ("Border:", "Basal"),
    ("Packed with:", "**Mitochondria** (the small ovals)"),
    ("Function:", "**More surface area** at the bottom of the cell, for moving ions and water"),
    ("Location:", "Kidney tubules, ducts of salivary glands"),
], **m(97, 70, 93.4, 85))
notes("borders", "borders", "What every epithelium has in common", [
    ("Polarity:", "The top and the bottom are **different**, in structure and in job"),
    ("Cellularity:", "Cells **packed tightly**, with very little matrix between them"),
    ("Attachment:", "Every epithelium sits on a **basement membrane** and connective tissue"),
    ("Avascular:", "**No blood vessels**. Food and oxygen **diffuse up** from vessels in the connective tissue."),
    ("Innervated:", "It **does** have a nerve supply"),
    ("Regeneration:", "It **replaces** worn and damaged cells quickly"),
    ("Clinical, why the border matters:", "A carcinoma that has **not** crossed the basement membrane is “in situ”. Once it crosses, it is **invasive** and can reach vessels."),
], write="Find the blood vessel and the nerve fiber on the drawing. Which one crosses the basement membrane?")

# ------------------------------------------------------------------ junctions
JW = {"wide": True}
box("junc", "jtight", "Tight junction", [
    ("Border:", "Lateral, closest to the **apical** surface. It is a **belt** all the way around the cell."),
    ("What it looks like:", "The two membranes are **fused** at a row of points"),
    ("Main proteins:", "**Claudins** and **occludins**"),
    ("Links to:", "Actin (microfilaments)"),
    ("Function:", "**Seals** the space between cells so nothing leaks through"),
    ("Location:", "Stomach, intestines, **urinary bladder**, blood-brain barrier"),
    ("Also called:", "Zonula occludens"),
    ("If it fails:", "The barrier leaks. Contents pass between the cells."),
], **JW, **m(31, 14, 60.5, 32))
box("junc", "jadherens", "Adherens junction", [
    ("Border:", "Lateral, **just below** the tight junction. Also a **belt**."),
    ("What it looks like:", "A thin **plaque** on each side with fine filaments running along it"),
    ("Main proteins:", "**Cadherins**, tied to the plaque by catenins"),
    ("Links to:", "**Actin** (microfilaments)"),
    ("Function:", "**Adhesion belt**: keeps cells from separating when the tissue moves or contracts"),
    ("Location:", "Epithelium of the **intestine**"),
    ("Also called:", "Zonula adherens"),
    ("If it fails:", "Neighboring cells pull apart when the tissue contracts"),
], **JW, **m(31, 14, 55.8, 31.5))
box("junc", "jdesmo", "Desmosome", [
    ("Border:", "Lateral. It is a **spot**, like a rivet, not a belt."),
    ("What it looks like:", "Two thick, dark **plaques** facing each other"),
    ("Main proteins:", "**Cadherins** (desmogleins and desmocollins)"),
    ("Links to:", "**Intermediate filaments**: keratin in epithelium, desmin in heart muscle"),
    ("Function:", "**Strongest cell-to-cell hold**. Resists pulling and stretching."),
    ("Location:", "**Epidermis**, **cardiac muscle** (intercalated discs)"),
    ("Also called:", "Macula adherens"),
    ("If it fails:", "Cells separate **from each other**: blisters **within** the epidermis (pemphigus)"),
], **JW, **m(31, 14, 55.6, 30))
box("junc", "jgap", "Gap junction", [
    ("Border:", "Lateral"),
    ("What it looks like:", "Tiny **channels** that cross both membranes"),
    ("Main proteins:", "**Connexins**. Six make a **connexon**, which is half of one channel."),
    ("Links to:", "The same channel in the next cell, not to the cytoskeleton"),
    ("Function:", "**Communication**: ions and small molecules pass from cell to cell"),
    ("Location:", "**Cardiac** and smooth muscle, uterus, GI tract, lens and cornea, embryo"),
    ("If it fails:", "The signal does not spread. In the heart, the muscle does not contract together."),
], **JW, **m(31, 14, 59, 26.5))
box("junc", "jhemi", "Hemidesmosome", [
    ("Border:", "**Basal**. It is the only one of the five on the bottom of the cell."),
    ("What it looks like:", "**Half** a desmosome: one plaque, on one cell"),
    ("Main proteins:", "**Integrins**, which hold on to laminin in the basal lamina"),
    ("Links to:", "**Intermediate filaments** (keratin)"),
    ("Function:", "**Anchors** the cell to the **basement membrane**"),
    ("Location:", "**Skin** and other epithelia that take friction, such as the cornea and mouth"),
    ("If it fails:", "The **whole epidermis** lifts off the basement membrane: deep blisters (bullous pemphigoid)"),
], note="Half the name, half the job. If the cells came apart from each other, that is a desmosome problem.", **JW, **m(31, 34, 52.3, 49.5))
notes("junc", "jobs", "Mind map: sort the junctions by job", [
    ("Seal:", "Tight junction"),
    ("Anchor (three of them):", "Adherens junction, desmosome, hemidesmosome"),
    ("Communicate:", "Gap junction"),
    ("Order from the top of the cell down:", "**Tight, adherens, desmosome**, with gap junctions along the side and hemidesmosomes at the base"),
    ("Holds on with actin:", "Tight and adherens"),
    ("Holds on with intermediate filaments:", "Desmosome and hemidesmosome"),
], fig_h=205, write="Fill in the empty boxes on the mind map: the job in the middle row, the junction in the bottom row.")

# ------------------------------------------------------------------ simple epithelia
notes("simple", "naming", "Progression map: how to name an epithelium", [
    ("Step 1, count the layers:", "**Simple** (one), **stratified** (two or more), **pseudostratified** (looks like many, but it is one)"),
    ("Step 2, name the shape:", "**Squamous** (flat), **cuboidal** (cube), **columnar** (tall)"),
    ("Which cells decide the shape:", "The cells at the **apical** surface"),
    ("Step 3, add special features:", "Cilia, microvilli, goblet cells, keratin"),
    ("Simple or stratified, and why:", "Simple is for **crossing** (diffusion, filtration, absorption). Stratified is for **protection**."),
    ("Six jobs of epithelium:", "Protection, absorption, secretion, filtration, diffusion, sensory reception"),
], fig_h=310)
box("simple", "squamous", "Simple squamous epithelium (lung)", [
    ("Look:", "One layer of **flat**, thin cells with flat nuclei"),
    ("Job here:", "**Diffusion** of oxygen and carbon dioxide in the **alveoli**"),
    ("Also found:", "**Endothelium** (lines the heart and vessels) and **mesothelium** (serous membranes)"),
    ("Why one flat layer:", "It is the thinnest barrier, so gases and fluid cross fast. It cannot stand abrasion."),
], mark={"x": 13, "y": 50.5}, arrow={"x": 21.4, "y": 46.2})
box("simple", "squamous", "Simple squamous epithelium (glomerular capsule)", [
    ("Look:", "The thin outer wall of the capsule around the glomerulus"),
    ("Job here:", "**Filtration**: fluid from the blood filters into the **glomerular (Bowman's) capsule** of the kidney"),
    ("Compare with the lung:", "Same tissue, same reason. A thin barrier lets material cross fast."),
], **at(T, 72.5, 33.9))
box("simple", "duct", "Simple cuboidal epithelium", [
    ("Look:", "One layer of **cube-shaped** cells with **round, central** nuclei"),
    ("Job:", "**Secretion** and **absorption**"),
    ("Where:", "**Kidney tubules**, small gland ducts, surface of the ovary"),
], **at(T, 57, 25))
box("simple", "columnar", "Simple columnar epithelium", [
    ("Look:", "One layer of **tall** cells with **oval** nuclei lined up near the base"),
    ("Job:", "**Absorption**; secretes mucus and enzymes"),
    ("Where:", "Digestive tract from **stomach to rectum**, gallbladder"),
], **at(RT, 78, 27))
box("simple", "columnar", "Goblet cell", [
    ("What:", "A **one-celled gland** (unicellular, exocrine)"),
    ("Secretes:", "**Mucus** (mucin plus water)"),
], **at(B, 58.5, 55))
box("simple", "columnar", "Brush border (microvilli)", [
    ("Look:", "A thin fuzzy line on the apical surface. You cannot see single microvilli with this microscope."),
    ("Job:", "More surface for absorption"),
], **at(LF, 33, 41))
box("simple", "airway", "Pseudostratified ciliated columnar epithelium", [
    ("Look:", "Nuclei at **different heights**, so it looks layered. **Every cell touches the basement membrane.**"),
    ("Job:", "Secretes mucus and **sweeps** it away"),
    ("Where:", "**Trachea** and bronchi. A type with stereocilia lines the epididymis."),
    ("Clinical:", "Smoking damages the cilia. Mucus stays, so a cough and infections follow."),
], **at(LF, 9, 50))
box("simple", "airway", "Cilia (on a slide)", [
    ("Look:", "A visible **fringe**, longer than a brush border"),
    ("Job:", "Beat to move mucus toward the throat"),
], **at(T, 33, 9))
box("simple", "airway", "Basement membrane (on a slide)", [
    ("Look:", "The pink band under the cells. It is unusually **thick** in the airway, so it is easy to find here."),
], **at(B, 52, 76))

# ------------------------------------------------------------------ stratified
box("strat", "keratin", "Stratified squamous epithelium, keratinized", [
    ("Look:", "Many layers. The deep cells have nuclei; the top layers are **flat and dead**."),
    ("Job:", "Protects against **abrasion**, **water loss** and microbes"),
    ("Where:", "**Skin** (epidermis)"),
], **at(RT, 86, 72))
box("strat", "keratin", "Keratin layer", [
    ("Look:", "Pink sheets with **no nuclei**"),
    ("Protein:", "**Keratin**, tough and water-resistant"),
    ("Why it works:", "It rubs off and is replaced from below"),
], **at(LF, 17, 58))
box("strat", "wetsquam", "Stratified squamous epithelium, non-keratinized", [
    ("Look:", "Many layers, flat on top, and the surface cells **keep their nuclei**"),
    ("Job:", "Protects **wet** surfaces from abrasion"),
    ("Where:", "**Mouth, esophagus, vagina**"),
], **at(RT, 88, 30))
box("strat", "sweat", "Stratified cuboidal epithelium", [
    ("Look:", "Usually **two layers** of cube-shaped cells around a duct. Uncommon."),
    ("Job:", "Protection, some secretion"),
    ("Where:", "Ducts of **sweat**, mammary and salivary glands"),
], **at(RT, 94.5, 50))
box("strat", "stratcol", "Stratified columnar epithelium", [
    ("Look:", "Several layers with **column-shaped** cells on top. Uncommon."),
    ("Job:", "Protection and secretion"),
    ("Where:", "**Male urethra**, large gland ducts"),
], **at(LF, 10, 41))
box("strat", "transitional", "Transitional epithelium (urothelium)", [
    ("Look:", "**Dome-shaped** surface cells when relaxed, **flat** when stretched"),
    ("Job:", "**Stretches** without tearing and holds back urine"),
    ("Where:", "**Urinary bladder**, ureters, part of the urethra"),
], **at(LF, 10.5, 55))

# ------------------------------------------------------------------ glands
box("glands", "formglands", "Exocrine gland", [
    ("Releases into:", "A **duct** that opens on a surface or into a lumen"),
    ("Examples:", "Sweat, salivary, sebaceous (oil) glands"),
], **m(66, 32, 56.4, 53))
box("glands", "formglands", "Endocrine gland", [
    ("Releases into:", "The **bloodstream**. No duct."),
    ("Product:", "**Hormones**"),
    ("Examples:", "Thyroid, adrenal, pituitary"),
], **m(68.5, 56, 75.3, 60))
box("glands", "simpleglands", "Simple tubular gland", [
    ("Duct:", "None, or one that does not branch"), ("Secretory part:", "Straight **tube**"), ("Example:", "**Intestinal glands**"),
], **m(29, 40, 20, 50))
box("glands", "simpleglands", "Simple coiled tubular gland", [
    ("Duct:", "Not branched"), ("Secretory part:", "**Coiled** tube"), ("Example:", "**Sweat** glands (merocrine)"),
], **m(66, 52, 59.2, 71))
box("glands", "simpleglands", "Simple branched acinar gland", [
    ("Duct:", "Not branched"), ("Secretory part:", "Several round **sacs** (acini)"), ("Example:", "**Sebaceous** glands"),
], **m(95, 34, 91, 50))
box("glands", "compoundglands", "Compound tubular gland", [
    ("Duct:", "**Branched**"), ("Secretory part:", "**Tubes**"), ("Example:", "**Bulbourethral** glands"),
], **m(33, 48, 26, 68))
box("glands", "compoundglands", "Compound acinar gland", [
    ("Duct:", "**Branched**"), ("Secretory part:", "Round **sacs** (acini)"), ("Example:", "**Mammary** glands"),
], **m(66.5, 40, 61.5, 62))
box("glands", "compoundglands", "Compound tubuloacinar gland", [
    ("Duct:", "**Branched**"), ("Secretory part:", "**Both** tubes and sacs"), ("Example:", "**Salivary** glands, pancreas"),
], **m(97, 52, 92.8, 74))
box("glands", "release", "Merocrine secretion", [
    ("How:", "Vesicles open by **exocytosis**"), ("The cell:", "Not harmed. Most common."), ("Example:", "**Salivary** glands, pancreas, most sweat glands"),
], **m(9, 8, 16.6, 27))
box("glands", "release", "Apocrine secretion", [
    ("How:", "The **top of the cell** pinches off with the product"), ("The cell:", "**Repairs** itself"), ("Example:", "**Mammary** glands (the fat in milk)"),
], **m(48, 8, 55, 25))
box("glands", "release", "Holocrine secretion", [
    ("How:", "The **whole cell** fills up and bursts"), ("The cell:", "**Dies**, and is replaced from below"), ("Example:", "**Sebaceous** glands"),
], note="HOLocrine: the WHOLE cell is secreted.", **m(93, 12, 86, 31))
notes("glands", "formglands", "How glands form, and how to sort them", [
    ("All glands start as:", "**Epithelium** that grows down into the connective tissue"),
    ("Then:", "Exocrine glands **keep** the connection as a duct. Endocrine glands **lose** it."),
    ("One cell or many:", "Unicellular (goblet cell) or multicellular"),
    ("Simple or compound:", "The **duct** does not branch, or it does"),
    ("Tubular or acinar:", "The shape of the **secretory part**. Acinar is also called alveolar."),
    ("What comes out:", "**Serous** (watery, with enzymes), **mucous** (thick) or mixed"),
    ("A gland that is both:", "The **pancreas**: enzymes into a duct, insulin and glucagon into the blood"),
])

# ------------------------------------------------------------------ connective tissue parts
box("parts", "spread", "Collagen fibers", [
    ("Look:", "The **thickest**: pink, wavy ribbons that do not branch"),
    ("Protein:", "**Collagen**, the most abundant protein in the body"),
    ("Job:", "**Strength**. They resist pulling."),
], **at(RT, 83.5, 45))
box("parts", "spread", "Elastic fibers", [
    ("Look:", "**Thin, dark threads** that branch"),
    ("Protein:", "**Elastin**, held on a frame of **fibrillin**"),
    ("Job:", "**Stretch and recoil**: skin, lungs, vessel walls"),
], **at(B, 40, 89))
box("parts", "spread", "Fibroblast", [
    ("Look:", "Spindle-shaped, with an oval dark nucleus"),
    ("Job:", "**Makes** the fibers and the ground substance"),
    ("Where:", "The most common cell in connective tissue proper"),
], **at(T, 48.5, 39))
box("parts", "spread", "Ground substance", [
    ("Look:", "The clear space between the fibers and cells"),
    ("Made of:", "**Water** held by **proteoglycans** and long sugars (hyaluronic acid, chondroitin sulfate)"),
    ("Job:", "Cushions, and lets nutrients pass between the blood and the cells"),
], **at(LF, 25, 63))
box("parts", "ctcells", "Macrophage", [
    ("Comes from:", "A **monocyte** that left the blood"),
    ("Job:", "**Eats** bacteria and debris (phagocytosis)"),
    ("Two kinds:", "**Fixed** (stay in one tissue) and **wandering** (travel to infection)"),
], fig_h=300, **m(3.5, 43, 10.5, 36.5))
box("parts", "ctcells", "Plasma cell", [
    ("Comes from:", "A **B lymphocyte**"),
    ("Job:", "Makes **antibodies** (the small Y shapes)"),
    ("Where:", "Wall of the digestive and respiratory tracts, lymphatic tissue"),
], **m(46.5, 5, 46.5, 17))
box("parts", "ctcells", "Adipocyte", [
    ("Look:", "One big fat droplet with the nucleus pushed to the **edge**"),
    ("Job:", "**Stores fat** (triglycerides)"),
], **m(97, 5, 93.3, 13.5))
box("parts", "ctcells", "White blood cell leaving a vessel", [
    ("Why it leaves:", "To reach an injury or infection in the tissue"),
    ("Kinds:", "Mostly neutrophils, eosinophils and lymphocytes"),
], **m(24, 64, 31.6, 67))
box("parts", "mast", "Mast cell", [
    ("Look:", "Large, packed with dark **granules**"),
    ("Releases:", "**Histamine** (opens and leaks vessels in inflammation) and **heparin** (slows clotting)"),
    ("Where:", "Along small blood vessels"),
], **at(RT, 65, 46))
notes("parts", "matrix", "Mind map: cells plus matrix", [
    ("Connective tissue =", "**Cells** + **extracellular matrix**"),
    ("Matrix =", "**Ground substance** + **fibers**"),
    ("Three fibers:", "**Collagen**, **elastic**, **reticular**"),
    ("Reticular fibers:", "Very fine, branching **collagen** (type III) with a sugar coat. They form the **stroma**, the soft frame of the spleen and lymph nodes."),
    ("The matrix sets the texture:", "Liquid in blood, firm in cartilage, hard in bone"),
], fig_h=330, write="Fill in the empty boxes on the mind map from the top down.")
notes("parts", "family", "Progression map: one parent cell", [
    ("Parent of all connective tissue:", "**Mesenchyme**, from mesoderm"),
    ("-blast:", "Immature. **Builds** matrix and divides."),
    ("-cyte:", "Mature. **Maintains** the matrix."),
    ("Rows 1 to 3 (dense tissue, cartilage, bone):", "**Fibroblast** to **fibrocyte**, **chondroblast** to **chondrocyte**, **osteoblast** to **osteocyte**"),
    ("Rows 4 and 5 (fat, blood):", "**Preadipocyte** to **adipocyte**; **hematopoietic stem cell** to **blood cells**"),
], fig_h=300)
notes("parts", "ctcells", "Epithelium or connective tissue?", [
    ("Cells and matrix:", "Epithelium: many cells, little matrix. Connective: **few cells, lots of matrix**."),
    ("Blood vessels:", "Epithelium: none. Connective: usually **many**."),
    ("Connective tissue with few or no vessels:", "**Cartilage** has none. **Tendons and ligaments** have few."),
    ("Location:", "Connective tissue is **below** the epithelium, not on a free surface"),
    ("Jobs of connective tissue:", "Support, bind, protect, insulate, store energy, transport, defend"),
])

# ------------------------------------------------------------------ connective tissue proper
box("proper", "areolar", "Areolar connective tissue (loose)", [
    ("Look:", "**Loose mix** of all three fibers with scattered cells"),
    ("Job:", "Wraps and cushions, holds tissue fluid"),
    ("Where:", "**Under epithelia**, around organs and vessels"),
    ("Clinical:", "Fluid collects here in swelling (**edema**)"),
], **at(LF, 18, 38))
box("proper", "adipose", "Adipose tissue (loose)", [
    ("Look:", "**Empty-looking** cells with thin rims. The fat washed out when the slide was made."),
    ("Job:", "Stores energy, insulates, cushions"),
    ("Where:", "Under the skin (**hypodermis**), around the kidneys and heart"),
    ("Two kinds:", "**White** (one droplet, storage) and **brown** (many droplets, makes heat; most in newborns)"),
], **at(T, 32, 28))
box("proper", "reticular", "Reticular connective tissue (loose)", [
    ("Look:", "A black, **branching net** with small round cells in it"),
    ("Job:", "Forms the **stroma** that holds other cells"),
    ("Where:", "**Lymph nodes, spleen, bone marrow**"),
], **at(B, 52, 81))
box("proper", "regular", "Dense regular connective tissue", [
    ("Look:", "Collagen packed **side by side** in one direction, with rows of fibroblasts"),
    ("Job:", "Resists pulling in **one** direction"),
    ("Where:", "**Tendons**, most **ligaments**, aponeuroses"),
    ("Clinical:", "Few vessels, so a torn tendon heals **slowly**"),
], **at(LF, 30, 45))
box("proper", "irregular", "Dense irregular connective tissue", [
    ("Look:", "Thick collagen bundles in **many directions**"),
    ("Job:", "Resists pulling from **many** directions"),
    ("Where:", "**Dermis**, capsules around organs and joints"),
], **at(LF, 10, 31.5))
box("proper", "elastic", "Elastic connective tissue", [
    ("Look:", "Rows of dark, wavy **elastic fibers**"),
    ("Job:", "**Stretches and recoils**"),
    ("Where:", "Walls of **large arteries** and bronchi, ligaments between the vertebrae"),
], **at(RT, 76, 42))
box("proper", "mesenchyme", "Mesenchyme (embryonic)", [
    ("Look:", "Irregular cells in a pale, soft matrix"),
    ("Job:", "Becomes **every other** connective tissue"),
    ("Where:", "The **embryo**"),
], **at(LF, 48, 40))
box("proper", "mucous", "Mucous connective tissue (Wharton's jelly)", [
    ("Look:", "Widely spaced **fibroblasts** (F) in a jelly-like matrix"),
    ("Job:", "Protects the vessels of the cord from being squeezed"),
    ("Where:", "**Umbilical cord**"),
], **at(B, 40, 80))

# ------------------------------------------------------------------ cartilage and bone
box("support", "hyaline", "Hyaline cartilage", [
    ("Look:", "**Smooth, glassy** matrix. The collagen is too fine to see."),
    ("Job:", "Smooth surface for joints, flexible support"),
    ("Where:", "Ends of long bones, nose, trachea, larynx, costal cartilage"),
], **at(LF, 8, 78))
box("support", "hyaline", "Chondrocyte in a lacuna", [
    ("What:", "A mature cartilage cell in its small space"),
    ("Look for it in:", "All three cartilages. Bone has lacunae too."),
], **at(B, 56, 77))
box("support", "hyaline", "Perichondrium", [
    ("What:", "The dense connective tissue sheath around cartilage"),
    ("Why it matters:", "Its vessels feed the cartilage by diffusion, because cartilage has **no vessels**. That is why cartilage **heals slowly**."),
    ("Missing on:", "Fibrocartilage and joint surfaces"),
], **at(T, 63, 26))
box("support", "elcart", "Elastic cartilage", [
    ("Look:", "Lacunae with many dark **elastic fibers** between them"),
    ("Job:", "Bends and **springs back**"),
    ("Where:", "**External ear**, **epiglottis**"),
], **at(RT, 88, 60))
box("support", "fibrocart", "Fibrocartilage", [
    ("Look:", "**Thick collagen bundles** with small rows of chondrocytes"),
    ("Job:", "Absorbs **shock**, resists compression"),
    ("Where:", "**Intervertebral discs**, knee **menisci**, pubic symphysis"),
], **at(RT, 80, 60))
box("support", "bone", "Compact bone", [
    ("Look:", "**Rings** of hard matrix around a canal, with osteocytes in lacunae"),
    ("Matrix:", "Collagen (toughness) + calcium phosphate (hardness)"),
    ("Job:", "Supports, protects, stores calcium"),
    ("Healing:", "**Has vessels**, so it heals better than cartilage"),
], note="Recognize it and know why it heals. Osteons and the rest of bone come in Module 2.", **at(RT, 72, 30))

# ------------------------------------------------------------------ blood
box("blood", "rbc", "Red blood cell (erythrocyte)", [
    ("Look:", "Pale center, **no nucleus**"), ("Job:", "Carries oxygen and some carbon dioxide"),
], **at(LF, 26, 45))
box("blood", "neut", "Neutrophil", [
    ("Look:", "Nucleus in **several lobes**"), ("Job:", "Eats **bacteria**"),
], **at(RT, 67, 72))
box("blood", "lymph", "Lymphocyte", [
    ("Look:", "**Round** nucleus fills the cell"), ("Job:", "Fights **viruses**; makes antibodies"),
], **at(RT, 61, 45))
box("blood", "mono", "Monocyte", [
    ("Look:", "**Largest**; bent nucleus"), ("Job:", "Leaves the blood and becomes a **macrophage**"),
], **at(T, 45, 29))
box("blood", "eos", "Eosinophil", [
    ("Look:", "**Orange-red** granules, two lobes"), ("Job:", "**Parasites** and allergy"),
], **at(B, 66, 82))
box("blood", "baso", "Basophil", [
    ("Look:", "**Dark purple** granules hide the nucleus"), ("Job:", "Releases **histamine** in allergy"),
], **at(LF, 36.5, 62))
box("blood", "baso", "Platelet", [
    ("Look:", "Tiny **piece** of a cell"), ("Job:", "Starts **clotting**"),
], **at(RT, 82.8, 23.5))
notes("blood", "rbc", "Why blood is a connective tissue", [
    ("It comes from:", "**Mesenchyme**, like all connective tissue"),
    ("Its matrix:", "**Plasma**, a liquid"),
    ("Its fibers:", "Dissolved proteins that show up only when blood **clots** (fibrin)"),
    ("The other fluid connective tissue:", "**Lymph**"),
])

# ------------------------------------------------------------------ membranes
box("memb", "membranes", "Cutaneous membrane", [
    ("Epithelium:", "**Keratinized stratified squamous**"),
    ("Connective tissue:", "The **dermis** (areolar and dense irregular)"),
    ("Where:", "The **skin**. The only **dry** membrane."),
    ("Job:", "Protects, limits water loss"),
], **m(12.8, 5, 12.8, 20))
box("memb", "membranes", "Mucous membrane (mucosa)", [
    ("Epithelium:", "Depends on the place; often simple columnar or stratified squamous"),
    ("Connective tissue:", "Areolar, called the **lamina propria**"),
    ("Where:", "Passages **open to the outside**: digestive, respiratory, urinary, reproductive"),
    ("Job:", "Barrier. Most secrete **mucus**."),
], **m(38, 4.5, 38, 35))
box("memb", "membranes", "Serous membrane (serosa)", [
    ("Epithelium:", "**Simple squamous** (mesothelium)"),
    ("Connective tissue:", "Thin areolar layer"),
    ("Where:", "**Closed** cavities: pleura, pericardium, peritoneum"),
    ("Job:", "**Serous fluid** lets organs slide without friction"),
], **m(63.3, 5, 63.3, 23))
box("memb", "membranes", "Synovial membrane", [
    ("Epithelium:", "**None**. It is the only one made of connective tissue alone."),
    ("Connective tissue:", "Areolar, with a surface layer of synovial cells"),
    ("Where:", "Lines the cavity of **movable joints**, but not the cartilage"),
    ("Job:", "**Synovial fluid** lubricates the joint"),
], note="In the drawing, look for the tan band under the cells. The synovial membrane does not have one.", **m(87.5, 5, 87.5, 46.5))

# ------------------------------------------------------------------ repair
notes("heal", "repair", "Progression map: how a tissue repairs itself", [
    ("1. Inflammation:", "Mast cells release **histamine**. Vessels widen and leak. A **clot** closes the gap."),
    ("What you see:", "**Redness, heat, swelling, pain**, sometimes loss of function"),
    ("2. Organization:", "**Granulation tissue** fills the gap: new capillaries and fibroblasts laying down collagen"),
    ("3a. Regeneration:", "Replaced with the **same** tissue. Function comes back."),
    ("3b. Fibrosis:", "Replaced with **scar** (dense collagen). It holds, but it does not do the old job."),
    ("Regenerate well:", "Epithelium, bone, areolar tissue, blood-forming tissue"),
    ("Regenerate poorly:", "Cartilage and skeletal muscle. **Cardiac muscle** and **neurons in the brain and spinal cord** hardly at all."),
], fig_h=290, write="Write the two endings in the empty boxes on the map.", note="Skin wound healing gets its own detail in the Skin walkthrough.")

_LAST = _n[0]

OUTRO = [
    {"stop": "end", "kind": "outro", "img": "naming", "dumps": True, "name": "Check your brain dump sheets",
     "lead": "Compare each brain dump sheet with this packet. Add anything you missed in a second color.",
     "list": [f"All {_LAST} numbered boxes in your packet are filled in", "The lecture notes boxes and the mind maps are filled in",
              "Brain dump sheets 15, 16, 17, 18 and 21 are drawn, the normal and the problem", "The questions at the end of the packet are answered"],
     "write": "Due Wednesday, January 27, before class. Bring your packet and brain dump sheets."},
    {"stop": "end", "kind": "check", "img": "naming", "name": "What each sheet should show",
     "lead": "Tick a line only if it is in your drawing **and** in the right place.",
     "checks": [
         ["Sheet 15: germ layers", [
             "Are the layers in order: **ectoderm**, **mesoderm**, **endoderm**?",
             "Do the **brain** and **epidermis** come from ectoderm?",
             "Did you give the gut **lining** to endoderm and the gut **muscle** to mesoderm?"]],
         ["Sheet 16: epithelia", [
             "Is every epithelium sitting on a **basement membrane**, with a free **apical** surface?",
             "Did you draw one layer for **simple** and many for **stratified**?",
             "Do all the cells in **pseudostratified** touch the basement membrane?",
             "Did you add **microvilli**, **cilia**, **goblet cells** and **keratin** where they belong, and one **gland**?"]],
         ["Sheet 17: junctions", [
             "Is the **tight** junction nearest the top, then **adherens**, then **desmosome**?",
             "Is the **hemidesmosome** at the bottom, on the basement membrane?",
             "Does each junction have its **protein**, its **job** and one **place**?"]],
         ["Sheet 18: connective tissues", [
             "Does each tissue show **cells**, **fibers** and **ground substance**?",
             "Do the fibers run one way in dense **regular** and many ways in dense **irregular**?",
             "Did you put **chondrocytes** and **osteocytes** in **lacunae**?",
             "Did you name **plasma** as the matrix of blood?"]],
         ["Sheet 21: body membranes", [
             "Did you label the **epithelium** and the **connective tissue** in each membrane?",
             "Is the **synovial** membrane drawn with **no** epithelium?"]]],
     "note": "Have students trade sheets and check a partner's with this list."},
]

QUESTIONS = [
    ("Epithelium and its borders", [
        ("Name the three surfaces of an epithelial cell and one structure you would find on each.", 2),
        ("Epithelium has no blood vessels. How does it stay alive, and what crosses the basement membrane to reach it?", 2),
        ("A cell has long projections with an actin core that do not beat. What are they, and why is their name misleading?", 2),
        ("An unknown slide shows many layers with flat cells on top that still have nuclei. Name the tissue and one place it is found.", 2)]),
    ("Junctions", [
        ("Patient A has blisters where skin cells have come apart from each other. Patient B has blisters where the whole epidermis has lifted off. Which junction failed in each?", 2),
        ("The bladder must hold urine without leaking between its cells. Which junction does this, and which proteins does it use?", 2),
        ("Heart muscle cells need to stay together and to contract together. Which junction does each job?", 2)]),
    ("Glands", [
        ("A gland has a branched duct that ends in round sacs. Give its full structural name.", 1),
        ("Sort these by how they release their product: sebaceous gland, salivary gland, mammary gland (the fat in milk).", 2),
        ("What makes the pancreas both an exocrine and an endocrine gland?", 2)]),
    ("Connective tissue and membranes", [
        ("Blood has no fibers you can see, yet it is a connective tissue. Give two reasons.", 2),
        ("A tendon and the dermis are both dense connective tissue. How are their fibers arranged, and how does that match the job?", 2),
        ("A broken bone usually heals faster than torn cartilage. Explain with one fact about each.", 2),
        ("You find a membrane with no epithelium. Which one is it, where is it, and what does it make?", 2)]),
]

STEPS = INTRO + STEPS_BODY + OUTRO
