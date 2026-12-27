"""Walkthrough spec: L04 Muscle and nervous tissue (Mon Feb 1, 2027, TBL 2). Competencies 19 and 20.

Image: her Tissues deck slide "Muscle tissue (Digital Atlas) and the neuron slide" (img/m1-tissues-muscle-nerve.jpg).
l04-figures/clean.py paints out the six unlabeled leader lines on the neuron panel; her cardiac arrow stays (box 7).
Facts come from her deck and m1-tissues-notes.html. Anatomy only: structure and one-line jobs, no physiology.
"""

LESSON = {
    "id": "l04", "file": "walk-l04-muscle-nervous",
    "eyebrow": "BIO 004 · Walkthrough · Mon Feb 1",
    "title": "Muscle and nervous", "accent": "tissue",
    "due": "Monday, February 1, before TBL 2",
    "competencies": "19, 20", "exam": "Midterm Exam I",
    "img_dir": "img/walk/l04",
}

IMAGES = {
    "mn": ("mn.jpg", 1920, 1080, "Four micrographs: skeletal muscle, cardiac muscle with an arrow at an intercalated disc, smooth muscle, and a large neuron among small glial nuclei"),
}

STOPS = [
    {"id": "start", "name": "Start"},
    {"id": "muscle", "name": "Three muscle tissues", "dump": "brain dump sheet **19** (Muscle tissue identification)."},
    {"id": "nerve", "name": "Nervous tissue", "dump": "brain dump sheet **20** (Nervous tissue identification)."},
    {"id": "end", "name": "Check it"},
]

INTRO = [{
    "stop": "start", "kind": "intro", "img": "mn", "name": "Muscle or nerve: what do you see?",
    "lead": "Four tissues on one slide. For each one, ask: **Are there stripes? What shape are the cells? How many nuclei, and where?**",
    "list": ["Muscle: look for **striations**, the **cell shape** and the **number and position of nuclei**",
             "Nervous tissue: find the **large neuron** and the many **small glial nuclei** around it"],
    "write": "Fill in your note packet as you watch. Every number on the screen matches a numbered box in the packet. After each topic, draw it on the brain dump sheet named in the packet.",
    "note": "Pre-work for TBL 2 on Monday, February 1.",
}]

SK = {"x": 26.6, "y": 27.7, "s": 2.4}
CA = {"x": 75.8, "y": 27.7, "s": 2.4}
SM = {"x": 26.5, "y": 75.8, "s": 2.4}
NE = {"x": 75.5, "y": 75.8, "s": 2.4}

STEPS_BODY = [
    {"stop": "muscle", "n": 1, "img": "mn", "name": "Skeletal muscle", "mark": {"x": 9.5, "y": 10}, "zoom": SK,
     "rows": [["Look:", "Long, **cylindrical** fibers, **striated**, **many nuclei** at the edge"],
              ["Control:", "**Voluntary**"],
              ["Job:", "Movement, posture, heat"],
              ["Where:", "Attached to bones (and to the skin in the face)"]],
     "note": "Ask: why does one skeletal muscle fiber have many nuclei? (It forms from many cells that fuse.)"},
    {"stop": "muscle", "n": 2, "img": "mn", "name": "Cardiac muscle", "mark": {"x": 89, "y": 10}, "zoom": CA,
     "rows": [["Look:", "**Branching** cells, **striated**, usually **one central nucleus**, joined end to end by **intercalated discs**"],
              ["Control:", "**Involuntary**"],
              ["Job:", "Pumps blood"],
              ["Where:", "Heart wall only"]]},
    {"stop": "muscle", "n": 3, "img": "mn", "name": "Smooth muscle", "mark": {"x": 9.5, "y": 58}, "zoom": SM,
     "rows": [["Look:", "**Spindle-shaped** cells (thick in the middle, tapered ends), **no striations**, **one central nucleus**"],
              ["Control:", "**Involuntary**"],
              ["Job:", "Moves substances through hollow organs"],
              ["Where:", "Walls of hollow organs: intestines, bladder, uterus, blood vessels"]]},
    {"stop": "muscle", "n": 4, "img": "mn", "name": "Striations", "mark": {"x": 44.5, "y": 25}, "arrow": {"x": 36.5, "y": 24.5},
     "more": [{"x": 89, "y": 39.5, "arrow": {"x": 82.5, "y": 39.5}}],
     "rows": [["What:", "Light and dark **bands** across the fiber, made by contractile proteins lined up in rows"],
              ["Seen in:", "**Skeletal** and **cardiac** muscle. **Never smooth.**"],
              ["On the picture:", "Both 4s: one in skeletal muscle, one in cardiac muscle"]],
     "note": "Have students find the bands in both panels before moving on."},
    {"stop": "muscle", "n": 5, "img": "mn", "name": "Nuclei of a skeletal muscle fiber", "mark": {"x": 44.5, "y": 17.5}, "arrow": {"x": 32.6, "y": 17.4}, "zoom": SK,
     "rows": [["Look:", "**Many** flat nuclei per fiber, pushed to the **edge**, just under the cell membrane"],
              ["Compare:", "Cardiac and smooth muscle cells have **one** nucleus in the **center**"]]},
    {"stop": "muscle", "n": 6, "img": "mn", "name": "Intercalated disc", "mark": {"x": 63.3, "y": 19.2}, "zoom": CA,
     "rows": [["What:", "The dark line where **two cardiac cells join** end to end"],
              ["Made of:", "Desmosomes and gap junctions"],
              ["Job:", "Holds the cells together and lets the impulse spread from cell to cell"],
              ["Seen in:", "**Cardiac muscle only**"]],
     "note": "Her arrow on the slide points to this disc."},
    {"stop": "muscle", "n": 7, "img": "mn", "name": "Nucleus of a smooth muscle cell", "mark": {"x": 44.5, "y": 66.5}, "arrow": {"x": 35.9, "y": 66.3}, "zoom": SM,
     "rows": [["Look:", "**One**, **central**, long and **cigar-shaped**"],
              ["Tip:", "Each nucleus sits in the thick middle of its spindle-shaped cell"]]},
    {"stop": "muscle", "kind": "notes", "img": "mn", "name": "Tell the three muscle tissues apart",
     "rows": [["Striated, many nuclei at the edge, voluntary:", "Skeletal"],
              ["Striated, branching, one central nucleus, intercalated discs:", "Cardiac"],
              ["No striations, spindle cells, one central nucleus:", "Smooth"]]},
    {"stop": "nerve", "n": 8, "img": "mn", "name": "Nervous tissue", "mark": {"x": 57.5, "y": 93}, "zoom": NE,
     "rows": [["Look:", "**Large neurons** with long branching processes, surrounded by many **small glial nuclei**"],
              ["Two cell types:", "**Neurons** carry signals. **Neuroglia** support them."],
              ["Job:", "Detects change and carries electrical signals"],
              ["Where:", "Brain, spinal cord, nerves"]]},
    {"stop": "nerve", "n": 9, "img": "mn", "name": "Cell body of the neuron", "mark": {"x": 93.5, "y": 77}, "arrow": {"x": 78.5, "y": 75}, "zoom": NE,
     "rows": [["What:", "The wide central part of the neuron (also called the soma)"],
              ["Holds:", "The **nucleus**"],
              ["Connects to:", "The dendrites and the axon both leave from it"]]},
    {"stop": "nerve", "n": 10, "img": "mn", "name": "Nucleus with its nucleolus", "mark": {"x": 93.5, "y": 69.5}, "arrow": {"x": 76.3, "y": 72}, "zoom": NE,
     "rows": [["Look:", "A large, pale, round **nucleus** with one dark dot inside, the **nucleolus**"],
              ["Tip:", "A visible nucleolus is a clue that you are looking at a neuron, not a glial cell"]]},
    {"stop": "nerve", "n": 11, "img": "mn", "name": "Dendrite", "mark": {"x": 57.5, "y": 63}, "arrow": {"x": 74, "y": 62.5}, "zoom": NE,
     "rows": [["Look:", "**Short, branching** processes coming off the cell body"],
              ["Direction:", "Carry signals **toward** the cell body"],
              ["How many:", "A multipolar neuron has **many** dendrites and **one** axon"]]},
    {"stop": "nerve", "n": 12, "img": "mn", "name": "Neuroglia (nuclei)", "mark": {"x": 93.5, "y": 62}, "arrow": {"x": 83.5, "y": 71.6}, "zoom": NE,
     "rows": [["Look:", "The many **small dark dots** around the neuron are glial nuclei"],
              ["Number:", "Much **smaller** and far **more numerous** than neurons"],
              ["Job:", "Support, protect and nourish neurons. They do **not** carry signals."]],
     "note": "The dots are glial nuclei; the glial cell bodies themselves barely show in this stain."},
    {"stop": "nerve", "kind": "notes", "img": "mn", "name": "Parts of a multipolar neuron",
     "rows": [["Cell body:", "Holds the nucleus with its prominent nucleolus"],
              ["Dendrites:", "Short branching processes that carry signals toward the cell body"],
              ["Axon hillock:", "The cone-shaped region where the axon leaves the cell body"],
              ["Axon:", "The single long process that carries signals away from the cell body; it can be up to about a meter long"],
              ["Axon terminals:", "The branched endings that pass the signal to the next cell"]]},
]

OUTRO = [
    {"stop": "end", "kind": "outro", "img": "mn", "dumps": True, "name": "Check your brain dump sheets",
     "lead": "Compare each brain dump sheet with this packet. Add anything you missed in a second color.",
     "list": ["All 12 numbered boxes in your packet are filled in", "The lecture notes boxes are filled in",
              "Brain dump sheets 19 and 20 are drawn", "The questions at the end of the packet are answered"],
     "write": "Due Monday, February 1, before TBL 2. Bring your packet and brain dump sheets to class."},
    {"stop": "end", "kind": "check", "img": "mn", "name": "What each sheet should show",
     "lead": "Tick each box only if it is on your sheet **and** in the right place.",
     "checks": [
         ["Sheet 19: muscle tissue", [
             "Did you draw **skeletal** muscle as long parallel fibers with **striations** and **many nuclei at the edge**?",
             "Did you draw **cardiac** muscle as **branching** striated cells with **one central nucleus** and an **intercalated disc**?",
             "Did you draw **smooth** muscle as **spindle-shaped** cells with **no striations** and **one central nucleus**?",
             "Did you write **voluntary** or **involuntary** and one place for each?"]],
         ["Sheet 20: nervous tissue", [
             "Did you draw a **multipolar neuron** with a **cell body**, a **nucleus with a nucleolus**, **many dendrites** and **one axon**?",
             "Did you label the **axon hillock** and the **axon terminals**?",
             "Did you draw small **glial nuclei** around the neuron and label them **neuroglia**?",
             "Did you add arrows showing signals going **toward** the cell body in dendrites and **away** in the axon?"]]],
     "note": "Have students trade sheets and check a partner's with this list."},
]

QUESTIONS = [
    ("Muscle tissue", [
        ("A tissue has long fibers with stripes and many nuclei along the edge of each fiber. Name it and say whether it is voluntary.", 1),
        ("You see striated, branching cells joined by dark lines. Name the tissue, the dark lines, and the one organ where you find it.", 2),
        ("Two muscle tissues are striated. Which one is not, and what does it look like instead?", 2),
        ("Each cardiac and smooth muscle cell has one nucleus. Where in the cell does it sit, and how is that different from skeletal muscle?", 2),
        ("Name the two kinds of cell junctions inside an intercalated disc.", 1)]),
    ("Nervous tissue", [
        ("Name the two kinds of cells in nervous tissue, and say which is more numerous.", 1),
        ("On a slide, how do you tell the neuron apart from the glial cells around it? Give two clues.", 2),
        ("Put in order, from where a signal enters the neuron to where it leaves: axon, cell body, axon terminals, dendrites, axon hillock.", 2),
        ("A multipolar neuron has how many axons, and how many dendrites?", 1)]),
]

STEPS = INTRO + STEPS_BODY + OUTRO
