"""Spring 2027 additions to the Unit 1 notes pages, Dec 1, 2026.
Dr. Rennie asked for the topics the Unit 1 answer key needed but the notes did not cover:
mediastinum compartments, peritoneal folds and intraperitoneal organs, germ layers, body
membranes, the neuron and neuroglia, dermis tissue types and lamellated corpuscles, how each
skin gland secretes plus the mammary gland, fibrocartilage without a perichondrium, and
osteoporosis. (Keratinocyte travel time was left out on purpose.)

Copies the four Fall notes pages from new-build-bio4-solano into this repo and inserts the
additions. The Fall pages are not touched. Run from the repo root:
    python3 tools/notes_additions_u1.py
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FALL = ROOT.parent / 'new-build-bio4-solano'

ADD = {
'm1-cavities-notes.html': [
 # after the mediastinum contents line
 ('<p><span class="term">Contents:</span> heart, trachea, esophagus, major blood vessels, thymus.</p>',
  '''<h3>The four compartments of the mediastinum</h3>
<p>A horizontal line from the sternal angle back to the disc between the fourth and fifth thoracic vertebrae splits the mediastinum into a <span class="term">superior mediastinum</span> above and an <span class="term">inferior mediastinum</span> below. The heart and its pericardium divide the inferior mediastinum into three parts, which gives four compartments in all.</p>
<div class="tw">
<table>
  <caption>The four compartments of the mediastinum</caption>
  <thead><tr><th scope="col">Compartment</th><th scope="col">Where it sits</th><th scope="col">Major contents</th></tr></thead>
  <tbody>
    <tr><th scope="row">Superior</th><td>Above the sternal angle line</td><td>Thymus, the arch of the aorta and its branches, the superior vena cava, the trachea, the esophagus</td></tr>
    <tr><th scope="row">Anterior</th><td>Between the sternum and the pericardium</td><td>Fat, lymph nodes, and the lower part of the thymus in children</td></tr>
    <tr><th scope="row">Middle</th><td>The center of the inferior mediastinum</td><td>The heart in its pericardium and the roots of the great vessels</td></tr>
    <tr><th scope="row">Posterior</th><td>Between the pericardium and the vertebral column</td><td>The esophagus, the descending (thoracic) aorta, the thoracic duct, the azygos vein</td></tr>
  </tbody>
</table>
</div>'''),
 # after the SAD PUCKER memory box
 ('<h2 id="abdominal-quadrants-and-regions">',
  '''<h3>Intraperitoneal organs</h3>
<p>Organs that hang inside the peritoneal cavity, wrapped in visceral peritoneum, include the stomach, the liver, the spleen, most of the small intestine (the jejunum and ileum), and the transverse and sigmoid colon.</p>
<h3>The peritoneal folds</h3>
<p>Double folds of peritoneum hold the intraperitoneal organs in place and carry their blood vessels and nerves.</p>
<ul>
  <li><span class="term">Mesentery</span>, the fan-shaped fold that attaches the jejunum and ileum to the posterior abdominal wall.</li>
  <li><span class="term">Greater omentum</span>, hangs from the greater curvature of the stomach and drapes over the intestines like an apron.</li>
  <li><span class="term">Lesser omentum</span>, connects the lesser curvature of the stomach and the first part of the duodenum to the liver.</li>
  <li><span class="term">Mesocolon</span>, the fold that attaches the colon to the posterior abdominal wall. The transverse and sigmoid colon each have one.</li>
</ul>

<h2 id="abdominal-quadrants-and-regions">'''),
 # under the nine regions table
 ('Regions are the more precise anatomical version, the one used when the location has to be described exactly.</p>',
  'Regions are the more precise anatomical version, the one used when the location has to be described exactly. The kidneys sit behind the peritoneum on the posterior wall, mostly in the right and left lumbar regions.</p>'),
],
'm1-tissues-notes.html': [
 ('<h2 id="biopsy">',
  '''<h2 id="embryonic-germ-layers">Embryonic Germ Layers</h2>
<p>Early in development the embryo forms three layers of cells, the <span class="term">primary germ layers</span>. Every tissue in the body comes from one of them.</p>
<div class="tw">
<table>
  <caption>The three germ layers and what each becomes</caption>
  <thead><tr><th scope="col">Germ layer</th><th scope="col">Position</th><th scope="col">What it becomes</th></tr></thead>
  <tbody>
    <tr><th scope="row">Ectoderm</th><td>Outer layer</td><td>The epidermis and its hair, nails, and skin glands. All nervous tissue: the brain, spinal cord, and nerves</td></tr>
    <tr><th scope="row">Mesoderm</th><td>Middle layer</td><td>All connective tissues, including cartilage, bone, and blood. All three muscle tissues. The dermis. The lining of the blood vessels and the serous membranes</td></tr>
    <tr><th scope="row">Endoderm</th><td>Inner layer</td><td>The epithelial lining of the digestive and respiratory tracts and of the urinary bladder, and the glands that grow from the gut, such as the liver and pancreas</td></tr>
  </tbody>
</table>
</div>
<div class="memory">
  <p><span class="ml">Key point</span>Epithelium is the one tissue that comes from all three layers: the epidermis from ectoderm, the lining of the vessels from mesoderm, and the lining of the gut from endoderm.</p>
</div>

<h2 id="biopsy">'''),
 ('<h2 id="muscle-tissue">',
  '''<h2 id="nervous-tissue">Nervous Tissue</h2>
<p>Nervous tissue has two kinds of cells. <span class="term">Neurons</span> carry electrical signals. <span class="term">Neuroglia</span>, also called glial cells, support them.</p>
<ul>
  <li><span class="term">Cell body</span>, holds the nucleus with its prominent nucleolus.</li>
  <li><span class="term">Dendrites</span>, short branching processes that carry signals toward the cell body.</li>
  <li><span class="term">Axon hillock</span>, the cone-shaped region where the axon leaves the cell body.</li>
  <li><span class="term">Axon</span>, the single long process that carries signals away from the cell body. An axon can be up to about a meter long.</li>
  <li><span class="term">Axon terminals</span>, the branched endings that pass the signal to the next cell.</li>
</ul>
<p>A <span class="term">multipolar neuron</span> has one axon and many dendrites, which is the type you see on the slide. <span class="term">Neuroglia</span> are much smaller and far more numerous than neurons. They support, protect, and nourish neurons and do not carry signals. On a slide, the neuron is the large cell with long processes and a visible nucleolus, and the glia are the many small dark nuclei around it.</p>

<h2 id="muscle-tissue">'''),
 ('<div class="clin">\n  <p class="cl">Tissue structure predicts how it heals and how it fails</p>',
  '''<h2 id="body-membranes">Body Membranes</h2>
<p>A body membrane is a sheet of tissue that covers a surface or lines a cavity. Three are <span class="term">epithelial membranes</span>, an epithelium on top of connective tissue. The fourth has no epithelium at all.</p>
<div class="tw">
<table>
  <caption>The four body membranes</caption>
  <thead><tr><th scope="col">Membrane</th><th scope="col">Made of</th><th scope="col">Where it is found</th></tr></thead>
  <tbody>
    <tr><th scope="row">Cutaneous</th><td>Keratinized stratified squamous epithelium over dense irregular connective tissue</td><td>The skin, a dry membrane exposed to air</td></tr>
    <tr><th scope="row">Mucous</th><td>An epithelium over areolar connective tissue (the lamina propria). Many secrete mucus</td><td>Lines the cavities that open to the outside: the digestive, respiratory, urinary, and reproductive tracts</td></tr>
    <tr><th scope="row">Serous</th><td>Simple squamous epithelium over a thin layer of areolar connective tissue. Secretes serous fluid</td><td>Lines the closed ventral cavities and covers their organs: the pleura, pericardium, and peritoneum</td></tr>
    <tr><th scope="row">Synovial</th><td>Connective tissue only, no epithelium. Secretes synovial fluid</td><td>Lines the cavities of freely movable joints, such as the knee</td></tr>
  </tbody>
</table>
</div>

<div class="clin">
  <p class="cl">Tissue structure predicts how it heals and how it fails</p>'''),
],
'm1-integumentary-notes.html': [
 ('<h3>Epidermal ridges, the fingerprints</h3>',
  '''<p><span class="term">Tissue types.</span> The papillary region is areolar connective tissue. The reticular region is dense irregular connective tissue. <span class="term">Lamellated corpuscles</span>, which sense deep pressure and vibration, sit at the deep edge of the dermis and in the subcutaneous layer.</p>

<h3>Epidermal ridges, the fingerprints</h3>'''),
 ('''    <tr><th scope="row">Ceruminous</th><td>External auditory canal</td><td>Subcutaneous layer</td><td>Surface of the external auditory canal, or into ducts of sebaceous glands</td><td>Cerumen, a waxy material</td><td>Soon after birth</td></tr>
  </tbody>
</table>
</div>''',
  '''    <tr><th scope="row">Ceruminous</th><td>External auditory canal</td><td>Subcutaneous layer</td><td>Surface of the external auditory canal, or into ducts of sebaceous glands</td><td>Cerumen, a waxy material</td><td>Soon after birth</td></tr>
    <tr><th scope="row">Mammary</th><td>The breasts</td><td>Subcutaneous layer of the breast</td><td>The nipple, through the lactiferous ducts</td><td>Milk</td><td>Develop at puberty; produce milk after childbirth</td></tr>
  </tbody>
</table>
</div>
<p><span class="term">Modified sweat glands.</span> Ceruminous glands and mammary glands are both modified apocrine sweat glands.</p>
<p><span class="term">How each gland releases its product.</span> Sebaceous glands are holocrine: the whole cell fills with sebum and ruptures. Eccrine sweat glands are merocrine: sweat leaves by exocytosis and the cell is unharmed. Mammary glands are apocrine for the fat in milk, which leaves with a small pinched-off piece of the cell. Apocrine sweat glands were named for that same pinching off, but most current textbooks describe their release as merocrine.</p>'''),
],
'm2-bone-notes.html': [
 ('<h3>How cartilage grows</h3>',
  '''<p><span class="term">Perichondrium.</span> Hyaline and elastic cartilage are wrapped in a perichondrium. Fibrocartilage has none, and neither does the articular cartilage on the ends of bones.</p>

<h3>How cartilage grows</h3>'''),
 ('<div class="clin">\n  <p class="cl">Bone structure shows up in every X-ray</p>',
  '''<h3>Osteoporosis</h3>
<p>When osteoclasts remove bone faster than osteoblasts replace it, year after year, bone mass falls and the bone becomes porous and weak. This is <span class="term">osteoporosis</span>. Fractures of the hip, the vertebrae, and the wrist become common, sometimes from a minor fall.</p>

<div class="clin">
  <p class="cl">Bone structure shows up in every X-ray</p>'''),
],
}

NAV = {
 'm1-cavities-notes.html': [],
 'm1-tissues-notes.html': [('<li><a href="#biopsy">', '<li><a href="#embryonic-germ-layers">Embryonic Germ Layers</a></li>\n      '),
                           ('<li><a href="#muscle-tissue">', '<li><a href="#nervous-tissue">Nervous Tissue</a></li>\n      ')],
 'm1-integumentary-notes.html': [],
 'm2-bone-notes.html': [],
}

def main():
    for f, edits in ADD.items():
        s = (FALL / f).read_text(encoding='utf-8')
        for old, new in edits:
            if s.count(old) != 1: sys.exit(f'{f}: anchor found {s.count(old)} times: {old[:60]}')
            s = s.replace(old, new, 1)
        for old, add in NAV.get(f, []):
            if s.count(old) != 1: sys.exit(f'{f}: nav anchor found {s.count(old)} times')
            s = s.replace(old, add + old, 1)
        if f == 'm1-tissues-notes.html':
            s = s.replace('<li><a href="#muscle-tissue">Muscle Tissue</a></li>', '<li><a href="#muscle-tissue">Muscle Tissue</a></li>\n      <li><a href="#body-membranes">Body Membranes</a></li>', 1)
        if f == 'm1-integumentary-notes.html':
            s = s.replace('<caption>The four glands compared</caption>', '<caption>The five glands compared</caption>', 1)
        (ROOT / f).write_text(s, encoding='utf-8')
        print('wrote', f)

if __name__ == '__main__':
    main()
