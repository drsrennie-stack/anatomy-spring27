"""Structures on the master structure list (BIO004-Structure-List.html) that the five practical packets never had,
plus one new chart. Added Dec 28, 2026. Dr. Rennie has not reviewed these yet: the draft marks each one NEW.
To take one out, delete its line."""

# practical: {group name: [structures added to that group]}
ITEMS = {
    "II": {
        "Lateral skull": ["Pterion"],
        "Anterior skull": ["Superior nasal meatus"],
        "Typical cervical vertebra": ["Intervertebral notch"],
        "Typical thoracic and lumbar vertebra": ["Intervertebral notch"],
        "Sacrum and coccyx": ["Sacral canal", "Transverse ridges"],
        "Rib": ["Tubercle", "Angle of the rib", "Costal groove", "Costal cartilage"],
    },
    "III": {"Forearm, posterior compartment": ["Extensor indicis"]},
    "IV": {"The leg": ["Fibularis tertius"]},
}

# practical: [(put after this group, new group name, note, [structures])]
GROUPS = {
    "I": [("Stratum basale", "Cells of the epidermis", "", ["Keratinocytes", "Melanocytes"])],
    "II": [
        # Dec 28: her ask, "the layers of the facial plate", read as the physeal (epiphyseal) plate. Zone names match notes/m2-bone.html.
        ("Gross anatomy of a long bone", "Epiphyseal (physeal, growth) plate, layers", "Numbered in order, from the epiphysis to the diaphysis.", [
            "1. Zone of resting cartilage", "2. Zone of proliferation", "3. Zone of hypertrophy", "4. Zone of calcification", "5. Zone of ossification"]),
        ("Rib", "Types of ribs", "", ["True (vertebrosternal) ribs, 1 to 7", "False (vertebrochondral) ribs, 8 to 10", "Floating (vertebral) ribs, 11 and 12"]),
        ("Lateral skull", "Temporal bone, regions", "", ["Squamous region", "Tympanic region", "Mastoid region", "Petrous region"]),
        ("Hyoid bone", "Ear ossicles", "", ["Malleus (hammer)", "Incus (anvil)", "Stapes (stirrup)"]),
        ("For any joint you are given, be ready to", "Types of joints", "", [
            "Fibrous: suture", "Fibrous: syndesmosis", "Fibrous: gomphosis", "Cartilaginous: synchondrosis", "Cartilaginous: symphysis",
            "Synovial: plane", "Synovial: hinge", "Synovial: pivot", "Synovial: condylar", "Synovial: saddle", "Synovial: ball and socket"]),
        ("For any joint you are given, be ready to", "Movements at synovial joints", "Show each movement on yourself or your lab partner.", [
            "Gliding", "Rotation", "Flexion / extension", "Abduction / adduction", "Circumduction", "Pronation / supination",
            "Dorsiflexion / plantar flexion (ankle)", "Inversion / eversion (foot)", "Protraction / retraction", "Elevation / depression"]),
    ],
}

MICROSCOPE = ["Eyepiece with ocular lens", "Revolving nosepiece", "Scanning objective (4x)", "Low power objective (10x)", "High power objective (40x)",
              "100x objective", "Stage", "Condenser", "Iris diaphragm lever", "Coarse adjustment knob", "Fine adjustment knob", "Arm", "Lamp", "Field of view"]

# practical: [(chart title, row to put it after, cells)]
ROWS = {
    # notes/m3-arm-muscles.html; https://www.meddean.luc.edu/lumen/meded/grossanatomy/dissector/mml/exi.htm
    "III": [("Posterior forearm (extensor compartment)", "Extensor pollicis longus",
             ["Extensor indicis", "Posterior ulna and interosseous membrane", "Extensor expansion of digit 2", "Extends the index finger", "Radial nerve, deep branch (posterior interosseous)"])],
    # https://kenhub.com/en/library/anatomy/fibularis-tertius-muscle ; https://rad.uw.edu/muscle-atlas/peroneus-tertius
    "IV": [("Muscles of the leg", "Extensor digitorum longus",
            ["Fibularis tertius", "Lower third of the medial fibula and the interosseous membrane", "Base of metatarsal 5, dorsal surface", "Dorsiflexes and everts the foot", "Deep fibular nerve"])],
}

# New chart. Checked against the UAMS and Texas Tech anatomy tables (origin, insertion, nerve), Elsevier Complete Anatomy (external oblique)
# and Kenhub (internal oblique, rotation). The first two also list L1 branches for the external oblique; Elsevier gives T7 to T12 only.
# https://medicine.uams.edu/neurobiology/education/medical-school-courses/human-structure-module/anatomy-tables/muscle-tables/muscles-of-the-abdominal-region
# https://anatomy.ttuhscep.edu/anatomytables/muscles_abdomen.html
# https://www.elsevier.com/resources/anatomy/muscular-system/muscles-of-abdomen/external-abdominal-oblique-muscle/21869
# https://www.kenhub.com/en/library/anatomy/internal-abdominal-oblique-muscle
L1 = "Intercostal nerves (T7 to T11), subcostal nerve (T12), iliohypogastric and ilioinguinal nerves (L1)"
CHART = ("IV", "Muscles of the abdominal wall",
         "The flat muscles, superficial to deep, are the external oblique, the internal oblique and the transversus abdominis. Their aponeuroses form the rectus sheath around the rectus abdominis.",
         [["Rectus abdominis", "Pubic crest and pubic symphysis", "Xiphoid process and costal cartilages 5 to 7", "Flexes the trunk and compresses the abdomen", "Intercostal nerves (T7 to T11) and subcostal nerve (T12)"],
          ["External abdominal oblique", "Outer surfaces of ribs 5 to 12", "Linea alba, pubic crest and tubercle, anterior half of the iliac crest", "Both sides flex the trunk and compress the abdomen. One side bends the trunk to the same side and rotates it to the opposite side", "Intercostal nerves (T7 to T11) and subcostal nerve (T12)"],
          ["Internal abdominal oblique", "Thoracolumbar fascia, anterior two thirds of the iliac crest, lateral two thirds of the inguinal ligament", "Lower 3 or 4 ribs, linea alba, pubic crest", "Both sides flex the trunk and compress the abdomen. One side bends and rotates the trunk to the same side", L1],
          ["Transversus abdominis", "Lower 6 ribs, thoracolumbar fascia, anterior iliac crest, lateral third of the inguinal ligament", "Linea alba, pubic crest and pecten pubis", "Compresses the abdomen", L1]])
