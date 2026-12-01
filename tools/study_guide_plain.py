"""Plain student wording for the study guide's "Organize the reading" step and question set titles.
Same tasks as the pre-work worksheets, said the way a student would need to hear them.
Keyed by (worksheet, item title). A worksheet item missing here makes the build stop, so nothing
slips through in the old wording."""

FORMAT = {
    'Ladder': 'Ladder',
    'Split': 'Side-by-side comparison',
    'Grid': 'Table',
    'Hub': 'Web',
    'Chain': 'Flow chart with arrows',
}

ORGANIZE = {
 # Part 1
 ('m1-intro-worksheet.html', 'The six levels of structural organization'):
   'Draw a ladder with six steps, the simplest level at the bottom. Next to each step, write one example from the body. Use your own example, not the one in the notes.',
 ('m1-intro-worksheet.html', 'The seven directional pairs'):
   'Write each pair of opposite terms side by side, like superior and inferior. Under each pair, write one sentence that uses both terms correctly. Put a star next to the two pairs you are least sure of.',
 ('m1-intro-worksheet.html', 'Planes crossed with what they divide'):
   'Make a table with the six planes down the left side. In the next column, write the two parts each plane divides the body into. In one box, draw a stick figure with the cut line on it.',
 ('m1-intro-worksheet.html', 'Body cavities'):
   'Draw two circles, one labeled ventral and one labeled dorsal. Draw lines out from each to its smaller cavities, then from each cavity to the organs inside it. Show where the diaphragm sits.',
 ('m1-intro-worksheet.html', 'Serous membrane, wall to organ'):
   'Draw arrows from the body wall to the parietal layer, then the cavity with its fluid, then the visceral layer, then the organ. Draw it three times: for the pericardium, the pleura, and the peritoneum.',
 ('m1-intro-worksheet.html', 'The mediastinum'):
   'Write "mediastinum" in the middle of the page. On one side, draw lines out to its five borders. On the other side, draw lines out to five things it contains.',
 ('m1-intro-worksheet.html', 'Quadrants and regions on one abdomen'):
   'Draw one abdomen. Draw the four quadrant lines in one color and the nine region lines in a second color. Label the organs where they sit.',
 # Part 2
 ('m1-cell-worksheet.html', 'The generalized cell'):
   'Write "cell" in a center circle. Draw three lines out to the plasma membrane, the nucleus, and the cytoplasm. Next to each, write one job it does.',
 ('m1-cell-worksheet.html', 'Permeability'):
   'Make a table with semipermeable, permeable, and impermeable down the left side. Across the top, write "Definition" and "Example." Use your own examples, not the ones in the notes.',
 ('m1-cell-worksheet.html', 'Inside the nucleus'):
   'Write "nucleus" in a center circle. Draw lines out to the nuclear envelope, nuclear pores, chromatin, chromosomes, nucleoplasm, and nucleolus. Next to each, write one job it does.',
 ('m1-cell-worksheet.html', 'Cytoplasm versus cytosol'):
   'Write cytoplasm and cytosol side by side. These are easy to mix up because one contains the other. Write which one is inside which, not just two definitions.',
 ('m1-cell-worksheet.html', 'The secretory pathway'):
   'Draw arrows from the nucleus to the rough ER, to a vesicle, to the Golgi apparatus, to a vesicle, to the plasma membrane. At each arrow, write what happens to the protein.',
 ('m1-cell-worksheet.html', 'Rough ER against smooth ER'):
   'Make a table with rough ER and smooth ER down the left side. Across the top, write structure, function, and where it sends its product next.',
 ('m1-cell-worksheet.html', 'The cytoskeleton'):
   'Write "cytoskeleton" in a center circle. Draw lines out to microfilaments, intermediate filaments, and microtubules. For each, write the protein it is made of and its job. Circle the one that builds cilia.',
 ('m1-cell-worksheet.html', '9 plus 0 against 9 plus 2'):
   'Write centrioles on one side and cilia and flagella on the other. Under each, write its microtubule arrangement. Then write the one word that tells them apart: movement.',
 # Part 3
 ('m1-tissues-worksheet.html', 'The four tissue types'):
   'Write "tissues" in a center circle. Draw four lines out, one to each tissue type. Next to each, write one job and one place in the body you would find it.',
 ('m1-tissues-worksheet.html', 'Epithelium, layers crossed with shape'):
   'Make a table with simple and stratified down the left side and squamous, cuboidal, and columnar across the top. In each box, write one place in the body you find it. Add rows for pseudostratified and transitional, and write why they do not fit the table neatly.',
 ('m1-tissues-worksheet.html', 'The five cell junctions'):
   'Make a table with the five cell junctions down the left side. Across the top, write protein, job, and one location. Put a star next to the two you are most likely to mix up.',
 ('m1-tissues-worksheet.html', 'Epithelium against connective tissue'):
   'Write epithelium on one side and connective tissue on the other. Compare them three ways: cells and matrix, blood supply, and where each is found.',
 ('m1-tissues-worksheet.html', 'What connective tissue is made of'):
   'Write "connective tissue = matrix + cells" in a center circle. Draw lines out to ground substance and the three fiber types, and separately to the six cell types. Next to each, write one job.',
 ('m1-tissues-worksheet.html', 'Blasts and cytes'):
   'Draw a ladder with two steps. On the bottom step, write that blasts build. On the top step, write that cytes maintain. Next to the steps, write three blast and cyte pairs.',
 ('m1-tissues-worksheet.html', 'How a gland releases its product'):
   'Draw three short arrow sequences, one each for merocrine, apocrine, and holocrine glands. At the end of each, draw what happens to the gland cell. That difference is how the three types are classified.',
 ('m1-tissues-worksheet.html', 'Cartilage and bone'):
   'Make a table with hyaline cartilage, elastic cartilage, fibrocartilage, and compact bone down the left side. Across the top, write matrix, cells, perichondrium (yes or no), and location.',
 # Part 4
 ('m1-integumentary-worksheet.html', 'The five strata'):
   'Draw a ladder with five steps, stratum basale at the bottom. Next to each step, write what the keratinocyte is doing at that level. If you use a memory trick, write it in the margin, not on the ladder.',
 ('m1-integumentary-worksheet.html', 'The four cells of the epidermis'):
   'Write "epidermis" in a center circle. Draw lines out to the keratinocyte, melanocyte, intraepidermal macrophage, and Merkel cell. For each, write its percentage, its job, and which stratum it lives in.',
 ('m1-integumentary-worksheet.html', 'Melanin transfer'):
   'Draw arrows showing the steps: the melanocyte sends a projection between keratinocytes, the granules enter the keratinocyte, and the granules cluster over its nucleus. Draw that last step as a picture, not just words.',
 ('m1-integumentary-worksheet.html', 'Papillary against reticular dermis'):
   'Write papillary on one side and reticular on the other. For each, write how much of the dermis it makes up, its fibers, and what is found in it. Then add the three structures found inside a dermal papilla.',
 ('m1-integumentary-worksheet.html', 'The four skin glands'):
   'Make a table with sebaceous, eccrine, apocrine, and ceruminous glands down the left side. Across the top, write where they are, what they secrete, where the duct opens, and when they become active.',
 ('m1-integumentary-worksheet.html', 'The nail'):
   'Write "nail" in a center circle. Draw lines out to the nail body, free edge, root, lunula, hyponychium, eponychium, and matrix. Next to each, write one line on what it is or does.',
 ('m1-integumentary-worksheet.html', 'Thermoregulation, both directions'):
   'Start with one box for body temperature. Draw one set of arrows for too warm and another for too cold. Show what the blood vessels and sweat glands do in both, and add shivering where it belongs.',
 # Part 5
 ('m2-bone-worksheet.html', 'The three cartilages'):
   'Make a table with hyaline, elastic, and fibrocartilage down the left side. Across the top, write fibers, texture, one location, and a joint where you find it.',
 ('m2-bone-worksheet.html', 'Gross anatomy of a long bone'):
   'Draw one long bone. Label the diaphysis, epiphysis, metaphysis, medullary cavity, articular cartilage, periosteum, endosteum, epiphyseal line, and red and yellow marrow. Draw it, do not just list the parts.',
 ('m2-bone-worksheet.html', 'The osteon'):
   'Draw an osteon with the central canal in the middle. Label the lamellae, lacunae, canaliculi, perforating canal, and the interstitial and circumferential lamellae. This is the structure from this chapter that shows up most on exams.',
 ('m2-bone-worksheet.html', 'Compact against spongy bone'):
   'Write compact bone on one side and spongy bone on the other. For each, write its structural unit, what fills its spaces, and where it is found in a long bone. Add what gives each one away on a slide.',
 ('m2-bone-worksheet.html', 'The four bone cells'):
   'Draw a ladder with three steps: osteogenic cell, then osteoblast, then osteocyte. Draw the osteoclast off to the side, because it comes from a different cell line. Next to each, write what it does.',
 ('m2-bone-worksheet.html', 'Intramembranous against endochondral ossification'):
   'Write intramembranous on one side and endochondral on the other. For each, write the tissue it starts from and which bones it builds.',
 ('m2-bone-worksheet.html', 'The five zones of the growth plate'):
   'Draw a ladder with five steps. Put the resting zone at the top, next to the epiphysis, and the ossification zone at the bottom, next to the diaphysis. Next to each step, write what the cartilage cells are doing.',
 # Part 6
 ('m3-vessels-blood-worksheet.html', 'Blood, composition'):
   'Draw a test tube of blood after it is spun. Label the plasma (with its three main proteins), the buffy coat, and the red blood cell layer. Write the percentage next to each layer.',
 ('m3-vessels-blood-worksheet.html', 'The five leukocytes'):
   'Make a table with the five white blood cells down the left side, from most common to least common. Across the top, write granular or agranular, nucleus, granules, and how it defends the body.',
}

SET_TITLES = {
 'Directional relationships': 'Directional terms',
 'Planes and sections': 'Planes and sections',
 'Cavities and membranes': 'Cavities and membranes',
 'Locate it': 'Find it on the body',
 'Structure to job': 'Name the structure from its job',
 'Predict the failure': 'Predict what goes wrong',
 'Tell it apart': 'Explain the difference',
 'Name it from the description': 'Name the tissue from its description',
 'Junctions and consequences': 'What happens when a junction fails',
 'Connective tissue and glands': 'Connective tissue and glands',
 'Layers and cells': 'Layers and cells',
 'Color and pigment': 'Skin color',
 'Structures and consequences': 'What happens when a structure is damaged',
 'Name it': 'Fill in the name',
 'Predict it': 'Predict what happens',
}

# Small wording fixes to drawing prompts on the web page (competency, prompt letter, field): new text
PROMPT_FIX = {
 (11, 'B', 'form'): 'Three connected boxes',
 (15, 'A', 'then'): 'Mark the one layer that gives rise to only one tissue type.',
 (23, 'B', 'then'): 'Draw an arrow up the ladder to show which way the keratinocytes move as they mature.',
 (30, 'B', 'then'): 'Circle the one structure that appears on the left and never on the right, and name it. That structure is how you tell compact bone on a slide.',
}
