# Compliance notes: Spring 2027 Launch Studio restyle

1. **Project:** BIO 004 Human Anatomy, Spring 2027, all student-facing web pages restyled in the MedMasters Launch Studio brand. **Files:** 170 HTML/CSS/JS/builder files in the anatomy-spring27 repo (home, course map, Learning Guide, syllabus, lab packet pages, structure lists, note sheet packets, notes, worksheets, walkthrough pages, slides, concept video pages, exam simulator, study guide, shared skins bio004-minimal.css and s27-student.css), the Canvas syllabus pages, Canvas import package and previews, the Canvas covers for sections 10378 and 10379, and the six neuro walkthrough pages. **Not touched:** lecture and lab-round video studio pages (restyled in their own thread), chalkcast pages (separate product), print packets (stay low-ink black and gray). **Date:** Dec 14, 2026.

2. **WCAG:** 2.2 AA met for all text. AAA (7:1) met for body text, headings and oxblood accents on white. The palette swap kept every structure, label, landmark, heading order, form label, aria attribute, skip link, iframe height script and `target="_top"` link exactly as it was; only colors, fonts and italics changed.

3. **Color contrast** (on white #FFFFFF; off-white #FAFAF9 within 0.3 of these)

   | Pair | Ratio | Result |
   |---|---|---|
   | Charcoal #1B1B1D text | 17.2:1 | AAA |
   | Oxblood #8B3A2E text, eyebrows, big numbers, serif accents | 7.7:1 | AAA |
   | Dark oxblood #6F2D23 (hover) | 10.1:1 | AAA |
   | Gray #4A4A4F secondary text | 8.8:1 | AAA |
   | Gray #5C5C61 hints | 6.7:1 | AA |
   | Terra #AD4D3F accents (was #C2734D at 3.6:1) | 5.4:1 | AA |
   | White on oxblood buttons | 7.7:1 | AAA |
   | Gold #C9A14A on charcoal bands | 7.1:1 | AAA |
   | Champagne #D9BC82 on charcoal bands | 9.4:1 | AAA |
   | Light #F5F1E8 on charcoal | 15.3:1 | AAA |
   | Gold #C9A14A on white | 2.4:1 | decorative only (rules, dots, icons), see 6 |

   Automated check: every visible text node on all 163 repo pages was measured in Chromium against its rendered background. The only real failure found (white "Printable PDF" button text overridden to charcoal in the syllabus side nav) was fixed.

4. **Keyboard:** unchanged from each page's previous audit. Focus rings now use oxblood (7.7:1 against white). Buttons on the home page changed from round to square but keep their 48px minimum target and visible focus.

5. **Screen reader:** checked by DOM and accessibility tree in Chromium (not a live reader). Serif accent words are plain `span` elements inside the heading, so headings read as one phrase. `em` is now bold instead of italic, so emphasis is still visible. Decorative gold dots in the home page ticker are read as bullets; harmless but could be hidden later.

6. **Known limits and plan:**
   - Gold #C9A14A is 2.4:1 on white, so it is used only for thin rules, dots and icon fills, never for text on white. The automated check found gold text on white only in the home page ticker dots (decorative bullets); every other gold text sits on a charcoal band.
   - The cardiac conduction slides have a dark monitor panel (#080D14) with a few charcoal labels that were already unreadable before the restyle; to fix when that deck is revised.
   - The Course Map student PDF and Instructor Guide PDF were not rebuilt (no builder in the project); they keep small navy accents.
   - Fonts load from Google Fonts (Plus Jakarta Sans, Cormorant Garamond); system fonts are the fallback.
   - The Fall site (new-build-bio4-solano) pages that Spring links to still use the old skin there; bio004-minimal.css in this repo has the new rules for when that skin is copied over.

7. **Reviewer:** Claude (automated checks), for review by Dr. Sharilyn Rennie.

## Update, Dec 21, 2026: brand picks 1C 2B 3A 4A 5A

- **Body text** is Atkinson Hyperlegible (Braille Institute), which keeps I, l, 1 and O, 0 distinct. Headlines stay Plus Jakarta Sans 800; the one accent word is Outfit 200 in oxblood (7.7:1, used only at 30px and up).
- **Pages are white**; off-white #FAFAF9 was replaced with #FFFFFF.
- **Calm mode** (WCAG 2.2.2, 2.3.3 and cognitive-load support): a real `button` with `aria-pressed`, placed right after the skip link on every page, 40px tall, visible focus ring. On: all animation and transitions stop, autoplay video pauses, line height 1.9 with extra letter and word spacing, and items marked optional are hidden. The choice is stored in the student's own browser (localStorage key `ls-calm`), no account or tracking. Hidden from print.
- **Learning Guide** now shows the must-dos first (1 Prepare for class, with lecture, walkthrough and lab; 2 Help), and steps 3 to 5 sit behind one "More practice" button (`aria-expanded`, `aria-controls`). The course map's "Coming up" and weekly pattern sections are hidden in Calm mode.
