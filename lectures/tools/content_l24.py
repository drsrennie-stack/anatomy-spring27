# L24 lecture content: BIO 004 Human Anatomy, Spring 2027
# Nervous tissue (competencies 173 to 178). Lecture only, anatomy only.
# Sources: m5-nervous-tissue-notes.html (new build), BIO004-M5-Slides-NervousTissue.html,
# and the competency packet. Same format as L01: read the competency, teach it,
# two practice questions, why the right answer is right and why every wrong answer is wrong.

LESSON = {
    "code": "L24",
    "title": "Nervous Tissue",
    "date": "Wednesday, May 5, 2027",
    "exam": "Final Lecture Exam (Wednesday, May 26)",
}

C = []

# ---------------------------------------------------------------- 173
C.append(dict(
    n=173, name="Nervous system divisions",
    statement="Outline the organization of the nervous system into CNS and PNS and its somatic, autonomic, and enteric motor divisions.",
    teach=[
        (("points", "Two main divisions", [
            "Central nervous system (CNS)|the brain and the spinal cord",
            "Peripheral nervous system (PNS)|every neural structure outside the brain and spinal cord",
            "The PNS includes|nerves, ganglia and sensory receptors",
        ]), [
            "The nervous system has two main divisions.",
            "The central nervous system, or CNS, is the brain and the spinal cord. It sits inside the skull and the vertebral canal.",
            "The peripheral nervous system, or PNS, is everything neural outside the brain and the spinal cord.",
            "That includes the nerves, the ganglia, and the sensory receptors.",
            "There are twelve pairs of cranial nerves and thirty one pairs of spinal nerves.",
        ]),
        (("points", "The PNS runs in two directions", [
            "Sensory (afferent)|carries signals in, from receptors toward the CNS",
            "Motor (efferent)|carries commands out, from the CNS to muscles and glands",
        ]), [
            "Inside the PNS, signals travel in two directions.",
            "The sensory, or afferent, side carries signals in, from the receptors toward the CNS.",
            "The motor, or efferent, side carries commands out, from the CNS to the muscles and glands.",
            "A memory trick: afferent arrives, efferent exits.",
        ]),
        (("table", "The motor side splits by the target it controls", ["Division", "Controls", "Voluntary?"], [
            ["Somatic", "Skeletal muscle", "Yes"],
            ["Autonomic", "Smooth muscle, cardiac muscle, glands", "No"],
            ["Enteric", "The wall of the GI tract", "No"],
        ]), [
            "The motor side is split by the kind of target it controls.",
            "The somatic nervous system runs skeletal muscle. It is the voluntary division.",
            "The autonomic nervous system runs smooth muscle, cardiac muscle, and glands. It is involuntary.",
            "The autonomic system has two divisions. The sympathetic division is for fight or flight. The parasympathetic division is for rest and digest.",
            "The enteric nervous system is a network of about one hundred million neurons in the wall of the digestive tract. It can work on its own.",
            "Some textbooks count the enteric system as part of the autonomic system. For this course, list it as its own division.",
        ]),
    ],
    questions=[
        dict(dok=2,
             stem="A neuron's cell body sits in a ganglion beside the spinal cord, and its axon carries touch signals from the skin. Which division is this neuron part of?",
             opts=["The CNS, because it connects to the spinal cord",
                   "The PNS, sensory side",
                   "The PNS, somatic motor side",
                   "The PNS, autonomic motor side"],
             ans=1,
             why=["Connecting to the spinal cord does not make a structure part of the CNS. Ganglia sit outside the brain and cord, so this neuron is in the PNS.",
                  "Correct. A ganglion is outside the CNS, so the neuron is in the PNS. It carries touch signals from the skin toward the cord, which is the sensory, or afferent, direction.",
                  "Somatic motor neurons carry commands out to skeletal muscle. This neuron carries signals in from the skin.",
                  "Autonomic motor neurons carry commands out to smooth muscle, cardiac muscle, and glands. This neuron carries signals in."],
             tip="Answer two questions in order. First, where is it, inside the brain and cord or outside? Then, which way does the signal travel, in or out?"),
        dict(dok=3,
             stem="A patient has damage that stops signals to the glands and smooth muscle of the body, but the patient can still move the arms and legs normally. Which motor division is affected?",
             opts=["Somatic",
                   "Autonomic",
                   "Enteric only",
                   "The sensory division"],
             ans=1,
             why=["The somatic division runs skeletal muscle. The patient can still move the arms and legs, so the somatic division is working.",
                  "Correct. Glands and smooth muscle are the targets of the autonomic division.",
                  "The enteric division is limited to the wall of the digestive tract. This patient has problems with glands and smooth muscle throughout the body.",
                  "The sensory division carries signals in. The problem here is commands going out to glands and smooth muscle, which is motor."],
             tip="Name the target first: skeletal muscle, or smooth muscle, cardiac muscle, and glands. The target tells you the division."),
    ],
))

# ---------------------------------------------------------------- 174
C.append(dict(
    n=174, name="Neuron structure",
    statement="Identify the cell body, dendrites, axon, axon hillock, Nissl bodies, and axon terminals of a neuron and state the direction a signal travels through them.",
    teach=[
        (("points", "The neuron", [
            "Neuron|the excitable cell that receives, carries and passes on nerve impulses",
            "Cannot divide|mature neurons do not undergo mitosis",
            "Three basic parts|dendrites, a cell body, and an axon",
        ]), [
            "The neuron is the signaling cell of the nervous system.",
            "It is excitable, which means it can carry an impulse. Mature neurons cannot divide.",
            "Every neuron has three basic parts: dendrites, a cell body, and an axon.",
        ]),
        (("points", "The receiving end", [
            "Dendrites|short, branched processes that receive incoming signals",
            "Cell body|also called the soma or perikaryon; holds the nucleus; the metabolic center",
            "Nissl bodies|clusters of rough ER and ribosomes in the cell body; make proteins",
        ]), [
            "The dendrites are the short, branched processes. They receive incoming signals and carry them toward the cell body.",
            "The cell body is also called the soma or the perikaryon. It holds the nucleus and is the metabolic center of the neuron.",
            "In the cell body you will see dark patches called Nissl bodies. These are clusters of rough E R and ribosomes, and they make the neuron's proteins.",
            "Nissl bodies are found in the cell body and the dendrites, but not in the axon hillock or the axon.",
        ]),
        (("points", "The sending end", [
            "Axon hillock|the cone-shaped region where the cell body joins the axon",
            "Axon|the single long process that carries the impulse away from the cell body",
            "Axon terminals|fine branches at the end of the axon that contact the next cell",
        ]), [
            "The axon hillock is the cone shaped region where the cell body narrows into the axon. It has no Nissl bodies, so it looks paler.",
            "The axon is the single long process that carries the impulse away from the cell body.",
            "At its far end, the axon splits into fine branches called axon terminals. These contact the next cell.",
        ]),
        (("points", "The direction a signal travels", [
            "1|dendrites",
            "2|cell body",
            "3|axon hillock",
            "4|axon",
            "5|axon terminals",
        ]), [
            "Now put it in order. A signal travels in one direction through a neuron.",
            "Dendrites, then the cell body, then the axon hillock, then the axon, then the axon terminals.",
            "Dendrites bring signals in. The axon sends them out.",
        ]),
    ],
    questions=[
        dict(dok=2,
             stem="On a slide of a multipolar neuron, a student sees a pale, cone-shaped region with no dark patches, where the cell body narrows into one long process. What is this region, and what comes next along the signal's path?",
             opts=["The axon hillock; next is the axon",
                   "A dendrite; next is the cell body",
                   "The axon hillock; next is the cell body",
                   "An axon terminal; next is the synapse"],
             ans=0,
             why=["Correct. The axon hillock is the cone where the cell body joins the axon. It is pale because it has no Nissl bodies. The signal moves from the hillock into the axon.",
                  "Dendrites are short and branched, not cone shaped, and they contain Nissl bodies. There are many dendrites, but only one region narrows into a single long process.",
                  "The region is named correctly, but the direction is backward. The signal moves from the cell body to the hillock, then into the axon.",
                  "Axon terminals are the fine branches at the far end of the axon, not a cone next to the cell body."],
             tip="On a structure question that also asks about direction, check both halves. A choice can name the right part and still give the wrong direction."),
        dict(dok=3,
             stem="A toxin blocks protein synthesis in a neuron. Which structure is the toxin most directly acting on, and where in the neuron is it found?",
             opts=["Nissl bodies, in the cell body",
                   "Nissl bodies, in the axon",
                   "The axon hillock, between the cell body and the axon",
                   "Axon terminals, at the end of the axon"],
             ans=0,
             why=["Correct. Nissl bodies are clusters of rough E R and ribosomes, the protein-making machinery. They are in the cell body and the dendrites.",
                  "Nissl bodies are the right structure, but they are absent from the axon. That is why the axon depends on the cell body for its proteins.",
                  "The axon hillock is where the cell body joins the axon. It lacks Nissl bodies, so it is not where proteins are made.",
                  "Axon terminals pass the signal to the next cell. They do not make the neuron's proteins."],
             tip="Link the job to the structure. Making protein means ribosomes and rough E R. In a neuron, those are the Nissl bodies."),
    ],
))

# ---------------------------------------------------------------- 175
C.append(dict(
    n=175, name="Synapse structures",
    statement="Identify the components of a chemical synapse including synaptic end bulbs, synaptic vesicles, and synaptic cleft, and name the three synapse types by the site they contact.",
    teach=[
        (("points", "The synapse", [
            "Synapse|the junction where a neuron passes its signal to another cell",
            "Targets|another neuron, a muscle cell, or a gland",
            "Chemical synapse|no direct contact; the signal crosses as neurotransmitter",
        ]), [
            "A synapse is the junction where a neuron passes its signal to another cell.",
            "The next cell can be another neuron, a muscle cell, or a gland.",
            "At a chemical synapse, the two cells do not touch. The signal crosses the gap as a chemical message.",
        ]),
        (("points", "The parts of a chemical synapse", [
            "Synaptic end bulb|the swelling at the tip of an axon terminal",
            "Synaptic vesicles|tiny sacs inside the end bulb that store neurotransmitter",
            "Synaptic cleft|the narrow gap between the two cells",
            "Neurotransmitter|the chemical messenger that crosses the cleft",
        ]), [
            "Follow the signal. Each axon terminal ends in a swelling called a synaptic end bulb.",
            "Inside the end bulb are tiny sacs called synaptic vesicles. They store the neurotransmitter.",
            "When the signal arrives, the vesicles release neurotransmitter into the synaptic cleft, the narrow gap between the two cells.",
            "The neurotransmitter crosses the cleft and reaches the next cell.",
        ]),
        (("table", "Three synapse types, named by where the axon ends", ["Type", "The axon ends on"], [
            ["Axodendritic", "A dendrite"],
            ["Axosomatic", "A cell body (soma)"],
            ["Axoaxonic", "Another axon"],
        ]), [
            "Synapses between neurons are named for where the axon ends.",
            "The first part of each name is always axo, for the axon that sends the signal. The second part names the target.",
            "Axodendritic means the axon ends on a dendrite. This is the most common type.",
            "Axosomatic means the axon ends on a cell body, the soma.",
            "Axoaxonic means the axon ends on another axon.",
        ]),
    ],
    questions=[
        dict(dok=2,
             stem="In an electron micrograph, an axon terminal ends directly on the cell body of a second neuron. Small round sacs are packed inside the swollen tip of the terminal. What is the synapse type, and what are the sacs?",
             opts=["Axosomatic; synaptic vesicles",
                   "Axodendritic; synaptic vesicles",
                   "Axosomatic; Nissl bodies",
                   "Axoaxonic; synaptic end bulbs"],
             ans=0,
             why=["Correct. An axon ending on a cell body is axosomatic, because soma means cell body. The small sacs in the swollen tip are synaptic vesicles, which store neurotransmitter.",
                  "The sacs are named correctly, but the axon ends on a cell body, not a dendrite.",
                  "The type is right, but Nissl bodies are rough E R in the cell body. They are not found in axon terminals.",
                  "Axoaxonic means the axon ends on another axon. Also, the end bulb is the swollen tip itself, not the sacs inside it."],
             tip="Break the name apart. Axo means the sending axon. The second part, dendritic, somatic, or axonic, is the target."),
        dict(dok=3,
             stem="A drug stops synaptic vesicles from releasing their contents. Which step at a chemical synapse fails first?",
             opts=["The signal cannot reach the synaptic end bulb.",
                   "Neurotransmitter cannot enter the synaptic cleft.",
                   "The synaptic cleft closes so the two cells touch.",
                   "The dendrites of the first neuron cannot receive signals."],
             ans=1,
             why=["The signal still travels down the axon to the end bulb. The problem starts inside the end bulb.",
                  "Correct. The vesicles store neurotransmitter and release it into the cleft. If they cannot release it, no neurotransmitter enters the cleft, so the signal cannot cross.",
                  "The cleft is a fixed gap. It does not close. At a chemical synapse, the cells never touch.",
                  "The first neuron's dendrites are at the opposite end of the cell. Vesicle release happens at the axon terminal."],
             tip="Put the parts in order, end bulb, then vesicles, then cleft, then the next cell. Then find the first step that depends on the broken part."),
    ],
))

# ---------------------------------------------------------------- 176
C.append(dict(
    n=176, name="Neuron classification",
    statement="Classify neurons structurally as multipolar, bipolar, or unipolar and functionally as sensory, motor, or interneuron with an example of each.",
    teach=[
        (("table", "By structure: count the processes on the cell body", ["Type", "Processes", "Example"], [
            ["Multipolar", "Many dendrites and one axon", "Motor neurons; most neurons in the brain and cord"],
            ["Bipolar", "One dendrite and one axon", "The retina, the inner ear, the olfactory area"],
            ["Unipolar", "One process that splits in two", "Most sensory neurons"],
        ]), [
            "Neurons are classified two ways. The first is by structure, and you classify by counting the processes that leave the cell body.",
            "A multipolar neuron has many dendrites and one axon. It is the most common type. Motor neurons are multipolar.",
            "A bipolar neuron has one dendrite and one axon, on opposite sides of the cell body. It is rare. Bipolar neurons are found in the retina, the inner ear, and the olfactory area.",
            "A unipolar neuron has a single process that leaves the cell body and then splits into two branches. Most sensory neurons are unipolar, and their cell bodies sit in the dorsal root ganglia.",
        ]),
        (("table", "By function: which way the signal goes", ["Type", "Direction", "Usual shape"], [
            ["Sensory (afferent)", "Toward the CNS", "Unipolar"],
            ["Motor (efferent)", "Away from the CNS", "Multipolar"],
            ["Interneuron", "Within the CNS, between sensory and motor", "Multipolar"],
        ]), [
            "The second way is by function, which means the direction the signal travels.",
            "Sensory, or afferent, neurons carry signals toward the CNS. Most are unipolar.",
            "Motor, or efferent, neurons carry commands away from the CNS to muscles and glands. They are multipolar.",
            "Interneurons, also called association neurons, connect other neurons inside the CNS. They are multipolar, and they are by far the most numerous type.",
        ]),
        (("points", "Two named multipolar neurons", [
            "Purkinje cells|in the cerebellum",
            "Pyramidal cells|in the cerebral cortex",
        ]), [
            "Two multipolar neurons have their own names. Purkinje cells are in the cerebellum, and pyramidal cells are in the cerebral cortex.",
            "Remember, every neuron gets two labels, one for its shape and one for its job.",
        ]),
    ],
    questions=[
        dict(dok=2,
             stem="A neuron has a single process leaving its cell body, which then splits into one branch running to the skin and one branch running into the spinal cord. How is it classified?",
             opts=["Unipolar and sensory",
                   "Bipolar and sensory",
                   "Multipolar and motor",
                   "Unipolar and interneuron"],
             ans=0,
             why=["Correct. One process that leaves the cell body and splits is unipolar. It carries signals from the skin into the cord, which makes it sensory.",
                  "A bipolar neuron has two separate processes leaving opposite sides of the cell body. This neuron has only one process leaving the cell body.",
                  "A multipolar neuron has many processes. A motor neuron carries commands out to muscle, not signals in from the skin.",
                  "The shape is right, but interneurons stay inside the CNS. This neuron reaches out to the skin."],
             tip="Count the processes at the cell body, not the branches farther out. A unipolar neuron splits, but only after it leaves the cell body."),
        dict(dok=3,
             stem="A neuron lies entirely within the spinal cord. It receives signals from a sensory neuron and passes them to a motor neuron. Which classification pair is most likely correct?",
             opts=["Multipolar interneuron",
                   "Unipolar sensory neuron",
                   "Bipolar interneuron",
                   "Multipolar motor neuron"],
             ans=0,
             why=["Correct. A neuron that stays inside the CNS and links a sensory neuron to a motor neuron is an interneuron. Interneurons are multipolar.",
                  "Sensory neurons carry signals into the CNS from receptors. This neuron receives signals from another neuron and stays entirely inside the cord.",
                  "The job is right, but interneurons are multipolar. Bipolar neurons are limited to special sense organs such as the retina.",
                  "The shape is right, but a motor neuron's axon leaves the CNS to reach a muscle or gland. This neuron stays inside the cord."],
             tip="Use location and connections to find the job. Then remember the usual shape for that job: sensory is unipolar, motor and interneurons are multipolar."),
    ],
))

# ---------------------------------------------------------------- 177
C.append(dict(
    n=177, name="Neuroglia identification",
    statement="Name the four CNS glia and two PNS glia and describe the support role each one performs.",
    teach=[
        (("points", "Neuroglia", [
            "Neuroglia|the support cells of nervous tissue, also called glial cells",
            "Smaller and more numerous|than neurons; about half the volume of the CNS",
            "Can divide|unlike neurons, glia keep the ability to divide",
        ]), [
            "Neuroglia, or glial cells, are the support cells of nervous tissue.",
            "They are smaller than neurons and far more numerous. They make up about half the volume of the CNS.",
            "Unlike neurons, glia can still divide. That is why most brain tumors come from glia, not neurons. A glioma is a tumor of glial cells.",
        ]),
        (("table", "Four glia in the CNS", ["Glial cell", "Role"], [
            ["Astrocytes", "Star-shaped; support neurons, help form the blood-brain barrier, control the chemical environment"],
            ["Oligodendrocytes", "Form the myelin sheaths in the CNS"],
            ["Microglia", "Small phagocytes that remove debris and microbes"],
            ["Ependymal cells", "Line the ventricles and central canal; help make and circulate CSF"],
        ]), [
            "There are four kinds of glia in the CNS.",
            "Astrocytes are star shaped, and they are the most numerous. They support neurons, their end feet help form the blood brain barrier, and they control the chemical environment around the neurons.",
            "Oligodendrocytes form the myelin sheaths in the CNS.",
            "Microglia are small phagocytes. They clean up debris and microbes.",
            "Ependymal cells line the ventricles of the brain and the central canal of the spinal cord. They help make and circulate the cerebrospinal fluid.",
        ]),
        (("table", "Two glia in the PNS", ["Glial cell", "Role"], [
            ["Schwann cells", "Form the myelin sheath around PNS axons; help axons regenerate"],
            ["Satellite cells", "Surround and support neuron cell bodies in ganglia"],
        ]), [
            "There are two kinds of glia in the PNS.",
            "Schwann cells form the myelin sheath around PNS axons, and they help damaged axons regrow.",
            "Satellite cells surround the neuron cell bodies inside the ganglia and support them.",
            "A trick for the PNS pair: S and S, Schwann and satellite.",
        ]),
    ],
    questions=[
        dict(dok=2,
             stem="Tissue from a ventricle of the brain shows a single layer of cells lining the cavity and facing the cerebrospinal fluid. Which glial cell is this?",
             opts=["Ependymal cells",
                   "Astrocytes",
                   "Microglia",
                   "Satellite cells"],
             ans=0,
             why=["Correct. Ependymal cells line the ventricles and the central canal, and they help make and circulate cerebrospinal fluid.",
                  "Astrocytes are star shaped cells among the neurons and blood vessels. They do not form the lining of the ventricles.",
                  "Microglia are scattered phagocytes that clean up debris. They do not line cavities.",
                  "Satellite cells are PNS glia found in ganglia. A ventricle is in the brain, which is the CNS."],
             tip="Location first. Ventricle means brain, which means CNS, so the PNS choices are out right away. Then match the job: lining a fluid-filled space."),
        dict(dok=3,
             stem="An infection in the brain leaves dead cells and debris. A day later, many small cells are seen engulfing the debris. Which glial cell is doing this, and could the same cell type be found in a dorsal root ganglion?",
             opts=["Microglia; no, they are CNS glia",
                   "Microglia; yes, they are found throughout the nervous system",
                   "Satellite cells; yes, they live in ganglia",
                   "Astrocytes; no, they are CNS glia"],
             ans=0,
             why=["Correct. Microglia are the phagocytes of the CNS. They engulf debris and microbes. They belong to the CNS, so they are not the support cells of a dorsal root ganglion, which is in the PNS.",
                  "The cell is right, but microglia are CNS glia. Ganglia are in the PNS, and their support cells are satellite cells.",
                  "Satellite cells do live in ganglia, but they support neuron cell bodies. They are not the phagocytes cleaning up debris in the brain.",
                  "Astrocytes are CNS glia, but their job is support, the blood brain barrier, and chemical balance. The cell engulfing debris is the microglia."],
             tip="Two-part questions need two checks. Find the cell from its job, then check whether that cell belongs in the CNS or the PNS."),
    ],
))

# ---------------------------------------------------------------- 178
C.append(dict(
    n=178, name="Myelination and regeneration",
    statement="Describe the myelin sheath, nodes of Ranvier, and neurolemma and contrast PNS and CNS myelination by the glial cell involved and by regeneration potential.",
    teach=[
        (("points", "The myelin sheath", [
            "Myelin sheath|many layers of glial cell membrane, rich in lipid, wrapped around an axon",
            "Job|insulates the axon and speeds up the impulse",
            "Nodes of Ranvier|the short gaps between myelin segments",
            "Saltatory conduction|the impulse jumps from node to node",
        ]), [
            "Myelin is a fatty wrapping around an axon. It is made of many layers of glial cell membrane, rich in lipid.",
            "Myelin insulates the axon and makes the impulse travel much faster.",
            "The myelin comes in segments. The short gaps between the segments are the nodes of Ranvier.",
            "The impulse jumps from one node to the next. This is called saltatory conduction, from the Latin word for jump.",
            "Myelin is also why white matter looks white.",
        ]),
        (("table", "PNS and CNS myelination compared", ["Feature", "PNS", "CNS"], [
            ["Glial cell", "Schwann cell", "Oligodendrocyte"],
            ["Axons per cell", "One segment of one axon", "Segments of up to about 15 axons"],
            ["Neurolemma", "Present", "Absent"],
            ["Regeneration", "Possible", "Very limited"],
        ]), [
            "The cell that makes the myelin is different in the PNS and the CNS.",
            "In the PNS, a Schwann cell wraps one segment of one axon.",
            "In the CNS, one oligodendrocyte sends out several arms and wraps segments of many axons, up to about fifteen.",
            "Here is the key difference. A Schwann cell leaves its nucleus and cytoplasm on the outside of the wrap. This outer layer is the neurolemma.",
            "Oligodendrocytes do not form a neurolemma.",
        ]),
        (("points", "Why the neurolemma matters", [
            "PNS|the neurolemma forms a tube that guides the regrowing axon",
            "CNS|no neurolemma, so a cut axon usually does not regrow",
            "Clinical link|a cut nerve in the arm can regrow; a cut tract in the cord usually cannot",
        ]), [
            "The neurolemma decides whether a damaged axon can regrow.",
            "In the PNS, the neurolemma forms a tube that guides the axon as it regrows.",
            "In the CNS there is no neurolemma, so a cut axon usually does not regrow.",
            "That is why a cut nerve in the arm can recover, but a spinal cord injury is usually permanent.",
            "In multiple sclerosis, the immune system destroys myelin in the CNS, so signals slow down or fail.",
        ]),
    ],
    questions=[
        dict(dok=2,
             stem="A cross section shows one glial cell wrapped around a single axon, with the glial cell's nucleus sitting in a thin outer layer of cytoplasm. Which statement is correct?",
             opts=["This is a Schwann cell in the PNS, and the outer layer is the neurolemma.",
                   "This is an oligodendrocyte in the CNS, and the outer layer is the neurolemma.",
                   "This is a Schwann cell in the PNS, and the outer layer is a node of Ranvier.",
                   "This is an astrocyte, and the outer layer is the myelin sheath."],
             ans=0,
             why=["Correct. One glial cell wrapping one axon is a Schwann cell, so this is the PNS. Its nucleus and cytoplasm pushed to the outside form the neurolemma.",
                  "Oligodendrocytes wrap many axons, and they do not form a neurolemma.",
                  "The cell is right, but a node of Ranvier is a gap between myelin segments along the length of the axon. It is not a layer around the axon.",
                  "Astrocytes do not form myelin. The myelin sheath is the inner layers of membrane, not the outer layer with the nucleus."],
             tip="Two clues give the answer away: one cell for one axon, and a nucleus on the outside. Both point to a Schwann cell."),
        dict(dok=3,
             stem="Patient A has a cut nerve in the forearm. Patient B has a cut tract in the spinal cord. Which patient is more likely to regain function, and why?",
             opts=["Patient A, because Schwann cells form a neurolemma that guides the axon as it regrows",
                   "Patient B, because oligodendrocytes myelinate many axons at once",
                   "Patient A, because PNS neurons can divide to replace the damaged cells",
                   "Neither, because myelinated axons cannot regrow anywhere in the body"],
             ans=0,
             why=["Correct. The forearm nerve is in the PNS. Its Schwann cells leave a neurolemma that forms a guide tube for the regrowing axon.",
                  "Wrapping many axons does not help regrowth. CNS axons have no neurolemma, so regrowth is very limited.",
                  "The patient is right, but the reason is wrong. Mature neurons do not divide. Recovery comes from the axon regrowing, not from new neurons.",
                  "PNS axons can regrow when the cell body survives and the neurolemma is in place. Myelin itself does not prevent regrowth."],
             tip="When a choice is half right, check the reason. On this exam, the reason counts as much as the answer."),
    ],
))

# Balance the answer key (3 each of A to D): move each correct option to its target slot.
_TARGET = {173: (1, 2), 174: (2, 3), 175: (0, 1), 176: (3, 0), 177: (2, 1), 178: (3, 0)}
for _c in C:
    for _q, _t in zip(_c["questions"], _TARGET[_c["n"]]):
        a = _q["ans"]
        if a != _t:
            for k in ("opts", "why"):
                _q[k][a], _q[k][_t] = _q[k][_t], _q[k][a]
            _q["ans"] = _t
