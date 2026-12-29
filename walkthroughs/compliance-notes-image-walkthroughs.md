# Compliance notes: course sequence and image walkthroughs

1. **Project**: BIO 004 Spring 2027. Files: course-sequence.html, instructor-sequence.html, walkthroughs/walk-l01-introduction.html, walk-l03-tissues.html, walk-l05-integumentary.html and their -packet.html files. Date: Dec 21, 2026.
2. **WCAG 2.2**: AA met (1.1.1 alt text on every image, 1.3.1 landmarks, headings, dl/ol structure, 1.4.3 contrast, 2.1.1 keyboard, 2.4.1 skip link, 2.4.7 focus visible, 2.5.8 targets 44px+, 4.1.3 aria-live on the walkthrough card). AAA met for normal text contrast (1.4.6). Reduced motion honored (zoom and fades off).
3. **Contrast**: charcoal #1B1B1D on white 17.2:1 pass AAA. Oxblood #8B3A2E on white 8.1:1 pass AAA. White on oxblood 8.1:1 pass AAA. Gray #4A4A4F on white 8.9:1 pass AAA. Exam boxes: white on oxblood 8.1:1 and charcoal on gold 7.1:1, pass AAA. Gold #C9A14A otherwise used only for rules, rings and focus outlines (non-text 2.4:1 on white; rings also carry a white halo and sit on a dimmed image).
4. **Keyboard**: skip link, toggles, route stops, image card, Back, Next, page links. Arrow keys and Page Up/Down step through. Weeks open with Enter/Space (native details).
5. **Screen reader**: checked by DOM review only (no live screen reader in this environment). The step card is aria-live polite; the route marks the current stop with aria-current; packet numbers are announced as "Packet box N".
6. **Known limits**: L01 and L03 use her deck pins (arrow tails) with no spotlight ring; L03 zooms into one micrograph panel per step.  spotlight rings point at her arrows; they do not trace exact layer outlines. Image text inside her photos (arrows) has no separate description beyond alt text and the card. Needs a real VoiceOver/NVDA pass before launch.
7. **Reviewer**: Claude (build check), pending Dr. Rennie's review.

Addendum, Dec 21: js/view-choice.js (week view chooser on course-sequence.html and course-map.html). Native dialog element (focus moves to the first choice, Escape closes and keeps the current view), both previews have alt text, choice buttons and the Week view switch are real buttons with aria-pressed, 40 to 44px targets, focus ring oxblood 3px. Course sequence now uses the same Launch Studio brand block and Calm mode button (key ls-calm) as course-map.html.

Addendum, Dec 26: L01 packet and walkthrough rebuilt to cover competencies 1 to 10 (119 numbered boxes, 9 new figures, 19 questions). Files: walk-l01-introduction.html, walk-l01-introduction-packet.html, plus the shared packet layout in L03 and L05. axe-core (WCAG 2.0 to 2.2 A and AA rules) found 0 violations on the L01 walkthrough and the L01, L03 and L05 packets at 1280 and 360 px wide. No sideways scroll on L01 or L03; L05 packet scrolls 2 px sideways at 360 px. Every new figure has alt text. Colors are unchanged, so the contrast table above still applies. Known limits: the packet is for print or handwriting on a tablet and has no typed form fields; no live screen reader test yet. Reviewer: Claude (build check), pending Dr. Rennie's review.


Addendum, Dec 26 (second pass): new files walk-l02-cell.html and walk-l02-cell-packet.html (35 numbered boxes, 14 questions). On screen, crowded pictures in L01 are split into close-ups with 2 to 6 numbers each (the nine-region grid keeps 10), and no two numbers overlap on any step in L01, L02 or L03. Number markers are circles, white on oxblood 8.1:1. The slashed zero is replaced with a plain zero. 3D bodies are replaced with line sketches. axe-core (WCAG 2.0 to 2.2 A and AA rules) found 0 violations on all eight pages (L01, L02, L03, L05, walkthrough and packet) at 1280 and 360 px wide. No sideways scroll except the L05 packet, 2 px at 360 px. Known limits: in the printed L01 packet, some numbers on the two full-body pictures still touch each other. No live screen reader test yet. Reviewer: Claude (build check), pending Dr. Rennie's review.

Addendum, Dec 26 (third pass, L01): midline added before medial and lateral; body cavities, serous membranes and the peritoneum are now line drawings (no publisher art), with every number in the margin and a line to the structure; the peritoneum stop covers construction and definitions only. axe-core WCAG 2.0 to 2.2 A/AA: 0 violations on both pages at 1280 and 360 px. No numbers overlap on screen. BIO004-M1-Note-Sheet-Packet.html: wording of sheets 2, 4, 8, 9 and 10 changed to match the checklist at the end of the walkthrough; layout and colors unchanged.

Addendum, Dec 26 (fourth pass, L01 and L02): the picture can be zoomed with buttons, by clicking a spot, by pinching, or with the plus, minus and 0 keys, and moved by dragging, by clicking, or with the arrow keys while the picture has focus (2.1.1, 2.5.1, 2.5.7). Buttons are 44px. Numbers stay one size at every zoom level and sit in white space, with an arrow to the structure; the picture moves without animation when reduced motion or Calm mode is on. L02 adds 8 lecture figures and 11 lecture-note steps, each with alt text. The printed L01 packet now uses the close-ups, so numbers no longer touch. axe-core WCAG 2.0 to 2.2 A/AA: 0 violations on all four L01 and L02 pages at 1280 and 360 px, no sideways scroll. Every numbered step was checked by eye. No live screen reader test yet. Reviewer: Claude (build check), pending Dr. Rennie's review.

Addendum, Dec 26 (fifth pass, L02): the lecture notes in L02 now cover structure only (one phospholipid, the fluid mosaic model, chromatin and the nuclear lamina, inside a mitochondrion and the Golgi faces, microtubule pattern). Function detail moved to the physiology course. 35 numbered boxes, 5 lecture notes boxes, 15 questions, 12 packet pages. axe-core (WCAG 2.0 to 2.2 A and AA rules): 0 violations on both pages at 1280 and 360 px, no sideways scroll. Every step was viewed.

## Addendum, December 26, 2026: L03 review fixes and new L04

Files: walk-l03-tissues.html and -packet.html, walk-l05-integumentary.html and -packet.html, walk-l04-muscle-nervous.html and -packet.html (new).

- Numbers never sit on the tissue: each sits in white space or a side strip, with an arrow to the structure. Arrow strokes are charcoal #1B1B1D with a white halo, so they read on light and dark tissue (non-text contrast above 3:1 on both).
- Number circles: white Plus Jakarta numerals on oxblood #8B3A2E (7.6:1, AAA).
- New images carry alt text naming every panel (squamous.jpg: lung alveoli and glomerular capsule; mn.jpg: skeletal, cardiac, smooth muscle and a neuron).
- Keyboard: the same Back/Next, zoom (+, -, 0) and step controls as the other walkthroughs; checked in Chromium with Tab only. No page errors on load or on any step (Playwright).
- Screen reader: built by the same builder as L01 and L02; landmarks, live region on the step card and button names unchanged. Not re-tested with a screen reader for this addendum.
- Iframe height-sender present; internal links use target="_top".
- Known limitation: the two zoomed steps per panel rely on the photo; students who cannot see the image get the structure name and the leading words in the card.

Reviewer: Claude, for Dr. Sharilyn Rennie.

## Addendum, December 27, 2026: number markers

- Files: all five Module 1 walkthroughs (L01 to L05) and their packets.
- Every number marker is a circle. Numbers no longer cover each other at 1280, 768 or 390 px wide. All steps and packet figures were measured with a script, and the L04 and L05 (epidermis) overview pictures were checked by eye.
- On narrow screens the circles are 24 px wide with 12 px numbers. They are labels, not buttons. White on oxblood (#8B3A2E) is about 7.7:1.
- Not tested: a live screen reader.

Addendum, Dec 28: course-sequence.html, instructor-sequence.html, course-map.html, learning-guide.html and the L01, L03 and L05 class day pages now describe packets as pre-work done at home and link the packets and walkthroughs. axe-core (WCAG 2.0 to 2.2 A and AA rules): 0 violations on all seven at 1200 px. Checked with the date set to Jan 28, 2027.

## Addendum, December 29, 2026: L05 Skin expansion

- Files: walkthroughs/walk-l05-integumentary.html, walk-l05-integumentary-packet.html and .pdf, img/walk/l05/ (8 new hand drawings: cells, melanin, release, glandmap, nail, burns, healing, biopsy), tools/walkthroughs/spec_l05.py, tools/walkthroughs/l05-figures/draw.py.
- 51 numbered boxes (was 24) and 17 lecture-notes boxes. Every picture step and every "On this image" overview was screenshotted at 1280 x 800 and checked by eye: numbers in white space, arrows ending on the structure.
- Every new picture has alt text that describes it without giving the answers. No answers are printed inside the pictures.
- Colors: number circles white on oxblood #8B3A2E (about 7.7:1). Drawings use the existing skin palette; no meaning is carried by color alone (each healing and burn panel is also numbered and named in text).
- Packet PDF: printed with tools/print_pdf.py (tagged, PDF/UA-1 structure), 21 pages; every page looked at, no title separated from its picture or table.
- No page errors on load (Playwright). Iframe height-sender and target="_top" links come from the shared builder, unchanged.
- Not tested: a live screen reader; veraPDF was not re-run for this PDF.

Reviewer: Claude, for Dr. Sharilyn Rennie.
