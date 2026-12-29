"""Second round of additions, Dec 29, 2026. The packet was checked against Dr. Rennie's 2025-2026 Anatomy Structure List and against
every Spring 2027 competency with a lab date (3 to 191). Everything here was on one of those two and missing from the packet.
Facts come from the course's own notes pages (notes/*.html, file named beside each group). Facts the notes do not have carry a web source.
To take one out, delete its line."""

# practical: {group name: [structures added to that group]}
ITEMS = {
    "I": {
        "Orientation and direction": ["Superior / inferior"],
        "Body cavities": ["Pleural cavities", "Pericardial cavity", "Abdominal cavity", "Pelvic cavity"],
        "Loose areolar": ["Ground substance", "Nuclei"],
        "Multipolar neuron": ["Axon terminals", "Nissl bodies", "Neuroglia"],
        "Platelets and formation": ["Hemocytoblast", "Megakaryocyte"],
        "Cells of the epidermis": ["Tactile (Merkel) cells", "Dendritic (Langerhans) cells"],
    },
    "II": {
        "Osseous tissue, on the bone tissue model": ["Trabeculae, in spongy bone"],
        "Gross anatomy of a long bone": ["Nutrient foramen"],
        "Coxal bone, the ilium region": ["Arcuate line", "Gluteal lines"],
        "Landmarks and joints of the pelvis": ["Pelvic brim", "False (greater) pelvis", "True (lesser) pelvis", "Pelvic inlet", "Pelvic outlet", "Pubic arch (subpubic angle)"],
        "Patella": ["Patella", "Base", "Apex"],
        "Cranial and facial bones": ["Palatine", "Vomer", "Inferior nasal concha"],
        "Anterior skull": ["Superior nasal concha"],
        "Base of the skull, exterior": ["Stylomastoid foramen"],
        "Orbit": ["Frontal bone", "Zygomatic bone", "Maxilla", "Ethmoid bone", "Palatine bone"],
        "Movements at synovial joints": ["Hyperextension", "Lateral flexion", "Opposition of the thumb"],
        "A typical synovial joint": ["Articular capsule", "Ligaments", "Meniscus (articular disc)", "Labrum", "Bursa", "Tendon sheath"],
        "The knee joint": ["Articular capsule", "Transverse ligament"],
    },
    "III": {
        "Coronary circulation": ["Right marginal artery", "Posterior interventricular artery (PDA)", "Left marginal artery", "Middle cardiac vein", "Small cardiac vein"],
        "Cardiac muscle slide": ["Desmosomes", "Gap junctions"],
        "Fetal circulation, on the model": ["Umbilical vein", "Umbilical arteries", "Ductus venosus"],
        "Lungs and pleurae": ["Costal surface", "Mediastinal surface"],
        "The respiratory zone and the alveolus": ["Type I alveolar cells", "Type II alveolar cells", "Alveolar macrophages", "Respiratory membrane"],
        "The sarcomere model": ["Zone of overlap"],
        "Terminal branches": ["Brachial plexus, where they all start"],
    },
    "IV": {
        "Gluteal region and posterior thigh": ["Gluteus minimus"],
        "The wall of the canal, in section": ["Submucosal nerve plexus", "Myenteric nerve plexus"],
        "Mouth, pharynx, and esophagus": ["Lips and cheeks", "Oral vestibule", "Fauces", "Palatoglossal arch", "Palatopharyngeal arch"],
        "The adrenal gland": ["Chromaffin cells, in the medulla"],
    },
    "V": {
        "The scrotum and the testis": ["Straight tubules", "Rete testis", "Efferent ductules"],
        "The penis": ["Root", "Body (shaft)", "Bulb of the penis", "Crura of the penis"],
        "Ovary tissue, on the slide": ["Primordial follicle", "Primary follicle", "Secondary follicle"],
        "The vagina and the vulva": ["Hymen", "Greater vestibular glands"],
        "Surface features of the cerebrum": ["Parieto-occipital sulcus"],
        "Functional areas of the cortex": ["Premotor cortex", "Prefrontal cortex", "Primary visual cortex", "Primary auditory cortex", "Primary gustatory cortex", "Primary olfactory cortex"],
        "Inferior surface": ["Epithalamus", "Pituitary gland, anterior lobe", "Pituitary gland, posterior lobe"],
        "The cerebellum": ["Deep cerebellar nuclei"],
        "The midbrain": ["Tectum", "Substantia nigra"],
        "The pons": ["Pontine nuclei"],
        "Multipolar neuron, on the slide and the model": ["Axon terminals", "Axoplasm", "Axolemma", "Lipofuscin"],
        "Nerve, cross section": ["Myelin sheath", "Neurolemma"],
        "External anatomy of the cord": ["Lumbar cistern"],
        "The rami and the sympathetic connections": ["Meningeal branch"],
        "The plexuses": ["Coccygeal plexus"],
        "The extrinsic eye muscles": ["Levator palpebrae superioris"],
        "Facial expression and mastication": ["Medial pterygoid", "Lateral pterygoid"],
    },
}

# practical: [(put after this group, new group name, note, [structures])]
GROUPS = {
    "I": [("Dermis, on slides and models", "More parts of a hair", "", [  # notes/m1-integumentary.html
        "Hair cuticle, cortex and medulla", "External root sheath", "Internal root sheath", "Dermal root sheath", "Hair matrix", "Papilla of the hair", "Hair root plexus"])],
    "II": [
        ("Metacarpals and phalanges", "Carpal tunnel", "The space under the flexor retinaculum, in front of the carpals.", ["Flexor retinaculum, the roof", "Median nerve", "Long flexor tendons of the fingers and thumb"]),
        ("Metatarsals and phalanges", "Arches of the foot", "", ["Medial longitudinal arch", "Lateral longitudinal arch", "Transverse arch"]),
        ("Orbit", "Hard palate", "", ["Palatine process of the maxilla", "Horizontal plate of the palatine bone"]),
        ("The knee joint", "The shoulder (glenohumeral) joint", "The ligaments add little strength. Most of the stability comes from the rotator cuff.", [  # notes/m2-joints.html
            "Head of the humerus", "Glenoid cavity", "Articular capsule", "Glenoid labrum", "Coracohumeral ligament", "Glenohumeral ligaments",
            "Transverse humeral ligament", "Subacromial bursa", "Tendon of the biceps, long head", "Rotator cuff: supraspinatus, infraspinatus, teres minor, subscapularis"]),
    ],
    "III": [
        ("Conduction system, on the model", "Pulmonary circuit", "Trace a drop of blood from the right ventricle to the lungs and back to the left atrium.", ["Pulmonary trunk", "Pulmonary arteries", "Pulmonary veins (4)"]),
    ],
    "IV": [("The tongue and the salivary glands", "More parts of the tongue", "", [  # notes/bio004-m4-gi-part-1.html
        "Filiform papillae", "Fungiform papillae", "Vallate papillae", "Foliate papillae", "Lingual glands", "Intrinsic muscles, inside the tongue", "Extrinsic muscles, from bone to tongue"]),
        ("The tongue and the salivary glands", "The teeth", "An adult has 32 permanent teeth.", [
        "Incisors (8)", "Canines (4)", "Premolars (8)", "Molars (12)", "Crown", "Neck", "Root", "Enamel", "Dentin", "Pulp cavity", "Root canal", "Cementum", "Periodontal ligament"])],
    "V": [
        ("External anatomy of the cord", "Lumbar puncture, layers the needle crosses", "In order, from the skin to the cerebrospinal fluid.", [  # notes/bio004-m5-meninges-csf.html
            "1. Skin", "2. Subcutaneous tissue", "3. Supraspinous ligament", "4. Interspinous ligament", "5. Ligamentum flavum", "6. Epidural space", "7. Dura mater", "8. Arachnoid mater", "9. Subarachnoid space (lumbar cistern)"]),
        ("The rami and the sympathetic connections", "The 31 pairs of spinal nerves", "", ["Cervical, 8 pairs", "Thoracic, 12 pairs", "Lumbar, 5 pairs", "Sacral, 5 pairs", "Coccygeal, 1 pair"]),
    ],
}

# Heart rates are left for students to write in: published numbers for each site differ, and the 2025-2026 list only says to know them.
FILLS = {"III": [("Conduction system, on the model", "Pacemakers of the heart",
                  "Name the primary pacemaker and the ones that can take over, write the range of intrinsic rates for each, and trace the signal from the first to the last.",
                  ["SA (sinoatrial) node", "AV (atrioventricular) node", "Bundle and Purkinje fibers"])]}

# practical: [(chart title, row to put it after, cells)]
ROWS = {
    "I": [("Where the cells come from", "Reticulocyte", ["Hemocytoblast", "Stem cell in the red bone marrow", "Also called the hematopoietic stem cell. Every formed element comes from it"])],
    # https://www.kenhub.com/en/library/anatomy/gluteus-minimus-muscle
    "IV": [("Muscles of the gluteal region and posterior thigh", "Gluteus medius", ["Gluteus minimus", "Lateral surface of the ilium, deep to the gluteus medius, between the anterior and inferior gluteal lines", "Greater trochanter of the femur", "Abducts and medially rotates the thigh; keeps the pelvis level when walking", "Superior gluteal nerve"])],
    "V": [
        ("Ovary tissue, on the slide", "Ovarian follicles", ["Secondary follicle", "Several layers of follicle cells with small pockets of fluid", "Third stage"]),
        ("Ovary tissue, on the slide", "Ovarian follicles", ["Primary follicle", "An oocyte ringed by cube-shaped follicle cells", "Second stage; the clear zona pellucida forms"]),
        ("Ovary tissue, on the slide", "Ovarian follicles", ["Primordial follicle", "An oocyte with one layer of flat follicle cells", "First stage; the smallest and most numerous, in the outer cortex"]),
        ("Surface landmarks of the cerebrum", "Lateral sulcus (Sylvian fissure)", ["Parieto-occipital sulcus", "Separates the parietal lobe from the occipital lobe, on the medial surface"]),
        ("Midsagittal and inferior structures of the brain", "Infundibulum", ["Pituitary gland, posterior lobe", "Nervous tissue."]),
        ("Midsagittal and inferior structures of the brain", "Infundibulum", ["Pituitary gland, anterior lobe", "Glandular tissue."]),
        ("Midsagittal and inferior structures of the brain", "Pineal gland", ["Epithalamus", "Roof of the diencephalon."]),
        # notes/bio004-m5-brain.html
        ("Functional areas of the cortex", "Wernicke's area", ["Prefrontal cortex", "Front of the frontal lobe", "Planning, judgment, and personality"]),
        ("Functional areas of the cortex", "Wernicke's area", ["Premotor cortex", "Frontal lobe, just in front of the precentral gyrus", "Plans learned, patterned movements"]),
        ("Functional areas of the cortex", "Wernicke's area", ["Primary olfactory cortex", "Medial temporal lobe, near the uncus", "Receives smell"]),
        ("Functional areas of the cortex", "Wernicke's area", ["Primary gustatory cortex", "Insula and the lower end of the postcentral gyrus", "Receives taste"]),
        ("Functional areas of the cortex", "Wernicke's area", ["Primary auditory cortex", "Superior temporal gyrus of the temporal lobe", "Receives sound"]),
        ("Functional areas of the cortex", "Wernicke's area", ["Primary visual cortex", "Medial surface of the occipital lobe, along the calcarine sulcus", "Receives sight"]),
        ("The spinal nerve and its parts", "Ventral (anterior) ramus", ["Meningeal branch", "The small branch that turns back in through the intervertebral foramen", "Mostly sensory; serves the vertebrae, their ligaments, the vessels of the cord, and the meninges"]),
        ("The plexuses", "Sacral plexus", ["Coccygeal plexus", "S4, S5 and the coccygeal nerve", "A small area of skin over the coccyx", "Anococcygeal nerves"]),
        # https://en.wikipedia.org/wiki/Levator_palpebrae_superioris_muscle (CN III also in notes/bio004-m5-cord-pns-cranial-nerves.html)
        ("The extrinsic eye muscles", "Inferior oblique", ["Levator palpebrae superioris", "Lesser wing of the sphenoid, above the optic canal", "Upper eyelid", "Raises the upper eyelid; it does not move the eyeball", "Oculomotor nerve (CN III)"]),
        # https://www.kenhub.com/en/library/anatomy/pterygoid-muscles
        ("Muscles of mastication", "Masseter", ["Lateral pterygoid", "Greater wing and lateral pterygoid plate of the sphenoid", "Neck of the mandible and the capsule of the temporomandibular joint", "Protrudes the mandible and helps open the jaw; one side moves it to the opposite side", "Trigeminal nerve, mandibular division (CN V3)"]),
        ("Muscles of mastication", "Masseter", ["Medial pterygoid", "Medial surface of the lateral pterygoid plate, the palatine bone, and the maxilla", "Medial surface of the mandible, near its angle", "Elevates (closes) and protrudes the mandible; one side moves it to the opposite side", "Trigeminal nerve, mandibular division (CN V3)"]),
    ],
}

MUS = ["Muscle", "Origin", "Insertion", "Action", "Nerve"]
# practical: [(put after this group, chart title, note, headings, rows, True when each row gets a check box)]. "=Name" puts the chart inside an existing group.
CHARTS = {
    "I": [
        # notes/m1-cavities.html
        ("Mediastinum", "The four compartments of the mediastinum", "", ["Compartment", "Where it sits", "What is in it"], [
            ["Superior", "Above a line from the sternal angle to the disc between T4 and T5", "Thymus, aortic arch and its branches, superior vena cava, trachea, esophagus"],
            ["Anterior", "Between the sternum and the pericardium", "Fat, lymph nodes, and the lower part of the thymus in children"],
            ["Middle", "The center, below that line", "The heart in its pericardium and the roots of the great vessels"],
            ["Posterior", "Between the pericardium and the vertebral column", "Esophagus, thoracic aorta, thoracic duct, azygos vein"]], True),
        ("Retroperitoneum and abdominopelvic quadrants", "The nine abdominopelvic regions", "Two vertical and two horizontal planes draw the grid. Right and left are the patient's.", ["Row", "Right", "Middle", "Left"], [
            ["Upper", "Right hypochondriac: liver, gallbladder", "Epigastric: stomach", "Left hypochondriac: spleen"],
            ["Middle", "Right lumbar: ascending colon", "Umbilical: small intestine", "Left lumbar: descending colon"],
            ["Lower", "Right iliac (inguinal): cecum, appendix", "Hypogastric (pubic): urinary bladder", "Left iliac (inguinal): sigmoid colon"]], True),
        # notes/m1-tissues.html
        ("Transitional", "The five cell junctions", "Point to the surface of the cell where each one sits: lateral or basal.", ["Junction", "What it links", "What it does", "Main proteins", "Where to find it"], [
            ["Tight junction", "Cell to cell, near the apical surface", "Seals the space between cells so nothing leaks through", "Claudins and occludins", "Lining of the stomach, intestines, and urinary bladder"],
            ["Adherens junction", "Cell to cell, tied to microfilaments", "An adhesion belt that keeps the surface from pulling apart", "Cadherins", "Intestinal epithelium"],
            ["Desmosome", "Cell to cell, tied to intermediate filaments", "Holds cells together under tension", "Cadherins", "Epidermis, cardiac muscle"],
            ["Hemidesmosome", "Cell to basement membrane", "Anchors the cell to the basement membrane", "Integrins", "Base of the epidermis"],
            ["Gap junction", "Cell to cell, through a protein channel", "Lets ions and small molecules pass from cell to cell", "Connexins", "Cardiac muscle, some smooth muscle, neurons"]], True),
        ("Transitional", "Glandular epithelium", "", ["Kind", "What it is", "Example"], [
            ["Unicellular gland", "One secreting cell", "Goblet cell"],
            ["Multicellular gland", "Many cells forming a structure", "Salivary gland, sweat gland"],
            ["Exocrine gland", "Releases its product into a duct, a lumen, or onto a surface", "Sweat, salivary, and sebaceous glands"],
            ["Endocrine gland", "Has no duct; releases its product into the blood", "Thyroid, adrenal, and pituitary glands"]], True),
        # notes/m1-integumentary.html
        ("More parts of a hair", "The five gland types of the skin", "Merocrine: released by exocytosis. Apocrine: the top of the cell pinches off. Holocrine: the whole cell ruptures.", ["Gland", "Where it is", "Where it opens", "How it releases its product"], [
            ["Eccrine sweat gland", "Most of the body, especially the forehead, palms, and soles", "Surface of the skin", "Merocrine"],
            ["Apocrine sweat gland", "Axilla, groin, areola", "Hair follicle", "Named for apocrine release; most current textbooks call it merocrine"],
            ["Sebaceous (oil) gland", "Dermis; none in the palms or soles", "Mostly into a hair follicle", "Holocrine"],
            ["Ceruminous gland", "External auditory canal", "Surface of the ear canal", "A modified apocrine sweat gland; makes cerumen (earwax)"],
            ["Mammary gland", "Breast", "Nipple, through the lactiferous ducts", "Apocrine for the fat in milk"]], True),
        ("More parts of a hair", "The nail", "", ["Part", "What it is"], [
            ["Nail plate (body)", "The visible part, made of hard keratinized cells"],
            ["Nail bed", "The skin under the nail plate"],
            ["Nail root", "The part buried in a fold of skin"],
            ["Nail matrix", "Dividing cells at the root that grow the nail"],
            ["Lunula", "The pale crescent at the base of the nail plate"],
            ["Eponychium (cuticle)", "The narrow band of epidermis at the base of the nail"],
            ["Hyponychium", "The thick stratum corneum under the free edge"],
            ["Free edge", "The part that extends past the fingertip"]], True),
    ],
    "II": [
        # notes/m2-bone.html
        ("Epiphyseal (physeal, growth) plate, layers", "Bones by shape", "", ["Shape", "What it looks like", "Examples"], [
            ["Long bone", "Longer than it is wide, a shaft with two ends", "Femur, humerus"],
            ["Short bone", "Roughly cube-shaped", "Carpals, tarsals"],
            ["Flat bone", "Thin and often curved", "Sternum, ribs, most skull bones"],
            ["Irregular bone", "A complex shape that fits no other group", "Vertebrae, hip bones"],
            ["Sesamoid bone", "A bone that forms inside a tendon", "Patella"]], True),
        ("Epiphyseal (physeal, growth) plate, layers", "The four bone cells", "", ["Cell", "Job", "Where it comes from"], [
            ["Osteogenic cell", "Divides to make new osteoblasts", "The stem cell of bone tissue"],
            ["Osteoblast", "Builds new bone matrix", "An osteogenic cell"],
            ["Osteocyte", "Maintains the matrix, from inside a lacuna", "An osteoblast that is now surrounded by matrix"],
            ["Osteoclast", "Breaks down (resorbs) bone matrix; large, with many nuclei", "A blood-cell line, unlike the other three"]], True),
        # notes/m2-upper-limb.html; https://open.oregonstate.education/anatomy/chapter/7-2-bone-markings/
        ("Epiphyseal (physeal, growth) plate, layers", "Bone marking words", "Learn these first. The same words come back on every bone.", ["Marking", "Type", "What it looks like", "Example"], [
            ["Process", "Projection", "Any bony prominence", "Mastoid process"],
            ["Tubercle", "Projection", "Small rounded bump", "Greater tubercle of the humerus"],
            ["Tuberosity", "Projection", "Large, rough bump", "Deltoid tuberosity"],
            ["Trochanter", "Projection", "Very large bump, only on the femur", "Greater trochanter"],
            ["Spine", "Projection", "Sharp or pointed", "Ischial spine"],
            ["Crest", "Projection", "Prominent ridge", "Iliac crest"],
            ["Line", "Projection", "Low, narrow ridge", "Intertrochanteric line"],
            ["Head", "Projection at a joint", "Rounded end carried on a neck", "Head of the humerus"],
            ["Condyle", "Projection at a joint", "Rounded knob", "Occipital condyles"],
            ["Epicondyle", "Projection", "Raised area above a condyle", "Medial epicondyle of the humerus"],
            ["Facet", "Joint surface", "Smooth and nearly flat", "Costal facet of a vertebra"],
            ["Fossa", "Depression", "Shallow basin", "Olecranon fossa"],
            ["Sulcus", "Depression", "Groove", "Intertubercular sulcus"],
            ["Foramen", "Opening", "Hole for a vessel or nerve", "Foramen magnum"],
            ["Canal or meatus", "Opening", "Tunnel-like passage", "Optic canal, external acoustic meatus"],
            ["Fissure", "Opening", "Narrow slit", "Superior orbital fissure"],
            ["Sinus", "Cavity", "Air-filled space inside a bone", "Maxillary sinus"]], True),
        # notes/m2-lower-limb.html; https://ecampusontario.pressbooks.pub/cambriananatomyphys2e1msk/chapter/6-3/
        ("Landmarks and joints of the pelvis", "Female and male pelvis compared", "The pelvic brim divides the false pelvis above from the true pelvis below.", ["Feature", "Female pelvis", "Male pelvis"], [
            ["Bones", "Thinner and lighter", "Thicker and heavier"], ["Pelvic inlet", "Round or oval", "Heart-shaped"], ["Pelvic cavity", "Wider and shallower", "Narrower and deeper"],
            ["Subpubic angle", "Wider, more than 80 degrees", "Narrower, less than 70 degrees"], ["Pelvic outlet", "Larger", "Smaller"]], False),
        ("Cranial and facial bones", "The 22 skull bones, counted", "", ["Group", "Bones"], [
            ["8 cranial bones", "Frontal (1), parietal (2), temporal (2), occipital (1), sphenoid (1), ethmoid (1)"],
            ["14 facial bones", "Maxilla (2), zygomatic (2), nasal (2), lacrimal (2), palatine (2), inferior nasal concha (2), vomer (1), mandible (1)"]], False),
        # notes/m2-skull.html
        ("Orbit", "The paranasal sinuses", "All four drain into the nasal cavity.", ["Sinus", "Bone it is in", "Where it is"], [
            ["Frontal sinus", "Frontal bone", "Above the orbits"], ["Ethmoidal sinuses (air cells)", "Ethmoid bone", "Between the orbits"],
            ["Sphenoidal sinus", "Sphenoid bone", "In the body of the sphenoid"], ["Maxillary sinuses", "Maxillae", "In the cheek region; the largest"]], True),
        # notes/m2-skull.html, notes/bio004-m5-cord-pns-cranial-nerves.html; https://teachmeanatomy.info/head/osteology/cranial-foramina/
        ("Orbit", "What passes through each opening of the skull", "", ["Opening", "Bone", "What passes through"], [
            ["Olfactory foramina", "Ethmoid, cribriform plate", "Olfactory nerve (CN I)"],
            ["Optic canal", "Sphenoid", "Optic nerve (CN II) and ophthalmic artery"],
            ["Superior orbital fissure", "Sphenoid", "CN III, CN IV, V1 (ophthalmic branch of CN V), and CN VI"],
            ["Foramen rotundum", "Sphenoid", "V2 (maxillary branch of CN V)"],
            ["Foramen ovale", "Sphenoid", "V3 (mandibular branch of CN V)"],
            ["Foramen spinosum", "Sphenoid", "Middle meningeal artery"],
            ["Foramen lacerum", "Between the sphenoid, temporal, and occipital", "Filled with cartilage in life; only small vessels pass through"],
            ["Carotid canal", "Temporal", "Internal carotid artery"],
            ["Internal acoustic meatus", "Temporal", "Facial nerve (CN VII) and vestibulocochlear nerve (CN VIII)"],
            ["Stylomastoid foramen", "Temporal", "Facial nerve (CN VII), on its way out to the face"],
            ["Jugular foramen", "Between the temporal and occipital", "Internal jugular vein, CN IX, CN X, and CN XI"],
            ["Hypoglossal canal", "Occipital", "Hypoglossal nerve (CN XII)"],
            ["Foramen magnum", "Occipital", "Medulla where it becomes the spinal cord, the vertebral arteries, and the spinal part of CN XI"],
            ["Supraorbital foramen or notch", "Frontal", "Supraorbital nerve and vessels"],
            ["Infraorbital foramen", "Maxilla", "Infraorbital nerve and vessels"],
            ["Mandibular foramen", "Mandible", "Nerve and vessels to the lower teeth"],
            ["Mental foramen", "Mandible", "Mental nerve and vessels, to the chin and lower lip"]], False),
        # notes/m2-joints.html
        ("Types of joints", "The six synovial joint types", "Uniaxial moves around one axis, biaxial around two, triaxial around three.", ["Type", "Shape of the surfaces", "Axes", "Example"], [
            ["Plane", "Flat or slightly curved surfaces that glide", "Biaxial or triaxial gliding", "Intercarpal and intertarsal joints"],
            ["Hinge", "A convex surface fits a concave one", "Uniaxial", "Elbow, ankle, interphalangeal joints"],
            ["Pivot", "A rounded surface turns in a ring", "Uniaxial", "Atlantoaxial and radioulnar joints"],
            ["Condylar (condyloid)", "An oval projection fits an oval depression", "Biaxial", "Wrist, metacarpophalangeal joints 2 to 5"],
            ["Saddle", "Each surface is both concave and convex", "Biaxial", "Carpometacarpal joint of the thumb"],
            ["Ball and socket", "A ball fits a cup", "Triaxial", "Shoulder and hip"]], False),
    ],
    "III": [
        # notes/m3-vessels.html
        ("Arteriole", "The kinds of blood vessels", "In order, from the heart out to the tissues and back.", ["Vessel", "Its wall", "Its role or where to find it"], [
            ["Elastic artery", "Thick tunica media full of elastic lamellae", "Stretches and recoils with each heartbeat: aorta, pulmonary trunk, common carotid"],
            ["Muscular artery", "Thick tunica media of mostly smooth muscle", "Carries blood to specific organs: brachial, radial, femoral"],
            ["Arteriole", "One or two layers of smooth muscle", "Controls how much blood enters a capillary bed"],
            ["Continuous capillary", "Tunica intima only: an unbroken endothelium", "Muscle, skin, lungs, brain; the most common capillary"],
            ["Fenestrated capillary", "Tunica intima only: an endothelium with small pores", "Kidney, small intestine, most endocrine glands"],
            ["Sinusoid", "Large openings and an incomplete basement membrane", "Liver, spleen, red bone marrow; whole cells can cross"],
            ["Venule", "Thin and porous", "Collects blood from the capillaries"],
            ["Vein", "Thin tunica media, wide lumen, valves", "Carries blood back to the heart under low pressure"]], True),
        # notes/m3-vessel-disorders.html
        ("=Fetal circulation, on the model", "Fetal structures and their adult remnants", "", ["Fetal structure", "What it does before birth", "What it becomes"], [
            ["Umbilical vein", "Carries oxygen-rich blood from the placenta to the fetus", "Ligamentum teres (round ligament of the liver)"],
            ["Ductus venosus", "Lets blood bypass the liver to reach the inferior vena cava", "Ligamentum venosum"],
            ["Foramen ovale", "Lets blood pass from the right atrium to the left atrium", "Fossa ovalis"],
            ["Ductus arteriosus", "Lets blood pass from the pulmonary trunk to the aorta", "Ligamentum arteriosum"],
            ["Umbilical arteries", "Carry oxygen-poor blood back to the placenta", "Medial umbilical ligaments"]], True),
        # notes/bio004-m4-respiratory.html
        ("=The respiratory zone and the alveolus", "The wall of the alveolus", "", ["Structure", "What it is", "Job"], [
            ["Type I alveolar cells", "Thin, flat cells that make up most of the wall", "Gases cross through them"],
            ["Type II alveolar cells", "Rounder, cuboidal cells scattered among the type I cells", "Make surfactant, which keeps the alveoli from collapsing"],
            ["Alveolar macrophages", "Dust cells that move over the inner surface", "Engulf dust and microbes"],
            ["Respiratory membrane", "Type I cell, fused basement membranes, capillary endothelium", "Where gases are exchanged between air and blood"]], True),
        # https://www.kenhub.com/en/library/anatomy/the-neuromuscular-junction-structure-and-function ; on the 2025-2026 list under Muscle Microanatomy
        ("The sarcomere model", "The neuromuscular junction", "Where a motor neuron meets a skeletal muscle fiber. The neuron is the presynaptic side; the muscle fiber is the postsynaptic side.", ["Structure", "What it is"], [
            ["Motor neuron and its axon terminals", "A multipolar neuron. Its axon branches at the end, and each branch reaches one muscle fiber"],
            ["Synaptic end bulb", "The swollen tip of an axon terminal"],
            ["Synaptic vesicles", "Small sacs in the end bulb that hold acetylcholine"],
            ["Synaptic cleft", "The narrow gap between the neuron and the muscle fiber"],
            ["Motor end plate", "The folded part of the sarcolemma across the gap; it holds the acetylcholine receptors"]], True),
    ],
    "IV": [
        # https://anatomy.ttuhscep.edu/schemes/pelvicwall_tables.html
        ("Abdominal wall muscles", "Muscles of the pelvic floor", "Together these form the pelvic diaphragm, the floor that holds up the pelvic organs.", MUS, [
            ["Levator ani (puborectalis, pubococcygeus, iliococcygeus)", "Body of the pubis, fascia of the obturator internus, and ischial spine", "Coccyx and the anococcygeal raphe; the puborectalis loops behind the rectum", "Supports and lifts the pelvic floor; the puborectalis pulls the rectum forward", "Branches of the ventral rami of S3 and S4"],
            ["Coccygeus", "Ischial spine", "Side of the coccyx and the lower sacrum", "Supports and lifts the pelvic floor", "Branches of the ventral rami of S3 and S4"]], True),
        # notes/bio004-m4-endocrine.html
        ("Thyroid tissue, on the slide", "Parathyroid tissue, on the slide", "Follicles and colloid mean thyroid. Packed cords of cells with no colloid mean parathyroid.", ["Cell", "What it looks like", "What to know"], [
            ["Chief cells", "Small, numerous, with round nuclei and pale cytoplasm", "Make the hormone of the gland"],
            ["Oxyphil cells", "Larger and fewer, with dark pink cytoplasm", "Their function is not fully understood"]], True),
    ],
    "V": [
        # notes/bio004-m5-urinary.html
        ("Gross anatomy of the urinary system", "The three layers around the kidney", "From the kidney outward. The parenchyma is the cortex and medulla together, the tissue that holds the nephrons.", ["Layer", "What it is", "Job"], [
            ["Renal capsule", "Smooth fibrous layer on the surface of the kidney", "Keeps its shape"],
            ["Adipose capsule", "Layer of fat around the renal capsule", "Cushions the kidney and helps hold it in place"],
            ["Renal fascia", "Dense connective tissue, the outermost layer", "Anchors the kidney and adrenal gland to the body wall"]], True),
        ("The renal corpuscle", "The filtration membrane", "In the order the fluid crosses it, from the blood to the capsular space.", ["Layer", "What it is", "What it holds back"], [
            ["Fenestrated endothelium", "The wall of the glomerular capillary, with pores", "Blood cells and platelets"],
            ["Basement membrane", "The layer between the capillary and the podocytes", "Large plasma proteins"],
            ["Filtration slits", "The gaps between the foot processes of the podocytes", "Most of the medium-sized proteins that get past the basement membrane"]], True),
        ("The renal tubule and the juxtaglomerular apparatus", "The two kinds of nephrons", "", ["Nephron", "Renal corpuscle", "Loop of Henle", "Capillaries along the tubule", "Share"], [
            ["Cortical nephron", "Outer cortex", "Short; barely enters the medulla", "Peritubular capillaries", "About 85 percent"],
            ["Juxtamedullary nephron", "Deep cortex, next to the medulla", "Long; reaches deep into the medulla", "Vasa recta", "About 15 percent"]], True),
        ("The bladder and urethra", "The wall of the bladder, inside out", "", ["Layer", "What it is", "What to know"], [
            ["Mucosa", "Transitional epithelium on a lamina propria", "Folds into rugae when the bladder is empty; the trigone stays smooth"],
            ["Detrusor muscle", "Layers of smooth muscle", "Contracts to empty the bladder"],
            ["Adventitia", "Outer fibrous connective tissue", "The upper surface is covered by peritoneum instead"]], True),
        # notes/bio004-m5-female-reproductive.html
        ("The vagina and the vulva", "The mammary gland", "", ["Structure", "What it is"], [
            ["Lobes", "The 15 to 20 compartments of the gland, separated by fat"],
            ["Lobules", "The smaller parts of each lobe"],
            ["Alveoli", "The small sacs of cells that secrete milk"],
            ["Lactiferous ducts", "One for each lobe; carry milk toward the nipple"],
            ["Lactiferous sinus", "The widened end of a duct, just before the nipple"],
            ["Nipple", "Where the lactiferous ducts open"],
            ["Areola", "The ring of pigmented skin around the nipple"],
            ["Suspensory ligaments", "Connective tissue from the skin to the fascia over the pectoralis major; support the breast"]], True),
        # notes/bio004-m5-brain.html
        ("Midsagittal section", "Deep structures of the cerebrum, on a section", "The first five are the basal nuclei (basal ganglia). The putamen and globus pallidus together are the lentiform nucleus.", ["Structure", "Where it is", "What to know"], [
            ["Caudate nucleus", "Curves along the lateral ventricle", "Medial to the internal capsule"],
            ["Putamen", "Outer part of the lentiform nucleus", "Lateral to the globus pallidus, and darker"],
            ["Globus pallidus", "Inner part of the lentiform nucleus", "Paler; next to the internal capsule"],
            ["Subthalamic nucleus", "Diencephalon, below the thalamus", "Grouped with the basal nuclei by function"],
            ["Substantia nigra", "Midbrain, just behind the crus cerebri", "Dark; grouped with the basal nuclei by function"],
            ["Internal capsule", "Between the thalamus and caudate nucleus on the inside and the lentiform nucleus on the outside", "Projection fibers between the cortex and the rest of the CNS"],
            ["Hippocampus", "Medial temporal lobe, in the floor of the lateral ventricle", "Limbic system; forms new memories"],
            ["Amygdala", "Medial temporal lobe, just in front of the hippocampus", "Limbic system; fear and emotion"]], True),
        ("Midsagittal section", "White matter of the cerebrum", "", ["Fibers", "What they connect", "Example to find"], [
            ["Association fibers", "Areas inside one hemisphere", "Arcuate fasciculus"],
            ["Commissural fibers", "The right and left hemispheres", "Corpus callosum"],
            ["Projection fibers", "The cortex with the brainstem and spinal cord", "Internal capsule"]], True),
        # notes/bio004-m5-brainstem.html
        ("The medulla oblongata", "Vital centers of the medulla", "Inside the medulla. Know where they are; you cannot see them on the model.", ["Center", "What it controls"], [
            ["Cardiac center", "Rate and force of the heartbeat"], ["Respiratory center", "Basic rhythm of breathing"], ["Vasomotor center", "Diameter of the blood vessels, and so blood pressure"]], False),
        # notes/bio004-m5-meninges-csf.html
        ("The choroid plexus, on the slide and the model", "The blood-brain barrier", "From the blood outward.", ["Part", "What it does"], [
            ["Capillary endothelium", "Cells joined by tight junctions, so nothing slips between them"],
            ["Basement membrane", "Surrounds the endothelium"], ["Astrocyte end-feet", "Wrap the outside of the capillary and help keep the junctions tight"]], True),
        # notes/bio004-m5-nervous-tissue.html
        ("Multipolar neuron, on the slide and the model", "The synapse", "", ["Structure", "What it is"], [
            ["Synaptic end bulb", "The swollen tip of an axon terminal"], ["Synaptic vesicles", "Small sacs in the end bulb that hold neurotransmitter"],
            ["Synaptic cleft", "The narrow gap between the two cells"], ["Axodendritic synapse", "Axon to dendrite; the most common"],
            ["Axosomatic synapse", "Axon to cell body"], ["Axoaxonic synapse", "Axon to axon"]], True),
        ("Multipolar neuron, on the slide and the model", "How neurons are classified", "Every neuron gets one name for its shape and one for its job.", ["Neuron", "How to tell", "Example"], [
            ["Multipolar", "One axon and many dendrites", "Motor neurons and most neurons in the brain and cord"],
            ["Bipolar", "One axon and one dendrite", "Retina, olfactory epithelium, inner ear"],
            ["Unipolar", "One process that splits in two", "Sensory neurons with cell bodies in the dorsal root ganglion"],
            ["Sensory (afferent)", "Carries signals toward the CNS", "Touch neuron from the fingertip"],
            ["Interneuron", "Lies inside the CNS, between other neurons", "Dorsal horn of the spinal cord"],
            ["Motor (efferent)", "Carries signals away from the CNS", "Neuron to a skeletal muscle"]], True),
        # notes/bio004-m5-cord-pns-cranial-nerves.html
        ("Nerves to find on the cadaver and the models", "Sensory receptors", "", ["Receptor", "Where it is", "What it detects"], [
            ["Free nerve endings", "Epithelium and connective tissue all over the body", "Pain, temperature, crude touch"],
            ["Tactile (Merkel) discs", "Stratum basale of the epidermis", "Light touch"],
            ["Hair follicle receptors", "Around the base of a hair follicle", "Bending of a hair"],
            ["Tactile (Meissner's) corpuscles", "Dermal papillae of hairless skin", "Light, fine touch"],
            ["Lamellated (Pacinian) corpuscles", "Deep dermis and hypodermis", "Deep pressure and vibration"],
            ["Bulbous (Ruffini) corpuscles", "Deep dermis, hypodermis, joint capsules", "Steady pressure and stretch of the skin"],
            ["Muscle spindles", "Inside skeletal muscle", "Stretch of the muscle"],
            ["Tendon organs", "In tendons, near the muscle", "Tension on the tendon"]], True),
        # V1 to V3: notes/bio004-m5-cord-pns-cranial-nerves.html. CN VII: https://www.physio-pedia.com/Facial_nerve . Both on the 2025-2026 list, Anterior Neck item 3
        ("Structures associated with the cranial nerves", "Branches of the trigeminal and facial nerves", "", ["Branch", "What it serves"], [
            ["CN V, ophthalmic (V1)", "Sensation from the forehead, scalp, and upper eyelid"],
            ["CN V, maxillary (V2)", "Sensation from the cheek, upper lip, and upper teeth"],
            ["CN V, mandibular (V3)", "Sensation from the lower face and lower teeth; moves the muscles of chewing"],
            ["CN VII, temporal (frontal)", "Forehead and eyebrow muscles, upper orbicularis oculi"],
            ["CN VII, zygomatic", "Lower orbicularis oculi and muscles of the cheek"],
            ["CN VII, buccal", "Buccinator, upper orbicularis oris, and muscles of the upper lip and nose"],
            ["CN VII, marginal mandibular", "Muscles of the lower lip and chin"],
            ["CN VII, cervical", "Platysma"]], True),
    ],
}

# Her Round Table steps, from the last pages of the 2025-2026 list, shortened. Printed after the last set of questions.
ROUNDS = ("The Round Table: how to quiz each other at your lab table", "Everyone takes part. Mistakes are expected, and pulling the name out of your own memory is what makes it stick.", [
    ("Round one.", "One person identifies the structures out loud for the group. Start with 5 to 8. Each round, add a few more and keep the earlier ones, until you have 15 to 20."),
    ("Round two.", "One person reads structures off the list in random order. The person being tested points to each one. Trade places until everyone has read and been tested."),
    ("Round three.", "Reverse it. The tester points, and the person being tested says the name out loud, and spells it if the spelling is hard."),
    ("Round four.", "Each person takes a turn pointing to every structure on the model and naming all of them from memory."),
    ("Round five.", "Add what you know about each structure: its function, what it is made of, and how you can tell it apart. Example: name the opening, then name what passes through it.")],
    "Between classes, keep the structures you know apart from the ones you do not know yet, test yourself instead of rereading, and space your practice over several days.")
