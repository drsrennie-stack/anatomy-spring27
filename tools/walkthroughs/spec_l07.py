"""Walkthrough spec: L07 Articulations and joints (Wed Feb 17, 2027). Competencies 50 to 55, Module 2, Midterm Exam II.

Follows the order and wording of the Module 2 joints notes (notes/m2-joints.html), including her Dec 28 asks:
meniscus healing, bursitis, medial and lateral epicondylitis, nursemaid's elbow.
Photos: her Loops joint images (skeleton, skull, pelvis, C1 and C2, knee model) from the old L07 walkthrough, with the old
arrows painted out by l07-figures/photos.py (the knee keeps its own arrows; our numbers sit at their tails).
Drawings: l07-figures/draw.py, same hand-drawn look as L06, color on screen and -bw in the packet.
"""

LESSON = {
    "id": "l07", "file": "walk-l07-joints",
    "eyebrow": "BIO 004 · Walkthrough · Wed Feb 17",
    "title": "Articulations", "accent": "and joints",
    "due": "Wednesday, February 17, before class",
    "competencies": "50 to 55", "exam": "Midterm Exam II",
    "img_dir": "img/walk/l07", "fig_h": 190,
}

IMAGES = {
    "classes": ("classes.jpg", 1200, 420, "Hand drawing of three joints side by side: two plates of bone meeting at a jagged seam, two blocks of bone with a thick pad between them, and two bone ends with a fluid-filled space wrapped in a sleeve"),
    "skull": ("skull.jpg", 1098, 1037, "Photo of a skull from the left side, with its jagged seams and its teeth"),
    "pubic": ("pubic.jpg", 1208, 931, "Photo of a pelvis from the front, with a pale pad joining the two pubic bones in the midline"),
    "chest": ("chest.jpg", 1172, 1080, "Photo of a skeleton's upper chest and right shoulder from the front: clavicle, scapula, head of the humerus, sternum and ribs"),
    "synovial": ("synovial.jpg", 1200, 800, "Hand drawing of a joint cut down the middle: two bone ends capped with blue cartilage, a yellow fluid space between them, a two-layer sleeve on each side, a band outside the sleeve on the left, a small wedge inside the space on the right, and a small sac between the bone and a tendon on the right"),
    "movemap": ("movemap.jpg", 1200, 610, "Hand-drawn mind map with empty boxes: one box in the middle, four branch boxes, and three small boxes on each branch"),
    "six": ("six.jpg", 1200, 660, "Hand drawing of six pairs of bone ends: two flat plates, a spool in a trough, a peg in a ring seen from above, an oval bump in an oval hollow, two saddles fitted together, and a ball in a cup, with arrows showing how each moves"),
    "occipital": ("occipital.jpg", 1500, 706, "Photo of the base of a skull from below beside the first vertebra, the atlas, seen from above"),
    "atlantoaxial": ("atlantoaxial.jpg", 811, 763, "Photo of the first two vertebrae together, seen from above and behind: a peg of the second vertebra points up through the ring of the first"),
    "knee": ("knee.jpg", 1419, 1026, "Two photos of a knee model with black arrows. Left: the front of the knee with the kneecap inside its tendon. Right: the front with the kneecap removed, showing the cartilage pads and the crossing ligaments inside"),
    "meniscus": ("meniscus.jpg", 1200, 560, "Hand drawing of the top of the tibia from above with its two menisci. The left one is a wide C in three bands, dark red outside, pink in the middle and white inside. The right one is almost a closed ring"),
}

STOPS = [
    {"id": "start", "name": "Start"},
    {"id": "classes", "name": "Classifying joints", "dump": "brain dump sheet **50** (Structural and functional joint classification)."},
    {"id": "fibcart", "name": "Fibrous and cartilaginous joints", "dump": "brain dump sheet **51** (Fibrous and cartilaginous joints)."},
    {"id": "syn", "name": "The synovial joint", "dump": "brain dump sheet **52** (Synovial joint structure and accessory parts)."},
    {"id": "move", "name": "Movements", "dump": "brain dump sheet **53** (Movements at synovial joints)."},
    {"id": "six", "name": "Six synovial joint types", "cols": 3, "dump": "brain dump sheet **54** (Six synovial joint types)."},
    {"id": "shoulder", "name": "The shoulder", "dump": "the shoulder half of brain dump sheet **55** (Shoulder and knee joint structure)."},
    {"id": "knee", "name": "The knee", "dump": "the knee half of brain dump sheet **55**."},
    {"id": "sick", "name": "Joint injuries and disorders", "dump": "the three meniscus zones on a blank page, with red heals, white does not beside them."},
    {"id": "end", "name": "Check it"},
]

INTRO = [{
    "stop": "start", "kind": "intro", "img": "classes", "name": "Two questions for every joint",
    "lead": "A joint is where two or more bones meet. At every joint, ask the same two questions. **What holds the bones together?** **How much can they move?**",
    "list": ["First the **three structural classes** and the **three functional classes**",
             "Then the **synovial joint**: its parts, its movements and its six types",
             "Then the **shoulder** and the **knee**, and what goes wrong with joints"],
    "write": "Fill in your note packet as you watch. Every number on the screen matches a numbered box in the packet. After each topic, draw it on the brain dump sheet named in the packet.",
    "note": "Pre-work for Wednesday, February 17. This material is on Midterm Exam II and Practical Exam II.",
}]

T, B, LF, R = "top", "bottom", "left", "right"

CLASSES = [
    {"stop": "classes", "n": 1, "img": "classes", "name": "Fibrous joint", "mark": {"x": 15, "y": 4},
     "rows": [["Cavity:", "**None**"], ["Held by:", "**Dense connective tissue** rich in collagen fibers"], ["Movement:", "Little or none"]]},
    {"stop": "classes", "n": 2, "img": "classes", "name": "Cartilaginous joint", "mark": {"x": 50, "y": 4},
     "rows": [["Cavity:", "**None**"], ["Held by:", "**Cartilage**, hyaline or fibrocartilage"], ["Movement:", "Little or none"]]},
    {"stop": "classes", "n": 3, "img": "classes", "name": "Synovial joint", "mark": {"x": 69, "y": 16},
     "rows": [["Cavity:", "**Present**: a synovial cavity between the bones"], ["Held by:", "The **articular capsule**, made of dense irregular connective tissue"], ["Movement:", "**Free**. Every synovial joint is a diarthrosis."]],
     "note": "Structure asks what holds the bones. Function asks how much they move. A joint on the exam can be asked either way."},
    {"stop": "classes", "kind": "notes", "img": "classes", "name": "Functional classes: how much it moves",
     "rows": [["Synarthrosis:", "**Immovable**. Sutures of the skull, gomphoses."],
              ["Amphiarthrosis:", "**Slightly movable**. Syndesmoses, symphyses."],
              ["Diarthrosis:", "**Freely movable**. All synovial joints."],
              ["Trade-off:", "More movement means **less stability**"]]},
]

FIBCART = [
    {"stop": "fibcart", "n": 4, "img": "skull", "name": "Suture", "mark": {"x": 36, "y": 3}, "arrow": {"x": 51, "y": 9},
     "rows": [["Class:", "**Fibrous**"], ["Built from:", "Thin layers of **dense irregular connective tissue**, with interlocking edges that add strength and absorb shock"],
              ["Movement:", "**Immovable** in adults (synarthrosis). Slightly movable in infants and children."], ["Found:", "**Only** between the bones of the skull"]]},
    {"stop": "fibcart", "n": 5, "img": "skull", "name": "Gomphosis", "arrow": {"x": 15, "y": 72.5}, "side": LF,
     "rows": [["Class:", "**Fibrous**: a cone-shaped peg in a socket"], ["Held by:", "The **periodontal ligament**"],
              ["Movement:", "**Immovable** (synarthrosis)"], ["Example:", "A **tooth** in its bony socket"]]},
    {"stop": "fibcart", "kind": "notes", "img": "skull", "name": "Three more fibrous joints",
     "rows": [["Syndesmosis:", "Bones united by a **ligament**, more space than a suture. Slightly movable. The **distal tibiofibular** joint."],
              ["Interosseous membrane:", "A **sheet** of dense connective tissue between neighboring long bones. **Radius and ulna**, **tibia and fibula**."],
              ["Synostosis:", "Two bones **fuse completely** into one, as when a suture ossifies in adulthood"]]},
    {"stop": "fibcart", "n": 6, "img": "pubic", "name": "Pubic symphysis", "mark": {"x": 52, "y": 92}, "arrow": {"x": 52, "y": 70},
     "rows": [["Class:", "**Cartilaginous**: a symphysis"], ["Held by:", "A broad, flat disc of **fibrocartilage**"],
              ["Movement:", "**Slightly movable** (amphiarthrosis)"], ["Rule:", "**Every symphysis lies in the midline**"]]},
    {"stop": "fibcart", "n": 7, "img": "chest", "name": "Manubriosternal joint", "arrow": {"x": 70, "y": 47.5}, "side": R,
     "rows": [["Class:", "**Cartilaginous**: a symphysis"], ["Joins:", "The **manubrium** and the **body** of the sternum"],
              ["Movement:", "**Slightly movable**"], ["Other symphysis:", "The **intervertebral joints** between vertebral bodies"]]},
    {"stop": "fibcart", "kind": "notes", "img": "chest", "name": "The other cartilaginous joint: synchondrosis",
     "rows": [["Held by:", "**Hyaline** cartilage"], ["Movement:", "**Immovable** (synarthrosis)"],
              ["Example 1:", "The **epiphyseal growth plate**. It becomes a synostosis when bone replaces the cartilage."],
              ["Example 2:", "The joint between the **first rib** and the **manubrium**"]]},
]

SYN = [
    {"stop": "syn", "n": 8, "img": "synovial", "fig_h": 340, "name": "Articular cartilage", "mark": {"x": 9, "y": 43}, "arrow": {"x": 40, "y": 50.1},
     "rows": [["Tissue:", "**Hyaline cartilage** covering the bone ends"], ["Job:", "Smooth and slippery. **Reduces friction** and **absorbs shock**."],
              ["Does not:", "Bind the bones together"]]},
    {"stop": "syn", "n": 9, "img": "synovial", "name": "Synovial (joint) cavity", "mark": {"x": 9, "y": 66}, "arrow": {"x": 45, "y": 56},
     "rows": [["What:", "The space between the bones"], ["Holds:", "**Synovial fluid**"], ["Means:", "This joint is **freely movable**"]]},
    {"stop": "syn", "n": 10, "img": "synovial", "name": "Synovial membrane", "mark": {"x": 9, "y": 31}, "arrow": {"x": 35.4, "y": 40},
     "rows": [["Where:", "The **inner layer** of the articular capsule"], ["Tissue:", "**Areolar** connective tissue with elastic fibers"], ["Job:", "**Secretes synovial fluid**"]]},
    {"stop": "syn", "n": 11, "img": "synovial", "name": "Fibrous membrane", "mark": {"x": 9, "y": 79}, "arrow": {"x": 33.2, "y": 70.8},
     "rows": [["Where:", "The **outer layer** of the articular capsule"], ["Tissue:", "**Dense irregular** connective tissue, attached to the **periosteum**"],
              ["Job:", "Strong and flexible. **Unites the bones**."]]},
    {"stop": "syn", "n": 12, "img": "synovial", "name": "Ligament", "mark": {"x": 9, "y": 55}, "arrow": {"x": 27.8, "y": 56},
     "rows": [["What:", "A thick bundle of **dense regular** connective tissue running from **bone to bone**"], ["Job:", "Resists strain and **prevents dislocation**"],
              ["This one:", "**Extracapsular**: outside the capsule, like the collateral ligaments of the knee"]]},
    {"stop": "syn", "n": 13, "img": "synovial", "name": "Articular disc (meniscus)", "mark": {"x": 91, "y": 55}, "arrow": {"x": 64, "y": 55},
     "rows": [["Tissue:", "A crescent-shaped pad of **fibrocartilage**"], ["Jobs:", "Improves the **fit**, **absorbs shock**, spreads the weight and the synovial fluid"],
              ["Example:", "The medial and lateral **menisci** of the knee"]]},
    {"stop": "syn", "n": 14, "img": "synovial", "name": "Bursa", "mark": {"x": 91, "y": 20}, "arrow": {"x": 65.7, "y": 23.8},
     "rows": [["What:", "A small **sac of fluid**"], ["Where:", "Between skin, bone, muscle, **tendon** or ligament, where they rub"], ["Job:", "**Reduces friction**"]],
     "note": "Sacs of fluid sit where things rub. The same idea, wrapped around a tendon, is a tendon sheath."},
    {"stop": "syn", "kind": "notes", "img": "synovial", "name": "Synovial fluid and its four jobs",
     "rows": [["What it is:", "A clear, pale-yellow, slippery fluid of **hyaluronic acid** and interstitial fluid"],
              ["Lubrication:", "A thin film that **reduces friction**"],
              ["Nourishment:", "Brings oxygen and nutrients to the **avascular articular cartilage** and removes wastes"],
              ["Defense:", "**Phagocytic cells** clear microbes and debris"],
              ["Warm-up effect:", "**Gel-like at rest**, it thins as the joint moves"]]},
    {"stop": "syn", "kind": "notes", "img": "synovial", "name": "More accessory structures",
     "rows": [["Intracapsular ligaments:", "**Inside** the capsule but kept out of the cavity by synovial folds. The **cruciate** ligaments of the knee."],
              ["Labrum:", "A **fibrocartilage rim** that deepens the socket of a ball-and-socket joint. **Shoulder** and **hip**."],
              ["Tendon sheath:", "A **tube-shaped bursa** around a tendon in a tight space, as at the wrist and ankle"],
              ["Articular fat pads:", "Pads of **adipose tissue** that may cushion the joint"],
              ["Nerve supply:", "The same nerves that supply the **muscles that move the joint**. They carry pain."],
              ["Blood supply:", "Arteries supply the capsule and ligaments. The **cartilage has none**: synovial fluid feeds it."]]},
]

MOVE = [
    {"stop": "move", "n": 15, "img": "movemap", "name": "Gliding", "mark": {"x": 3, "y": 6}, "arrow": {"x": 6.2, "y": 12},
     "rows": [["What happens:", "Simple back-and-forth or side-to-side sliding"], ["Angle between bones:", "**Does not change**"], ["Example:", "The intercarpal joints"]]},
    {"stop": "move", "n": 16, "img": "movemap", "name": "Angular movements", "mark": {"x": 97, "y": 6}, "arrow": {"x": 94, "y": 12},
     "rows": [["What happens:", "The **angle** between the bones changes"],
              ["Flexion, extension:", "**Decrease**, then **increase** the angle. Hyperextension goes past anatomical position."],
              ["Abduction, adduction:", "**Away from**, then **toward** the midline"],
              ["Also angular:", "**Lateral flexion** (bending sideways) and **circumduction** (the distal end moves in a circle)"]]},
    {"stop": "move", "n": 17, "img": "movemap", "name": "Rotation", "mark": {"x": 3, "y": 94}, "arrow": {"x": 6.2, "y": 88},
     "rows": [["What happens:", "A bone **turns around its own long axis**"], ["Medial rotation:", "Toward the midline"], ["Lateral rotation:", "Away from the midline"],
              ["Example:", "Shaking the head no, at the atlantoaxial joint"]]},
    {"stop": "move", "n": 18, "img": "movemap", "name": "Special movements", "mark": {"x": 97, "y": 94}, "arrow": {"x": 94, "y": 88},
     "rows": [["What they are:", "Movements found **only at certain joints**"], ["Come in:", "**Pairs**, one the opposite of the other"],
              ["One that has no pair:", "**Opposition** of the thumb"]]},
    {"stop": "move", "kind": "notes", "img": "movemap", "name": "The special movements, in pairs",
     "rows": [["Elevation, depression:", "Lifting a part **up**, then lowering it, as in shrugging"],
              ["Protraction, retraction:", "Moving a part **forward**, then back, as in jutting the jaw"],
              ["Inversion, eversion:", "Turning the sole **inward**, then **outward**"],
              ["Dorsiflexion, plantar flexion:", "Bending the foot **up**, then pointing the toes **down**"],
              ["Supination, pronation:", "Turning the palm to face **anteriorly**, then **posteriorly**"],
              ["Opposition:", "Moving the thumb across the palm to touch the **fingertips**"]],
     "note": "Have students do each one with their own body as they write it."},
]

SIX = [
    {"stop": "six", "n": 19, "img": "six", "name": "Plane joint", "mark": {"x": 4, "y": 6},
     "rows": [["Surfaces:", "**Flat** or slightly curved"], ["Movement:", "**Gliding**"], ["Examples:", "The **intercarpal** and **intertarsal** joints"]]},
    {"stop": "six", "n": 20, "img": "six", "name": "Hinge joint", "mark": {"x": 37.3, "y": 6},
     "rows": [["Surfaces:", "A **convex** surface fits a **concave** one"], ["Axes:", "**Uniaxial**: flexion and extension only"], ["Examples:", "**Elbow**, **ankle**, interphalangeal joints"]]},
    {"stop": "six", "n": 21, "img": "six", "name": "Pivot joint", "mark": {"x": 70.7, "y": 6},
     "rows": [["Surfaces:", "A rounded surface turns inside a **ring** of bone and ligament"], ["Axes:", "**Uniaxial**: rotation"], ["Examples:", "The **atlantoaxial** and **radioulnar** joints"]]},
    {"stop": "six", "n": 22, "img": "six", "name": "Condyloid joint", "mark": {"x": 4, "y": 56},
     "rows": [["Surfaces:", "An **oval** projection fits an **oval** depression"], ["Axes:", "**Biaxial**"], ["Examples:", "The **wrist** (radiocarpal) and the **knuckles** (metacarpophalangeal)"]]},
    {"stop": "six", "n": 23, "img": "six", "name": "Saddle joint", "mark": {"x": 37.3, "y": 56},
     "rows": [["Surfaces:", "Each one is **both concave and convex**"], ["Axes:", "**Biaxial**"], ["Example:", "The **carpometacarpal joint of the thumb**"]]},
    {"stop": "six", "n": 24, "img": "six", "name": "Ball-and-socket joint", "mark": {"x": 68, "y": 53},
     "rows": [["Surfaces:", "A **ball** fits a **cup**"], ["Axes:", "**Triaxial**: the most freedom of the six"], ["Examples:", "The **shoulder** and the **hip**"]],
     "note": "Uniaxial, biaxial, triaxial: one, two or three axes. Count them with your own wrist, elbow and shoulder."},
    {"stop": "six", "n": 25, "img": "chest", "name": "Acromioclavicular joint", "mark": {"x": 13, "y": 15}, "arrow": {"x": 10.5, "y": 29},
     "rows": [["Bones:", "The **acromion** of the scapula and the lateral end of the **clavicle**"], ["Type:", "A **plane** joint"], ["Movement:", "**Gliding**"]]},
    {"stop": "six", "n": 26, "img": "occipital", "name": "Atlanto-occipital joint", "mark": {"x": 40, "y": 62}, "arrow": {"x": 10.3, "y": 61},
     "more": [{"x": 78, "y": 8, "arrow": {"x": 85, "y": 31}}],
     "rows": [["Bones:", "The **occipital condyles** sit in the **superior articular facets of C1** (both 26s)"], ["Type:", "**Condyloid**: an oval bump in an oval hollow"],
              ["Movement:", "**Nodding yes**"]]},
    {"stop": "six", "n": 27, "img": "atlantoaxial", "name": "Atlantoaxial joint", "mark": {"x": 51, "y": 8}, "arrow": {"x": 51, "y": 40},
     "rows": [["Bones:", "The **dens** of C2 turns inside the ring of **C1**"], ["Type:", "**Pivot**"], ["Movement:", "**Rotation**: shaking the head no"]]},
    {"stop": "six", "kind": "notes", "img": "six", "name": "What limits range of motion",
     "rows": [["Bone shape:", "How well the articulating bones **fit**"],
              ["Ligament tension:", "Taut ligaments **restrict** movement and direct the bones"],
              ["Soft parts:", "One body surface **meeting another**"],
              ["Hormones:", "**Relaxin** loosens the pubic symphysis and pelvic ligaments"]]},
]

SHOULDER = [
    {"stop": "shoulder", "n": 28, "img": "chest", "name": "Glenohumeral (shoulder) joint", "arrow": {"x": 16.5, "y": 43}, "side": LF,
     "rows": [["Bones:", "The **head of the humerus** and the **glenoid cavity** of the scapula"], ["Type:", "**Ball-and-socket**"],
              ["Trade-off:", "The **most freely movable** joint in the body, and one of the **least stable**"]]},
    {"stop": "shoulder", "kind": "notes", "img": "chest", "name": "Why the shoulder moves so much, and what holds it",
     "rows": [["Why so mobile:", "A **loose** capsule and a **shallow** glenoid cavity under a large humeral head"],
              ["Glenoid labrum:", "A rim of **fibrocartilage** that slightly **deepens** the glenoid cavity"],
              ["Ligaments:", "**Coracohumeral**, three **glenohumeral**, and the **transverse humeral** (holds the long head of the biceps tendon). They add little strength."],
              ["Bursae:", "Four: **subscapular**, **subdeltoid**, **subacromial**, **subcoracoid**"],
              ["Most stability from:", "The **rotator cuff** muscles"],
              ["Rotator cuff (SITS):", "**S**upraspinatus, **I**nfraspinatus, **T**eres minor, **S**ubscapularis"]]},
]

KNEE = [
    {"stop": "knee", "n": 29, "img": "knee", "name": "Quadriceps tendon", "mark": {"x": 13.7, "y": 35.7},
     "rows": [["Connects:", "The **quadriceps** muscle to the **patella**"], ["Joint type:", "The knee is a **modified hinge**: the largest and most complex joint in the body"]]},
    {"stop": "knee", "n": 30, "img": "knee", "name": "Patellar ligament", "mark": {"x": 37.8, "y": 84.4},
     "rows": [["Connects:", "The **patella** to the **tibial tuberosity**"], ["Why a ligament:", "It runs from **bone to bone**"], ["Job:", "Strengthens the **front** of the joint"]]},
    {"stop": "knee", "n": 31, "img": "knee", "name": "Tibial (medial) collateral ligament", "mark": {"x": 40.3, "y": 27.6},
     "more": [{"x": 55.4, "y": 43.8}],
     "rows": [["Connects:", "The **femur** to the **tibia**, on the **medial** side (both 31s)"], ["Type:", "**Extracapsular**"], ["Stops:", "The knee from opening on the medial side"]]},
    {"stop": "knee", "n": 32, "img": "knee", "name": "Fibular (lateral) collateral ligament", "mark": {"x": 5.1, "y": 66.2},
     "more": [{"x": 95, "y": 67.2}],
     "rows": [["Connects:", "The **femur** to the head of the **fibula**, on the **lateral** side (both 32s)"], ["Type:", "**Extracapsular**"], ["Stops:", "The knee from opening on the lateral side"]]},
    {"stop": "knee", "n": 33, "img": "knee", "name": "Anterior cruciate ligament (ACL)", "mark": {"x": 81.4, "y": 17.3},
     "rows": [["Where:", "**Intracapsular**, crossing the PCL"], ["Stops:", "The tibia from sliding **forward**"], ["Injury:", "Torn in roughly **70 percent** of serious knee injuries"]]},
    {"stop": "knee", "n": 34, "img": "knee", "name": "Posterior cruciate ligament (PCL)", "mark": {"x": 68.7, "y": 21.4},
     "rows": [["Where:", "**Intracapsular**, crossing the ACL"], ["Stops:", "The tibia from sliding **backward**"], ["Matters most:", "On **stairs** and slopes"]],
     "note": "Cruciate means crossing. Anterior and posterior name where each one attaches to the tibia."},
    {"stop": "knee", "n": 35, "img": "knee", "name": "Medial meniscus", "mark": {"x": 43.8, "y": 69.8},
     "more": [{"x": 59.5, "y": 73.6}],
     "rows": [["Tissue:", "**Fibrocartilage** (both 35s)"], ["Shape:", "A wide **C**"], ["Injury:", "Part of the **unhappy triad**"]]},
    {"stop": "knee", "n": 36, "img": "knee", "name": "Lateral meniscus", "mark": {"x": 10, "y": 72.6},
     "more": [{"x": 89.6, "y": 31.1}],
     "rows": [["Tissue:", "**Fibrocartilage** (both 36s)"], ["Shape:", "More **circular**, closer to an **O**"], ["Joined to the other meniscus by:", "The **transverse ligament**"]]},
    {"stop": "knee", "kind": "notes", "img": "knee", "name": "Knee injuries",
     "rows": [["Three joints, one cavity:", "A **medial** and a **lateral tibiofemoral** joint, plus the **patellofemoral** joint"],
              ["Unhappy triad:", "A blow to the **lateral** side of a planted knee tears the **tibial collateral ligament**, the **medial meniscus** and the **ACL**"],
              ["ACL and women:", "Torn **three to six times** more often: narrower intercondylar space, wider pelvis and knee angle, hormones, less protective muscle strength"],
              ["Swollen knee:", "**Right away** = blood from torn vessels. **Later** = extra synovial fluid."],
              ["Dislocated knee:", "The tibia moves on the femur, most often **anteriorly**. It can damage the **popliteal artery**."],
              ["First aid, PRICE:", "**P**rotection, **R**est, **I**ce, **C**ompression, **E**levation"]]},
]

SICK = [
    {"stop": "sick", "n": 37, "img": "meniscus", "name": "Red-red zone", "mark": {"x": 12, "y": 7}, "arrow": {"x": 23.2, "y": 25},
     "rows": [["Where:", "The **outer third**, next to the joint capsule"], ["Blood supply:", "**Good**"], ["Healing:", "**Heals best**. Tears here are often repaired with stitches."]]},
    {"stop": "sick", "n": 38, "img": "meniscus", "name": "Red-white zone", "mark": {"x": 28, "y": 6}, "arrow": {"x": 27.5, "y": 29.8},
     "rows": [["Where:", "The **middle third**"], ["Blood supply:", "**Partial**"], ["Healing:", "**May heal**, especially in younger people"]]},
    {"stop": "sick", "n": 39, "img": "meniscus", "name": "White-white zone", "mark": {"x": 44, "y": 8}, "arrow": {"x": 30.4, "y": 36},
     "rows": [["Where:", "The **inner third**, toward the center of the knee"], ["Blood supply:", "**None**"], ["Healing:", "**Does not heal** on its own. The torn piece is often trimmed away."]],
     "note": "Red heals, white does not. Cartilage with no blood vessels has no way to bring in repair cells."},
    {"stop": "sick", "kind": "notes", "img": "meniscus", "name": "Bursitis: inflammation of a bursa",
     "rows": [["Usual cause:", "Repeated **pressure** or **overuse**. Less often infection or gout."],
              ["Subacromial:", "**Shoulder**, between the acromion and the rotator cuff. Overhead reaching and throwing."],
              ["Olecranon:", "Point of the **elbow**. Leaning on the elbow: **student's elbow**."],
              ["Prepatellar:", "Front of the **kneecap**. Kneeling: **housemaid's knee**."],
              ["Trochanteric:", "Side of the **hip**, over the greater trochanter. Pain lying on that side."]]},
    {"stop": "sick", "kind": "notes", "img": "meniscus", "name": "Three elbow problems",
     "rows": [["Lateral epicondylitis (tennis elbow):", "The **common extensor tendon** at the **lateral epicondyle**. Gripping and extending the wrist. Pain on the **outer** elbow."],
              ["Medial epicondylitis (golfer's elbow):", "The **common flexor tendon** at the **medial epicondyle**. Flexing the wrist and turning the palm down. Pain on the **inner** elbow."],
              ["Why it happens there:", "Wear in the **tendon** where a whole muscle group anchors to one small bump. Not inflammation of the bone."],
              ["Nursemaid's elbow:", "The **head of the radius** slips partly out of the **annular ligament** (a subluxation)"],
              ["Who and how:", "Children about **1 to 4** years old, pulled or swung by the hand. The child holds the arm still."]]},
    {"stop": "sick", "kind": "notes", "img": "meniscus", "name": "Arthritis and other disorders",
     "rows": [["Sprain:", "A stretched or torn **ligament**"],
              ["Osteoarthritis:", "**Wear** of the articular cartilage with age, in the **large weight-bearing** joints"],
              ["Rheumatoid arthritis:", "**Autoimmune**. Inflames the synovial membrane and destroys cartilage, usually **both sides**, small joints first."],
              ["Gouty arthritis:", "**Sodium urate crystals** in the joint, often the base of the **big toe**"],
              ["Double-jointed:", "Looser ligaments, more range of motion, **dislocates** more easily"]]},
]

STEPS_BODY = CLASSES + FIBCART + SYN + MOVE + SIX + SHOULDER + KNEE + SICK

OUTRO = [
    {"stop": "end", "kind": "outro", "img": "classes", "dumps": True, "name": "Check your brain dump sheets",
     "lead": "Compare each brain dump sheet with this packet. Add anything you missed in a second color.",
     "list": ["All 39 numbered boxes in your packet are filled in", "The lecture notes boxes are filled in",
              "Brain dump sheets 50 to 55 are drawn", "The questions at the end of the packet are answered"],
     "write": "Due Wednesday, February 17, before class. Bring your packet and brain dump sheets."},
    {"stop": "end", "kind": "check", "img": "classes", "name": "What each sheet should show",
     "lead": "Tick a line only if it is in your drawing **and** in the right place.",
     "checks": [
         ["Sheet 50: joint classification", [
             "Did you draw one **fibrous**, one **cartilaginous** and one **synovial** joint, and label what holds the bones in each?",
             "Did you sort them by movement: **synarthrosis**, **amphiarthrosis**, **diarthrosis**?"]],
         ["Sheet 51: fibrous and cartilaginous joints", [
             "Did you draw a **suture**, **syndesmosis**, **gomphosis**, **synchondrosis** and **symphysis**, with what lies between the bones in each?",
             "Is every **symphysis** in the **midline**, held by **fibrocartilage**?"]],
         ["Sheet 52: the synovial joint", [
             "Is the **articular cartilage** on the bone ends, with the **cavity** and **synovial fluid** between?",
             "Does your capsule have **two layers**: **fibrous** outside, **synovial** inside?",
             "Did you add a **ligament**, a **meniscus**, a **bursa** and a **tendon sheath**?"]],
         ["Sheet 53: movements", [
             "Did you draw each movement **before and after**, with an arrow?",
             "Did you group them: **gliding**, **angular**, **rotation**, **special**?"]],
         ["Sheet 54: six joint types", [
             "Do your six bone ends show the right **shapes**?",
             "Did you write the number of **axes** and one **body example** for each?"]],
         ["Sheet 55: shoulder and knee", [
             "Did you label the **glenoid cavity**, **labrum**, **head of the humerus** and the four **SITS** muscles?",
             "Did you label both **collateral** ligaments, both **cruciate** ligaments and both **menisci** at the knee?"]]],
     "note": "Have students trade sheets and check a partner's with this list."},
]

QUESTIONS = [
    ("Classifying joints", [
        ("A joint has no cavity and its bones are joined by a pad of fibrocartilage. Name its structural class, its functional class, and one example.", 2),
        ("Why is every synovial joint a diarthrosis?", 2),
        ("A suture in an adult skull has turned to solid bone. What is this joint called now?", 1)]),
    ("The synovial joint", [
        ("Articular cartilage has no blood vessels. What feeds it, and what else does that fluid do?", 3),
        ("Name the two layers of the articular capsule and the tissue in each.", 2),
        ("A bursa and a tendon sheath do the same job. What is the job, and how are they shaped differently?", 2)]),
    ("Movements and joint types", [
        ("You turn your palm to face forward. Name the movement, and name the opposite movement.", 1),
        ("The elbow moves on one axis and the shoulder on three. Name the joint type of each.", 2),
        ("Nodding yes and shaking the head no happen at two different joints. Name each joint and its type.", 2)]),
    ("Shoulder, knee and injuries", [
        ("The shoulder is the most movable joint and one of the least stable. Give two reasons, and name what gives it most of its stability.", 3),
        ("A soccer player takes a blow to the lateral side of a planted knee. Name the three structures in the unhappy triad.", 2),
        ("A meniscus tear in the inner third rarely heals, but one in the outer third often does. Explain why.", 2),
        ("A 3-year-old was swung by the hands and now will not use one arm. Which bone slipped, and out of what?", 2),
        ("Tennis elbow and golfer's elbow: which epicondyle and which tendon for each?", 2)]),
]

STEPS = INTRO + STEPS_BODY + OUTRO
