# L01 lecture content: BIO 004 Human Anatomy, Spring 2027
# Source: Dr. Rennie's Foundations slides (BIO004-M1-Slides-Foundations.html),
# m1-cavities-notes.html, and the competency master CSV.
# Each competency: read it, teach it, two practice questions, walk through
# why the right answer is right and why every wrong answer is wrong.

LESSON = {
    "code": "L01",
    "title": "Introduction: The Language of Anatomy",
    "date": "Wednesday, January 20, 2027",
    "exam": "Midterm Exam I (Wednesday, February 10)",
}

# Visual types:
#   ("state", "03_12")              one of her slide-deck frames
#   ("points", title, [lines])      text card; "Term|explanation" lines get a bold term
#   ("table", title, head, rows)
#   ("grid9",) / ("quad",)          drawn grids
#   ("nest", title, [levels])       nested boxes (cavities)

C = []

# ---------------------------------------------------------------- 1
C.append(dict(
    n=1, name="Levels of structural organization",
    statement="List the six levels of structural organization in order from chemical to organismal and state what each level contains.",
    teach=[
        (("points", "Six levels, simplest to most complex", [
            "Chemical|atoms and molecules",
            "Cellular|the cell, the smallest living unit",
            "Tissue|a group of similar cells with one common job",
            "Organ|two or more tissue types forming one structure",
            "Organ system|organs that share one broad function",
            "Organismal|the whole person",
        ]), [
            "Anatomy is organized in levels, and each level is built from the one below it.",
            "There are six levels, and you need them in order, from simplest to most complex.",
        ]),
        (("points", "Build it from the bottom up", [
            "Chemical|atoms join to form molecules, such as water, proteins and DNA",
            "Cellular|molecules are organized into cells, such as a smooth muscle cell",
            "Tissue|similar cells form tissues; there are four types: epithelial, connective, muscle and nervous",
        ]), [
            "The chemical level is atoms, and the molecules they form, such as water, proteins and DNA.",
            "Molecules are organized into cells. The cell is the smallest unit that is alive.",
            "A tissue is a group of similar cells that share one common job.",
            "You will meet the four tissue types soon: epithelial, connective, muscle and nervous.",
        ]),
        (("points", "Then up to the whole person", [
            "Organ|two or more tissue types in one structure; the stomach wall has all four",
            "Organ system|organs working together; the stomach belongs to the digestive system",
            "Organismal|all the organ systems together make one living person",
        ]), [
            "An organ is a distinct structure made of two or more tissue types.",
            "The stomach is a good example. Its wall has epithelium on the inside, connective tissue, smooth muscle, and nerves.",
            "Organs that share one broad function form an organ system, like the digestive system.",
            "All of the organ systems together make the organism, the whole person.",
            "Here is the key test. If it is one kind of cell, think tissue. If it combines several tissue types into one structure, think organ.",
        ]),
        (("state", "03_12"), [
            "This is the same list on your note sheet. Write each level with what it contains.",
        ]),
    ],
    questions=[
        dict(dok=2,
             stem="A biopsy of the stomach wall shows epithelium lining the inside, connective tissue beneath it, and layers of smooth muscle. Which statement best explains why the stomach is classified as an organ and not a tissue?",
             opts=["Its cells all look alike and share a single job.",
                   "It is one structure built from two or more different tissue types.",
                   "It works together with the esophagus and the intestines.",
                   "Its cells are made of atoms and molecules."],
             ans=1,
             why=["This is the definition of a tissue, not an organ. The biopsy shows three different tissue types, so the cells do not all look alike.",
                  "Correct. An organ is defined by combining two or more tissue types into one structure. The biopsy shows epithelium, connective tissue and smooth muscle together.",
                  "This describes the organ system level. Working with other organs is what makes the digestive system, not what makes the stomach an organ.",
                  "This is true of every level above chemical, so it cannot explain why the stomach is an organ in particular."],
             tip="Before you look at the choices, ask yourself what the definition of an organ is. Then pick the choice that matches that definition and only that definition."),
        dict(dok=3,
             stem="A student writes this sequence on an exam: chemical, tissue, cellular, organ, organ system, organismal. Which change makes the sequence correct, and why?",
             opts=["Swap tissue and cellular, because a tissue is made of cells.",
                   "Swap organ and organ system, because systems are smaller than organs.",
                   "Move chemical to the end, because molecules are the most complex level.",
                   "No change is needed, because tissues come before cells."],
             ans=0,
             why=["Correct. Each level is built from the one below it. A tissue is a group of cells, so cells must come before tissues.",
                  "An organ system is made of several organs, so organs come first. The student had these two in the right order.",
                  "Chemical is the simplest level, not the most complex. Atoms and molecules are the building blocks of everything above them.",
                  "Cells come before tissues, so the sequence is wrong as written."],
             tip="For a sequence question, test each neighbor pair with the phrase \"is made of.\" A tissue is made of cells. An organ is made of tissues. The pair that fails the test is the error."),
    ],
))

# ---------------------------------------------------------------- 2
C.append(dict(
    n=2, name="Anatomical position",
    statement="Place the body in anatomical position, define supine and prone, and explain why anatomical position is the fixed reference for every directional term.",
    teach=[
        (("points", "Anatomical position", [
            "Standing|erect, facing forward, eyes forward",
            "Feet|flat on the floor",
            "Arms|at the sides",
            "Palms|facing forward, thumbs pointing away from the body",
        ]), [
            "Anatomical position is the standard starting pose for describing the body.",
            "The body stands erect, with the eyes facing forward and the feet flat on the floor.",
            "The arms hang at the sides, and the palms face forward, so the thumbs point away from the body.",
            "The palms are the part students forget. In anatomical position, the palms face forward.",
        ]),
        (("points", "Two more rules", [
            "Right and left|always the patient's right and left, never yours",
            "Supine|lying face up",
            "Prone|lying face down",
        ]), [
            "Right and left always mean the patient's right and left, never yours.",
            "When you face someone, their right side is on your left.",
            "Two terms describe a body that is lying down. Supine means lying face up. Prone means lying face down.",
        ]),
        (("points", "Why one fixed reference?", [
            "The problem|real bodies move, bend and lie down",
            "The fix|every direction is described as if the body were in anatomical position",
            "Example|the thumb is lateral to the little finger, even when the palm is turned backward",
        ]), [
            "Here is why this matters. Real bodies move, bend, and lie down.",
            "If directions changed every time the patient moved, two clinicians could describe the same spot in opposite ways.",
            "So every directional term is defined as if the body were in anatomical position, no matter how the person is actually lying.",
            "For example, the thumb is always lateral to the little finger, even when the palm is turned backward.",
        ]),
        (("state", "04_08"), [
            "This is the anatomical position slide from your note sheet. Fill in each blank.",
        ]),
    ],
    questions=[
        dict(dok=3,
             stem="A patient lies prone with the arms raised over the head. The chart notes a cut on the lateral side of the forearm. Where is the cut?",
             opts=["On the thumb side of the forearm, as defined in anatomical position.",
                   "On the side of the forearm facing the ceiling.",
                   "On the side of the forearm farthest from the patient's head.",
                   "It cannot be located until the patient stands up."],
             ans=0,
             why=["Correct. Directional terms always refer to anatomical position. In anatomical position the palms face forward, so the lateral forearm is the thumb side. That does not change when the patient lies down.",
                  "The side facing the ceiling depends on how the patient is lying. A directional term never depends on the current posture.",
                  "This mixes up lateral with a term like distal or inferior. Lateral means away from the midline.",
                  "There is no need to move the patient. Anatomical position is an imagined reference, so the term is clear in any posture."],
             tip="When a question gives you an unusual posture, it is usually a distractor. Mentally put the body back in anatomical position, then apply the term."),
        dict(dok=2,
             stem="You stand facing a patient who is in anatomical position. A note describes a rash on the patient's left forearm. On which side of your view will you find it?",
             opts=["On your left.",
                   "On your right.",
                   "In the middle, on the midline.",
                   "It depends on which way the palms are facing."],
             ans=1,
             why=["This uses your left instead of the patient's left. That is the most common error on this topic.",
                  "Correct. Right and left always belong to the patient. When you face the patient, the patient's left side is on your right.",
                  "A forearm is a limb, so it is never on the midline.",
                  "The palms do not change which side is left. In anatomical position the palms face forward anyway."],
             tip="Picture yourself turning around and standing inside the patient's body. Their left hand becomes your left hand."),
    ],
))

# ---------------------------------------------------------------- 3
C.append(dict(
    n=3, name="Anatomical planes and sections",
    statement="Name the sagittal, midsagittal, parasagittal, frontal, transverse, and oblique planes and state the two parts each divides the body into.",
    teach=[
        (("points", "Plane and section", [
            "Plane|an imaginary flat surface passing through the body",
            "Section|the cut surface a plane produces",
        ]), [
            "A plane is an imaginary flat surface that passes through the body.",
            "A section is the cut surface that a plane produces. So you cut along a plane, and you look at a section.",
        ]),
        (("table", "The planes and what they divide", ["Plane", "Orientation", "Divides the body into"], [
            ["Sagittal", "Vertical", "Right and left parts"],
            ["Midsagittal (median)", "Vertical, on the midline", "Equal right and left halves"],
            ["Parasagittal", "Vertical, off the midline", "Unequal right and left parts"],
            ["Frontal (coronal)", "Vertical", "Anterior and posterior parts"],
            ["Transverse (horizontal)", "Horizontal", "Superior and inferior parts"],
            ["Oblique", "At an angle", "Two angled portions"],
        ]), [
            "A sagittal plane is vertical and divides the body into right and left parts.",
            "If the sagittal plane runs exactly down the midline, it is midsagittal, also called median, and the halves are equal.",
            "If it is off the midline, it is parasagittal, and the right and left parts are unequal.",
            "A frontal plane, also called coronal, is also vertical, but it divides the body into anterior and posterior parts.",
            "A transverse plane is horizontal. It divides the body into superior and inferior parts. The cut is called a cross section.",
            "An oblique plane passes at an angle between horizontal and vertical, and it produces two angled portions.",
        ]),
        (("state", "09_10"), [
            "Here are the planes on your slide. Find each one on the figure.",
            "A quick memory trick: the frontal plane separates your front from your back, and the sagittal plane follows the line of an arrow shot straight through you from front to back.",
            "In the clinic, a standard CT scan shows transverse sections, the body seen as a series of cross sections.",
        ]),
    ],
    questions=[
        dict(dok=2,
             stem="A CT image shows a single slice of the abdomen. The liver, both kidneys, and a vertebra are visible, surrounded by a ring of the abdominal wall. Which plane produced this section?",
             opts=["Transverse", "Frontal", "Midsagittal", "Parasagittal"],
             ans=0,
             why=["Correct. A ring of body wall with organs inside it is a cross section. Only a horizontal, transverse plane cuts all the way around the body like that.",
                  "A frontal section would show the front or back half of the body standing upright. You would not see a complete ring of body wall.",
                  "A midsagittal section runs down the midline. You could not see both kidneys, because one sits on each side of the midline.",
                  "A parasagittal section also runs vertically, off center. It would show one kidney at most, and no ring of body wall."],
             tip="Ask what shape the cut would make. A ring means the plane went around the body, which means horizontal."),
        dict(dok=3,
             stem="A section passes vertically through the right eye, the right nipple, and the right knee. Which statement is correct?",
             opts=["It is a parasagittal section that divides the body into unequal right and left parts.",
                   "It is a midsagittal section that divides the body into equal halves.",
                   "It is a frontal section that divides the body into anterior and posterior parts.",
                   "It is a transverse section that divides the body into superior and inferior parts."],
             ans=0,
             why=["Correct. The cut is vertical and runs front to back, so it is sagittal. It passes through the right eye, not the nose, so it is off the midline. That makes it parasagittal, with unequal parts.",
                  "A midsagittal cut must run on the midline, through the nose and the navel. This cut is off to the right.",
                  "A frontal cut is vertical, but it runs side to side. It could not pass through just the right eye, the right nipple and the right knee in one line.",
                  "A transverse cut is horizontal. Points at the eye, the chest and the knee are at different heights, so a horizontal plane cannot pass through all three."],
             tip="Answer two questions in order. First, is it vertical or horizontal? Second, if it is vertical, which way does it run, and is it on the midline?"),
    ],
))

# ---------------------------------------------------------------- 4
C.append(dict(
    n=4, name="Directional terms",
    statement="Use the paired directional terms precisely, including superior and inferior, anterior and posterior, medial and lateral, proximal and distal, superficial and deep, cranial and caudal, and ipsilateral and contralateral.",
    teach=[
        (("points", "Directional terms always compare two things", [
            "Superior / inferior|toward the head, or above / away from the head, or below",
            "Anterior (ventral) / posterior (dorsal)|toward the front / toward the back",
            "Medial / lateral|toward the midline / away from the midline",
            "Intermediate|between a medial and a lateral structure",
        ]), [
            "Directional terms describe where one structure is compared with another. They always compare two things.",
            "Superior means toward the head, or above. Inferior means away from the head, or below.",
            "Anterior means toward the front, and posterior means toward the back. In humans, anterior is the same as ventral, and posterior is the same as dorsal.",
            "Medial means toward the midline. Lateral means away from it. A structure between the two is intermediate.",
            "For example, the sternum is medial to the arms, and the arms are lateral to the sternum.",
        ]),
        (("state", "10_20"), [
            "Here are those terms on the figure. Each arrow points in the direction the term describes.",
        ]),
        (("points", "More pairs", [
            "Proximal / distal|closer to / farther from where a limb attaches to the trunk; limbs only",
            "Superficial / deep|toward the body surface / away from the surface",
            "Cranial (cephalic) / caudal|toward the head / toward the tail end",
            "Ipsilateral / contralateral|on the same side / on the opposite side",
        ]), [
            "Proximal means closer to where a limb attaches to the trunk. Distal means farther away. Use these two for limbs only.",
            "So the elbow is proximal to the wrist, and the wrist is distal to the elbow.",
            "Superficial means toward the body surface. Deep means away from it. The skin is superficial to the skeletal muscles.",
            "Cranial, also called cephalic, means toward the head. Caudal means toward the tail end.",
            "Ipsilateral means on the same side. Contralateral means on the opposite side. The right lung and the right kidney are ipsilateral. The right lung and the left kidney are contralateral.",
        ]),
    ],
    questions=[
        dict(dok=3,
             stem="Which statement uses a directional term correctly?",
             opts=["The knee is proximal to the hip.",
                   "The heart is lateral to the lungs.",
                   "The wrist is distal to the elbow.",
                   "The nose is proximal to the eyes."],
             ans=2,
             why=["Backwards. The hip is closer to where the lower limb attaches to the trunk, so the knee is distal to the hip.",
                  "Backwards. The heart sits near the midline, between the lungs, so the heart is medial to the lungs.",
                  "Correct. Along the upper limb, the elbow is closer to the trunk and the wrist is farther away. That makes the wrist distal to the elbow.",
                  "Proximal and distal are used for limbs only. The nose is on the face, so the correct term is medial: the nose is medial to the eyes."],
             tip="Treat each choice as a true or false statement. Say it out loud with the opposite term. If the reversed sentence sounds right, the original is wrong."),
        dict(dok=3,
             stem="A stroke damages the right side of a patient's brain, and the patient has weakness in the left arm. Which term describes the side of the weakness compared with the side of the brain injury?",
             opts=["Contralateral", "Ipsilateral", "Lateral", "Distal"],
             ans=0,
             why=["Correct. The injury is on the right and the weakness is on the left. Opposite sides is contralateral.",
                  "Ipsilateral means the same side. The weakness and the injury are on opposite sides.",
                  "Lateral means away from the midline. It describes a position on one side, not a comparison between the two sides of the body.",
                  "Distal compares positions along a limb. It does not compare the right and left sides of the body."],
             tip="Identify exactly what is being compared. Here it is two sides of the body, so the answer must be one of the side terms: ipsilateral or contralateral."),
    ],
))

# ---------------------------------------------------------------- 5
C.append(dict(
    n=5, name="Regional terms",
    statement="Identify the major anterior and posterior regional terms and sort each as axial or appendicular.",
    teach=[
        (("points", "Two big divisions", [
            "Axial|the head, neck and trunk",
            "Appendicular|the limbs, the upper and lower limbs",
        ]), [
            "Regional terms name specific areas of the body surface.",
            "Every region belongs to one of two big divisions.",
            "The axial region is the head, the neck and the trunk. Think of the axis of the body.",
            "The appendicular region is the limbs, the parts appended to that axis.",
        ]),
        (("state", "02_40"), [
            "On the head, the cranial region is the skull. Frontal is the forehead, orbital is the eye, nasal is the nose, buccal is the cheek, oral is the mouth, and mental is the chin.",
            "Cervical is the neck. On the trunk, sternal is the breastbone, mammary is the breast, abdominal is below the chest, and umbilical is the navel.",
            "On the upper limb, acromial is the point of the shoulder and deltoid is the curve of the shoulder. Axillary is the armpit. It sits where the upper limb meets the trunk, and it counts as axial.",
            "Brachial is the upper arm. Antecubital is the front of the elbow. Antebrachial is the forearm. Carpal is the wrist, and digital is the fingers.",
        ]),
        (("state", "05_24"), [
            "On the lower trunk, pelvic is the hip area, inguinal is the groin, and pubic is the area over the genitals. All three are axial.",
            "On the limbs, pollex is the thumb. Coxal is the hip, femoral is the thigh, patellar is the front of the knee, and crural is the leg between the knee and the ankle.",
            "Fibular, also called peroneal, is the lateral side of the leg. Tarsal is the ankle, digital is the toes, and hallux is the big toe.",
        ]),
        (("state", "07_28"), [
            "On the back, occipital is the back of the head, otic is the ear, and cervical is again the neck.",
            "Scapular is the shoulder blade, vertebral is the spine, lumbar is the lower back, and sacral is between the hips. These are axial.",
            "Gluteal is the buttock. Popliteal is the back of the knee, sural is the calf, and calcaneal is the heel.",
        ]),
        (("state", "08_08"), [
            "Four more terms are not pinned on the photo. Olecranal is the back of the elbow. Dorsal is the back as a whole. Plantar is the sole of the foot. Palmar is the palm of the hand.",
        ]),
    ],
    questions=[
        dict(dok=2,
             stem="A phlebotomist draws blood from the antecubital region, then checks a pulse at the carpal region. Which statement describes both sites?",
             opts=["Both are appendicular: the front of the elbow and the wrist.",
                   "The antecubital region is axial because it is near the trunk.",
                   "The carpal region is the ankle, so the two sites are on different limbs.",
                   "Both are posterior regions of the upper limb."],
             ans=0,
             why=["Correct. Antecubital is the front of the elbow and carpal is the wrist. Both are on the upper limb, so both are appendicular.",
                  "The elbow is on the limb, not the trunk. Being close to the trunk does not make a limb region axial.",
                  "Carpal is the wrist. The ankle is tarsal. Mixing up carpal and tarsal is a very common error.",
                  "The antecubital region is the front of the elbow, so it is anterior. The back of the elbow is olecranal."],
             tip="Translate each term into plain English first. Once you know antecubital means the front of the elbow and carpal means the wrist, the choices sort themselves."),
        dict(dok=3,
             stem="Which list contains only axial regions?",
             opts=["Sternal, umbilical, inguinal, lumbar",
                   "Buccal, brachial, cervical, sacral",
                   "Femoral, pubic, vertebral, mental",
                   "Otic, popliteal, scapular, abdominal"],
             ans=0,
             why=["Correct. The breastbone, the navel, the groin and the lower back are all on the trunk, so all four are axial.",
                  "Brachial is the upper arm, which is appendicular. The other three are axial.",
                  "Femoral is the thigh, which is appendicular. The other three are axial.",
                  "Popliteal is the back of the knee, which is appendicular. The other three are axial."],
             tip="In a list question, you only need one wrong item to eliminate a choice. Scan each list for a single limb term."),
    ],
))

# ---------------------------------------------------------------- 6
C.append(dict(
    n=6, name="Body cavities",
    statement="Distinguish the dorsal and ventral body cavities and name every subdivision of each, including the cranial, vertebral, thoracic, pleural, pericardial, abdominal, and pelvic cavities.",
    teach=[
        (("nest", "The body cavities", [
            ("Dorsal (posterior) cavity", ["Cranial cavity: the brain", "Vertebral (spinal) cavity: the spinal cord"]),
            ("Ventral (anterior) cavity", ["Thoracic cavity: two pleural cavities, the mediastinum, and the pericardial cavity inside it",
                                           "Diaphragm",
                                           "Abdominopelvic cavity: the abdominal cavity above, the pelvic cavity below"]),
        ]), [
            "A body cavity is a space inside the body that holds and protects internal organs.",
            "There are two major cavities: the dorsal cavity, also called posterior, and the ventral cavity, also called anterior.",
            "The dorsal cavity has two parts. The cranial cavity, inside the skull, holds the brain. The vertebral cavity, also called the spinal cavity, holds the spinal cord.",
            "Both parts of the dorsal cavity are enclosed in bone, and they are continuous with each other.",
        ]),
        (("points", "The ventral cavity", [
            "Thoracic cavity|above the diaphragm",
            "Pleural cavities|two, one around each lung",
            "Mediastinum|the central region between the lungs",
            "Pericardial cavity|around the heart, inside the mediastinum",
            "Diaphragm|the muscle that separates thoracic from abdominopelvic",
            "Abdominal and pelvic cavities|no wall between them; the pelvic cavity sits within the bony pelvis",
        ]), [
            "The ventral cavity is divided by the diaphragm, the dome-shaped muscle under the lungs.",
            "Above the diaphragm is the thoracic cavity. It contains two pleural cavities, one around each lung, and the mediastinum in the middle.",
            "The pericardial cavity, around the heart, sits inside the mediastinum.",
            "Below the diaphragm is the abdominopelvic cavity. Its upper part is the abdominal cavity, with the stomach, intestines, liver and spleen.",
            "Its lower part is the pelvic cavity, within the bony pelvis, with the urinary bladder, the rectum and the internal reproductive organs.",
            "There is no wall between the abdominal and pelvic cavities. They are one continuous space that we name in two parts.",
        ]),
        (("state", "20_08"), [
            "This is the body cavities summary on your note sheet.",
            "On your drawing sheet, you will draw these cavities from the side, shade the dorsal and ventral cavities in different colors, and label what each one holds.",
        ]),
    ],
    questions=[
        dict(dok=3,
             stem="A patient has fluid collecting in the left pleural cavity. Which sequence describes where the fluid is, from the largest cavity to the smallest?",
             opts=["Ventral cavity, thoracic cavity, left pleural cavity",
                   "Dorsal cavity, thoracic cavity, left pleural cavity",
                   "Ventral cavity, abdominopelvic cavity, left pleural cavity",
                   "Ventral cavity, thoracic cavity, mediastinum, left pleural cavity"],
             ans=0,
             why=["Correct. The pleural cavities are in the thoracic cavity, and the thoracic cavity is part of the ventral cavity.",
                  "The thoracic cavity belongs to the ventral cavity. The dorsal cavity holds only the brain and the spinal cord.",
                  "The pleural cavities are above the diaphragm, in the thoracic cavity, not in the abdominopelvic cavity.",
                  "The pleural cavities sit on either side of the mediastinum, not inside it. The pericardial cavity is the one inside the mediastinum."],
             tip="Draw the nesting as boxes inside boxes on scratch paper. Then check each choice against your drawing, one step at a time."),
        dict(dok=2,
             stem="Which pair of organs is separated by the diaphragm?",
             opts=["The heart and the stomach",
                   "The brain and the spinal cord",
                   "The urinary bladder and the small intestine",
                   "The lungs and the heart"],
             ans=0,
             why=["Correct. The heart is in the thoracic cavity, above the diaphragm. The stomach is in the abdominal cavity, below it.",
                  "These are both in the dorsal cavity. The diaphragm divides the ventral cavity only.",
                  "These are both in the abdominopelvic cavity, below the diaphragm. No wall separates the abdominal and pelvic cavities.",
                  "These are both in the thoracic cavity, above the diaphragm."],
             tip="Place each organ in its cavity first. Then ask which pair lands on opposite sides of the boundary in the question."),
    ],
))

# ---------------------------------------------------------------- 7
C.append(dict(
    n=7, name="Serous membranes",
    statement="Define a serous membrane and differentiate its parietal and visceral layers across the pleura, pericardium, and peritoneum.",
    teach=[
        (("points", "What a serous membrane is", [
            "Serous membrane|a thin, double-layered membrane in a ventral cavity that has no opening to the outside",
            "Parietal layer|lines the inner body wall",
            "Visceral layer|covers the surface of the organ",
            "Serous cavity|the thin space between the layers, holding serous fluid",
        ]), [
            "A serous membrane is a thin, double-layered membrane. It lines a cavity that has no opening to the outside, and it covers the organs inside that cavity.",
            "Picture pushing your fist into a soft balloon. The part of the balloon touching your fist is the visceral layer. The outer part is the parietal layer.",
            "The parietal layer lines the inner body wall. The visceral layer covers the surface of the organ.",
            "Between them is the serous cavity, a very thin space holding serous fluid, which lets the organ slide against the wall without damage.",
        ]),
        (("state", "13_12"), [
            "Here is the pattern on your slide, with the lung as the example.",
            "The parietal pleura lines the inside of the chest wall. The visceral pleura covers the surface of the lung. The pleural cavity is between them.",
            "One rule works in every cavity. Parietal goes with the wall. Visceral goes with the organ.",
        ]),
        (("table", "The three serous membranes", ["Membrane", "Wraps", "Space", "Fluid"], [
            ["Pleura", "The lungs", "Pleural cavity", "Pleural fluid"],
            ["Pericardium", "The heart", "Pericardial cavity", "Pericardial fluid"],
            ["Peritoneum", "The abdominal organs", "Peritoneal cavity", "Peritoneal fluid"],
        ]), [
            "There are three named serous membranes.",
            "The pleura wraps the lungs. The pericardium wraps the heart. The peritoneum lines the abdominal cavity and covers many abdominal organs.",
            "Each one has a parietal layer, a visceral layer, a cavity, and a fluid with a matching name.",
        ]),
        (("state", "15_08"), [
            "When a membrane is inflamed, the condition is named for the membrane. Inflamed peritoneum is peritonitis. Inflamed pleura is pleurisy. Inflamed pericardium is pericarditis.",
            "The same rule works for the meninges, the membranes that cover the brain and spinal cord in the dorsal cavity. Inflamed meninges is meningitis.",
            "One difference to remember: the meninges are connective tissue membranes, not serous membranes. The naming pattern is what they share.",
        ]),
    ],
    questions=[
        dict(dok=3,
             stem="A needle is passed through the chest wall toward the lung. In what order does the needle pass through these layers?",
             opts=["Parietal pleura, pleural cavity, visceral pleura",
                   "Visceral pleura, pleural cavity, parietal pleura",
                   "Parietal pericardium, pericardial cavity, visceral pericardium",
                   "Visceral pleura, parietal pleura, pleural cavity"],
             ans=0,
             why=["Correct. Coming from outside, the needle meets the wall layer first. That is the parietal pleura. Then it crosses the pleural cavity and reaches the visceral pleura on the lung.",
                  "This is the order from the lung outward. The needle is coming from the outside in.",
                  "The pericardium wraps the heart, not the lung.",
                  "The cavity is always between the two layers. It cannot come after both of them."],
             tip="Sketch the fist in the balloon. Then trace the path of the needle with your pencil and write the layers in the order you cross them."),
        dict(dok=2,
             stem="Which membrane sits directly on the outer surface of the heart?",
             opts=["Visceral pericardium", "Parietal pericardium", "Visceral pleura", "Parietal peritoneum"],
             ans=0,
             why=["Correct. Visceral goes with the organ, and the organ here is the heart, so the answer is the visceral pericardium.",
                  "The parietal layer lines the outer wall of the pericardial cavity. It does not touch the heart.",
                  "Visceral is the right layer, but the pleura wraps the lungs, not the heart.",
                  "The peritoneum is in the abdomen, and parietal is the wall layer. This choice is wrong on both counts."],
             tip="Split the question into two decisions: which membrane, and which layer. A choice has to be right on both to be correct."),
    ],
))

# ---------------------------------------------------------------- 8
C.append(dict(
    n=8, name="Mediastinum",
    statement="Map the boundaries and the four compartments of the mediastinum and identify a major structure contained in each.",
    teach=[
        (("table", "Boundaries of the mediastinum", ["Boundary", "Structure"], [
            ["Superior", "Thoracic inlet, the opening at the top of the rib cage"],
            ["Inferior", "Diaphragm"],
            ["Anterior", "Sternum"],
            ["Posterior", "Vertebral column (thoracic vertebrae)"],
            ["Lateral", "The lungs, in their pleural cavities"],
        ]), [
            "The mediastinum is the central region of the thoracic cavity, the space between the two lungs.",
            "Its boundaries are the thoracic inlet above, the diaphragm below, the sternum in front, and the vertebral column behind.",
            "On each side, it is bounded by a lung in its pleural cavity.",
        ]),
        (("points", "Four compartments", [
            "Dividing line|a horizontal plane from the sternal angle back to the disc between the 4th and 5th thoracic vertebrae",
            "Superior mediastinum|above that line",
            "Inferior mediastinum|below it, split by the heart into anterior, middle and posterior",
        ]), [
            "To find the compartments, draw a horizontal line from the sternal angle back to the disc between the fourth and fifth thoracic vertebrae.",
            "Everything above that line is the superior mediastinum. Everything below it is the inferior mediastinum.",
            "The heart, in its pericardium, divides the inferior mediastinum into three parts: anterior, middle and posterior. That gives four compartments in all.",
        ]),
        (("table", "What is in each compartment", ["Compartment", "Where", "Major contents"], [
            ["Superior", "Above the sternal angle line", "Thymus, arch of the aorta, superior vena cava, trachea, esophagus"],
            ["Anterior", "Between the sternum and the pericardium", "Fat, lymph nodes, lower thymus in children"],
            ["Middle", "Center of the inferior mediastinum", "Heart in its pericardium, roots of the great vessels"],
            ["Posterior", "Between the pericardium and the vertebrae", "Esophagus, descending aorta, thoracic duct, azygos vein"],
        ]), [
            "The superior mediastinum holds the thymus, the arch of the aorta, the superior vena cava, the trachea and the esophagus.",
            "The anterior mediastinum, between the sternum and the pericardium, holds fat and lymph nodes, and the lower part of the thymus in children.",
            "The middle mediastinum holds the heart in its pericardium and the roots of the great vessels.",
            "The posterior mediastinum, between the pericardium and the vertebrae, holds the esophagus, the descending aorta, the thoracic duct and the azygos vein.",
            "Notice that the esophagus runs through both the superior and the posterior mediastinum on its way down to the stomach.",
        ]),
        (("state", "21_06"), [
            "This is the mediastinum summary on your note sheet.",
        ]),
    ],
    questions=[
        dict(dok=3,
             stem="A CT scan shows a mass below the level of the sternal angle, behind the pericardium and in front of the vertebral column. Which structure is most likely to be pressed on by this mass?",
             opts=["The esophagus", "The thymus", "The arch of the aorta", "The sternum"],
             ans=0,
             why=["Correct. Below the sternal angle and behind the pericardium is the posterior mediastinum. The esophagus runs through it.",
                  "The thymus is in the superior and anterior mediastinum, in front of the heart. The mass is behind the heart.",
                  "The arch of the aorta is in the superior mediastinum, above the sternal angle line. The mass is below that line.",
                  "The sternum is the anterior boundary. The mass is at the back, against the vertebral column."],
             tip="Use each clue in the stem to cross off compartments. Below the sternal angle removes superior. Behind the pericardium leaves only posterior."),
        dict(dok=2,
             stem="Which choice correctly states a boundary of the mediastinum?",
             opts=["Inferior boundary: the diaphragm",
                   "Posterior boundary: the sternum",
                   "Lateral boundary: the ribs",
                   "Superior boundary: the sternal angle"],
             ans=0,
             why=["Correct. The diaphragm forms the floor of the thoracic cavity, so it is the inferior boundary of the mediastinum.",
                  "The sternum is in front. It is the anterior boundary. The vertebral column is posterior.",
                  "The lungs, in their pleural cavities, sit on each side of the mediastinum. The ribs are farther out, in the chest wall.",
                  "The sternal angle marks the line between the superior and inferior mediastinum. The superior boundary is the thoracic inlet."],
             tip="Picture the space as a box and name each wall. A choice that names a dividing line inside the box is not a boundary."),
    ],
))

# ---------------------------------------------------------------- 9
C.append(dict(
    n=9, name="Peritoneal relationships",
    statement="Classify abdominopelvic organs as intraperitoneal or retroperitoneal using SADPUCKER and define the mesentery, omenta, and mesocolon.",
    teach=[
        (("points", "Two kinds of abdominal organs", [
            "Intraperitoneal|wrapped in visceral peritoneum and suspended inside the peritoneal cavity",
            "Retroperitoneal|behind the parietal peritoneum, in front of the spine, against the posterior abdominal wall",
        ]), [
            "The peritoneum follows the same pattern as every serous membrane. The parietal peritoneum lines the abdominal wall, and the visceral peritoneum covers organs.",
            "An intraperitoneal organ is wrapped in visceral peritoneum and hangs inside the peritoneal cavity.",
            "A retroperitoneal organ sits behind the parietal peritoneum, in front of the spine, pressed against the posterior abdominal wall.",
        ]),
        (("state", "16_04"), [
            "Here is the abdomen in cross section. The peritoneal cavity is the serous space. The retroperitoneal space is behind it, in front of the spine.",
            "This matters in the clinic. It decides how a surgeon reaches an organ and how an infection or a bleed spreads.",
        ]),
        (("points", "SAD PUCKER: the retroperitoneal organs", [
            "S|suprarenal (adrenal) glands",
            "A|aorta and inferior vena cava",
            "D|duodenum, second and third parts",
            "P|pancreas, except the tail",
            "U|ureters",
            "C|colon, ascending and descending",
            "K|kidneys",
            "E|esophagus, the short abdominal part",
            "R|rectum",
        ]), [
            "Use the mnemonic sad pucker to remember the retroperitoneal organs.",
            "S is the suprarenal, or adrenal, glands. A is the aorta and the inferior vena cava. D is the duodenum, its second and third parts.",
            "P is the pancreas, except its tail. U is the ureters. C is the colon, the ascending and descending parts.",
            "K is the kidneys. E is the esophagus, the short part below the diaphragm. R is the rectum.",
            "The intraperitoneal organs include the stomach, the liver, the spleen, the jejunum and ileum of the small intestine, and the transverse and sigmoid colon.",
        ]),
        (("points", "The peritoneal folds", [
            "Mesentery|fan-shaped fold attaching the jejunum and ileum to the posterior abdominal wall",
            "Greater omentum|hangs from the greater curvature of the stomach over the intestines, like an apron",
            "Lesser omentum|connects the lesser curvature of the stomach and the first part of the duodenum to the liver",
            "Mesocolon|attaches the colon to the posterior wall; the transverse and sigmoid colon each have one",
        ]), [
            "Intraperitoneal organs are held in place by double folds of peritoneum, which also carry their blood vessels and nerves.",
            "The mesentery is the fan-shaped fold that attaches the jejunum and ileum to the posterior abdominal wall.",
            "The greater omentum hangs from the greater curvature of the stomach and drapes over the intestines like an apron.",
            "The lesser omentum connects the lesser curvature of the stomach and the first part of the duodenum to the liver.",
            "A mesocolon attaches part of the colon to the posterior wall. The transverse and sigmoid colon each have one, which fits, because they are intraperitoneal.",
        ]),
    ],
    questions=[
        dict(dok=3,
             stem="A surgeon reaches the left kidney through the patient's back without ever opening the peritoneal cavity. Which fact makes this possible?",
             opts=["The kidney is retroperitoneal, behind the parietal peritoneum against the posterior abdominal wall.",
                   "The kidney is intraperitoneal and hangs from a mesentery.",
                   "The kidney is in the pelvic cavity, below the peritoneum.",
                   "The kidney is covered by the greater omentum."],
             ans=0,
             why=["Correct. The kidney is the K in sad pucker. It lies behind the peritoneum, so a surgeon coming from the back reaches it before reaching the peritoneal cavity.",
                  "The kidney is not intraperitoneal and has no mesentery. If it were intraperitoneal, the surgeon would have to open the peritoneal cavity to reach it.",
                  "The kidneys sit high on the posterior abdominal wall, mostly in the lumbar regions, not in the pelvic cavity.",
                  "The greater omentum hangs in front of the intestines, at the front of the abdomen. It does not cover the kidneys."],
             tip="When a stem describes a surgical approach, ask which side of the peritoneum the organ is on. That one fact usually decides the answer."),
        dict(dok=3,
             stem="Which list contains only intraperitoneal organs?",
             opts=["Stomach, spleen, jejunum, transverse colon",
                   "Stomach, pancreas, kidneys, liver",
                   "Ascending colon, ileum, spleen, liver",
                   "Aorta, sigmoid colon, spleen, ureters"],
             ans=0,
             why=["Correct. None of these four is in sad pucker. All four are wrapped in visceral peritoneum.",
                  "The pancreas and the kidneys are both retroperitoneal, the P and the K in sad pucker.",
                  "The ascending colon is retroperitoneal, part of the C in sad pucker.",
                  "The aorta and the ureters are retroperitoneal, the A and the U in sad pucker."],
             tip="Run every organ in each list through the mnemonic. One sad pucker organ is enough to eliminate a list."),
    ],
))

# ---------------------------------------------------------------- 10
C.append(dict(
    n=10, name="Abdominopelvic regions and quadrants",
    statement="Locate organs on the nine-region and four-quadrant grids and name the planes that draw each grid.",
    teach=[
        (("quad",), [
            "Clinicians use two grids to describe locations on the abdomen.",
            "The four quadrants are drawn by two planes: the median plane, running down the midline, and a transverse plane through the umbilicus.",
            "The right upper quadrant holds the liver and gallbladder. The left upper quadrant holds the stomach and spleen.",
            "The right lower quadrant holds the appendix and cecum. The left lower quadrant holds the descending and sigmoid colon.",
            "Quadrants are the quick version, the one you will see in a triage note about abdominal pain.",
        ]),
        (("state", "17_08"), [
            "Here are the quadrants on the model. Remember, right and left are the patient's right and left.",
        ]),
        (("grid9",), [
            "The nine regions are the more precise version. They are drawn by four planes.",
            "Two vertical planes run down through the middle of each clavicle. These are the midclavicular planes.",
            "One horizontal plane runs just below the ribs. That is the subcostal plane. The other runs across the tops of the hip bones, at the iliac tubercles.",
            "The top row is the right hypochondriac, the epigastric, and the left hypochondriac regions. Hypochondriac means below the rib cartilage.",
            "The middle row is the right lumbar, the umbilical, and the left lumbar regions.",
            "The bottom row is the right iliac, the hypogastric, and the left iliac regions. The iliac regions are also called inguinal.",
        ]),
        (("table", "Key organs in the nine regions", ["Region", "Key structure"], [
            ["Right hypochondriac", "Liver, gallbladder"],
            ["Epigastric", "Stomach"],
            ["Left hypochondriac", "Spleen"],
            ["Right lumbar", "Ascending colon"],
            ["Umbilical", "Small intestine"],
            ["Left lumbar", "Descending colon"],
            ["Right iliac", "Cecum, appendix"],
            ["Hypogastric", "Urinary bladder"],
            ["Left iliac", "Sigmoid colon"],
        ]), [
            "Here are the key organs in each region.",
            "The liver and gallbladder are in the right hypochondriac region. The stomach is in the epigastric region, and the spleen is in the left hypochondriac region.",
            "The ascending colon is in the right lumbar region, the small intestine fills the umbilical region, and the descending colon is in the left lumbar region.",
            "The cecum and appendix are in the right iliac region, the urinary bladder is in the hypogastric region, and the sigmoid colon is in the left iliac region.",
            "On your drawing sheet, you will draw both grids side by side and write a key organ in each box.",
        ]),
    ],
    questions=[
        dict(dok=3,
             stem="A patient's abdominal pain starts around the navel and then moves to the area where the appendix is. Where is the pain now, on each grid?",
             opts=["Right lower quadrant, right iliac region",
                   "Left lower quadrant, left iliac region",
                   "Right upper quadrant, right hypochondriac region",
                   "Right lower quadrant, hypogastric region"],
             ans=0,
             why=["Correct. The appendix is in the right lower quadrant on the four-part grid and in the right iliac region on the nine-part grid.",
                  "This is the mirror image. Left and right are the patient's, and the appendix is on the patient's right.",
                  "This is where the liver and gallbladder are, not the appendix.",
                  "The quadrant is right, but the hypogastric region is the middle box of the bottom row, over the bladder. The appendix is lateral to it, in the right iliac region."],
             tip="When a question asks about two grids, answer each grid separately. A choice can be half right, and half right is still wrong."),
        dict(dok=3,
             stem="The epigastric region lies in which of the four quadrants?",
             opts=["Only the left upper quadrant",
                   "Both the right upper and the left upper quadrants",
                   "Both the right upper and the right lower quadrants",
                   "None, because the epigastric region is in the pelvic cavity"],
             ans=1,
             why=["The stomach leans to the left, but the epigastric region itself is centered on the midline. The median plane splits it.",
                  "Correct. The epigastric region is the top middle box. The median plane that draws the quadrants runs right through it, so it lies in both upper quadrants.",
                  "The epigastric region is in the top row, above the umbilicus. It does not reach the lower quadrants.",
                  "The epigastric region is the upper middle part of the abdomen, just below the sternum. It is nowhere near the pelvis."],
             tip="Overlay the two grids in your head, or sketch them on top of each other. Then see which quadrant lines cross the region."),
    ],
))
