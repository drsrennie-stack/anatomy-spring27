"""Turn the walkthrough narration (narr.py) into beats for atlas-based videos.
beat = dict(id, frame=(kind, args...), say=[sentences], pause=seconds, slide=label)"""
import re, html
from narr import NT, BR, NV

D = "/home/user/drsrennie-stack/new-build-bio4-solano/"
FIX = "/home/user/lec/neuro/fixed/atlas-%03d.jpg"

def parse_deck(f):
    s = open(D + f).read()
    arts = re.findall(r"<article.*?</article>", s, re.S)
    out = []
    for a in arts:
        txt = lambda x: html.unescape(re.sub(r"<[^>]+>", "", x)).strip()
        cap = re.search(r'<p class="figcap"><strong>(.*?)</strong>', a)
        sec = re.search(r'<h2[^>]*class="[^"]*\bsh\b[^"]*"[^>]*>(.*?)</h2>', a)
        hdr = re.search(r"<h2[^>]*>(.*?)</h2>", a)
        names = {}
        for n, nm in re.findall(r'<div class="box"[^>]*data-n="(\d+)"[^>]*><b><span class="n">\d+</span>(.*?)</b>', a):
            names[int(n)] = txt(nm)
        cards = []
        for st, stem, ans in re.findall(r'<div class="card" data-step="(\d+)"[^>]*><span class="stem">(.*?)</span>(?:<span class="ans(?: hid)?">(.*?)</span>)?', a):
            cards.append((int(st), txt(stem), txt(ans or "")))
        grp = re.search(r'<h2 class="grp"[^>]*>(.*?)</h2>', a)
        out.append(dict(cap=txt(cap.group(1)) if cap else "", names=names, cards=cards, grp=txt(grp.group(1)) if grp else "", draw="drawslide" in a))
    return out

DECKS = {k: parse_deck(f) for k, f in [("NT", "BIO004-M5-Slides-NervousTissue.html"), ("BR", "BIO004-M5-Slides-Brain.html"), ("NV", "BIO004-M5-Slides-Nerves.html")]}
NARR = {"NT": NT, "BR": BR, "NV": NV}

# pin slide -> (blank atlas, labeled atlas) ; None = no photo available
PHOTO = {
 ("NT", 1): (None, None), ("NT", 4): (None, 38), ("NT", 9): (None, None), ("NT", 12): (None, 36),
 ("BR", 1): (6, 5), ("BR", 2): (10, 9), ("BR", 4): (4, 3), ("BR", 5): (8, 7), ("BR", 8): (12, 11),
 ("BR", 11): (None, 13), ("BR", 15): (2, 1), ("BR", 18): (None, 23), ("BR", 19): (None, 24),
 ("BR", 21): (None, 17), ("BR", 22): (None, 18), ("BR", 26): (None, 19),
 ("NV", 1): (None, 20), ("NV", 3): (None, 21), ("NV", 6): (None, 25), ("NV", 7): (None, 26),
 ("NV", 9): (None, 28), ("NV", 10): (None, 29),
}
KEEP_NUMBERS = {("NV", 1), ("NV", 3)}

EXTRA_AFTER = {
 ("BR", 11): [dict(img=22, title="Inferior cerebrum", items=["Olfactory bulb", "Olfactory tract", "Optic nerve, chiasm and tract", "Uncus", "Parahippocampal gyrus", "Mammillary bodies", "Cerebral peduncle", "Cerebral aqueduct"], say=[
    ["Now turn the brain over. This is the inferior view of the cerebrum."],
    ["The olfactory bulb sits under the frontal lobe, and the olfactory tract runs back from it in the olfactory sulcus."],
    ["The olfactory tract carries smell information back toward the brain."],
    ["The optic nerves meet at the X shaped optic chiasm, and continue behind it as the optic tracts."],
    ["The uncus is the hook shaped bump on the medial temporal lobe, near the olfactory cortex."],
    ["The parahippocampal gyrus runs along the medial temporal lobe. It is the continuation of the cingulate gyrus."],
    ["The mammillary bodies are the two small round bumps just behind the infundibulum, on the underside of the hypothalamus."],
    ["The cerebral peduncles, or crus cerebri, are the thick columns on the front of the midbrain."],
    ["In this cut midbrain, the small hole in the center is the cerebral aqueduct, which connects the third and fourth ventricles."]])],
 ("NT", 12): [
   dict(board="cortex", say=[
    ["Two more histology slides are on your lab list: the cerebral cortex and the cerebellum. Let's draw each one the way it looks under the microscope.", "Start with the cerebral cortex. Draw the surface of the brain across the top, and a wavy line lower down where the gray matter meets the white matter."],
    ["The top band is the gray matter of the cortex. It is crowded with neuron cell bodies and glial nuclei, so on the slide it looks darker and full of small dots and shapes."],
    ["Scattered through the gray matter are the pyramidal cells. Look for a cell body shaped like a triangle, with its point aimed up toward the surface of the brain, and a round nucleus inside.", "Pyramidal cells are multipolar neurons."],
    ["From the point of the triangle, one thick dendrite runs straight up toward the surface. This is the apical dendrite, and it is the easiest way to spot a pyramidal cell.", "Smaller dendrites spread from the corners of the base, and the axon leaves the base and heads down into the white matter."],
    ["Below the gray matter is the underlying white matter. It has very few nuclei, so it looks paler and more even.", "It is made of myelinated axons, including the axons of the pyramidal cells."]]),
   dict(board="cerebellum", say=[
    ["Now the cerebellum. Under low power, each fold, called a folium, has a pale core with darker layers wrapped around it. Here we draw one piece of a folium, from the surface down."],
    ["The gray matter on the outside is the cerebellar cortex, and it has layers.", "The outer molecular layer is pale, with only a few cells.", "The inner granular layer is packed with tiny granule cells, so it stains very dark. On the slide, find this dark band first."],
    ["Right on the border between the pale molecular layer and the dark granular layer is a single row of very large cells. These are the Purkinje cells.", "Their cell bodies are shaped like a flask or a pear, and they are some of the largest neurons in the brain."],
    ["Each Purkinje cell sends a big, branching dendrite tree up into the pale molecular layer, spread out like a fan.", "Its axon goes the other way, down through the granular layer and into the white matter."],
    ["The pale core under the granular layer is the white matter.", "Together, these white matter branches form the arbor vitae, the tree of life you saw on the midsagittal brain."]]),
 ],
 ("NV", 7): [dict(img=27, title="Filum terminale and cauda equina", items=["Cauda equina", "Filum terminale"], say=[
    ["Here is a closer look at the bottom of the vertebral canal."],
    ["The cauda equina is the bundle of nerve roots filling the canal."],
    ["The filum terminale is the single thin strand in the middle, running down to anchor the cord to the coccyx."]])],
}

FIRST = ["Let's start with {x}", "First, find {x}", "We'll begin with {x}"]
MIDDLE = ["Next, we will find {x}", "Now look for {x}", "Moving on, find {x}", "Our next structure is {x}", "Now let's locate {x}",
          "Next up is {x}", "From there, find {x}", "Now we come to {x}", "Let's move on to {x}", "Then look for {x}"]
LAST = ["Last on this slide is {x}", "Finally, find {x}", "To finish this slide, find {x}"]

def words_for(deck, slide, sents, j=0, n=1):
    if (deck, slide) in KEEP_NUMBERS: return sents
    out = []
    for i, s in enumerate(sents):
        if i == 0:
            m = re.match(r"Number [a-z\-]+ is (.*)", s)
            if m:
                x = m.group(1); seed = slide * 7 + (0 if deck == "NT" else 3 if deck == "BR" else 5)
                if n == 1: s = "Find " + x
                elif j == 0: s = FIRST[seed % len(FIRST)].format(x=x)
                elif j == n - 1: s = LAST[seed % len(LAST)].format(x=x)
                else: s = MIDDLE[(seed + j) % len(MIDDLE)].format(x=x)
        out.append(s)
    return out

def slide_beats(deck, si):
    N = NARR[deck][si]; meta = DECKS[deck][si]; B = []
    bid = lambda k: f"{deck}{si:02d}-{k}"
    if "say" in N:
        B.append(dict(id=bid("title"), frame=("title", deck, si), say=N["say"], pause=1.0, slide="Title card"))
        return B
    s = N["s"]
    if meta["names"] or (deck, si) in PHOTO:
        blank, lab = PHOTO.get((deck, si), (None, None))
        names = meta["names"]; order = sorted(s)
        items = [names.get(k, f"Structure {k}") for k in order]
        title = meta["cap"]
        if blank:
            B.append(dict(id=bid("blank"), frame=("photo", FIX % blank, title, items, None, "Pause. Name each structure."),
                          say=["Here is the unlabeled view. Pause the video and try to name each structure before I go through them."], pause=3.0,
                          slide=f"Atlas slide {blank} (unlabeled)"))
        img = FIX % lab if lab else None
        lbl = (f"Atlas slide {lab} (photo)" if lab in (36, 37, 38) else f"Atlas slide {lab} (labeled)") if lab else "Structure list (no photo)"
        B.append(dict(id=bid("intro"), frame=("photo", img, title, items, None, ""), say=N.get("intro", []), pause=0.6, slide=lbl))
        for j, k in enumerate(order):
            B.append(dict(id=bid(f"s{k}"), frame=("photo", img, title, items, j, ""), say=words_for(deck, si, s[k], j, len(order)), pause=0.6, slide=lbl))
        if N.get("outro"): B[-1]["say"] = B[-1]["say"] + N["outro"]
        for ex in EXTRA_AFTER.get((deck, si), []):
            if "board" in ex:
                import whiteboard
                ttl = whiteboard.SCENES[ex["board"]][0]
                for j, sents in enumerate(ex["say"]):
                    B.append(dict(id=bid(f"{ex['board'][:3]}{j}"), frame=("board", ex["board"], j), say=sents, pause=0.8,
                                  slide=f"Whiteboard: {ttl}"))
                continue
            for j, sents in enumerate(ex["say"]):
                B.append(dict(id=bid(f"x{j}"), frame=("photo", FIX % ex["img"], ex["title"], ex["items"], None if j == 0 else j - 1, ""),
                              say=sents, pause=0.6, slide=f"Atlas slide {ex['img']} (labeled)"))
        return B
    # card slide
    cards = meta["cards"]; title = meta["cap"]; grp = meta["grp"]
    rows = [(c[1], c[2]) for c in sorted(cards)]
    draw = meta["draw"]
    for j, k in enumerate(sorted(s)):
        prompt, ans = s[k]
        say = (N.get("intro", []) if j == 0 else []) + prompt
        if draw:
            B.append(dict(id=bid(f"c{k}"), frame=("cards", title, grp, rows, j, True, draw), say=say, pause=0.8 if k < len(rows) else 4.0, slide=f"Fill-in card: {title}"))
            continue
        B.append(dict(id=bid(f"c{k}q"), frame=("cards", title, grp, rows, j, False, draw), say=say, pause=2.5, slide=f"Fill-in card: {title}"))
        B.append(dict(id=bid(f"c{k}a"), frame=("cards", title, grp, rows, j, True, draw), say=ans, pause=0.7, slide=f"Fill-in card: {title} (answer)"))
    if N.get("outro"): B[-1]["say"] = B[-1]["say"] + N["outro"]
    return B

VIDEOS = [
 ("BIO004-M5-Walkthrough-1-Nervous-Tissue-Neuron", "Nervous Tissue, Part 1: The Neuron", "NT", range(0, 8)),
 ("BIO004-M5-Walkthrough-2-Nervous-Tissue-Nerve-Cord-Glia", "Nervous Tissue, Part 2: Nerve, Cord and Glia", "NT", range(8, 16)),
 ("BIO004-M5-Walkthrough-3-Brain-Cerebrum-Brainstem", "Brain, Part 1: Cerebrum, Diencephalon and Brainstem", "BR", range(0, 14)),
 ("BIO004-M5-Walkthrough-4-Brain-Meninges-CSF-Blood", "Brain, Part 2: Meninges, CSF and Blood Supply", "BR", range(14, 29)),
 ("BIO004-M5-Walkthrough-5-Cranial-Nerves", "Nerves, Part 1: Cranial Nerves", "NV", range(0, 5)),
 ("BIO004-M5-Walkthrough-6-Spinal-Cord-Nerves", "Nerves, Part 2: Spinal Cord and Spinal Nerves", "NV", range(5, 17)),
]

def beats(v):
    base, title, deck, rng = v
    B = []
    for si in rng: B += slide_beats(deck, si)
    return B

if __name__ == "__main__":
    tot = 0
    for v in VIDEOS:
        B = beats(v); w = sum(len(" ".join(b["say"]).split()) for b in B); tot += w
        print(v[0], len(B), "beats", w, "words", round(w / 140 + sum(b["pause"] for b in B) / 60, 1), "min")
    print(tot)
