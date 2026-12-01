# Compliance notes: BIO 004 Spring 2027 Course Map

## 1. Project, files, date

- Project: BIO 004 Human Anatomy, Solano Community College, Spring 2027 (Monday and Wednesday) course setup
- Files covered: `index.html` (interactive course map, student facing), `BIO004-Course-Map-Student.pdf`, `BIO004-Instructor-Guide.pdf`, and the three CSV files (data only)
- Date: November 27, 2026

## 2. WCAG version and level by criterion (index.html)

Target: WCAG 2.2 AA floor, AAA where achievable.

| Criterion | Level reached | How |
|---|---|---|
| 1.1.1 Non-text content | A | No images. Icon-free buttons all carry text. |
| 1.3.1 Info and relationships | A | header, main, section, footer landmarks; one h1; h2 for sections and weeks; h3 for each day; lists for days, tags, competencies, materials; label for/id on every input. |
| 1.3.2 Meaningful sequence | A | DOM order matches visual order at every width. |
| 1.4.1 Use of color | A | "Next class", "Done", exam and quiz states all have a text tag, not only a border or fill. |
| 1.4.3 / 1.4.6 Contrast | AA everywhere, AAA for body text and headings | See section 3. The 12px terra-dark eyebrow and section labels reach AA (5.62:1), not AAA. |
| 1.4.4 Resize text | AA | Relative layout, no fixed heights. |
| 1.4.10 Reflow | AA | Single column at 390px with no horizontal scroll (scrollWidth 390 at a 390px viewport). |
| 1.4.11 Non-text contrast | AA | Inputs and buttons use a 1px navy border (18.04:1). The gold "next class" border (2.9:1) is decorative; the "Next class" text tag carries the meaning. |
| 1.4.12 Text spacing | AA | No clipped containers. |
| 2.1.1 Keyboard | A | Every control is a native button, link, input, select or checkbox. |
| 2.4.1 Bypass blocks | A | Skip link to the week by week schedule is the first focusable element. |
| 2.4.3 Focus order | A | Skip link, exam buttons, search, filter, checkbox, then day cards in date order. |
| 2.4.6 Headings and labels | AA | Descriptive headings and labels. |
| 2.4.7 / 2.4.11 Focus visible, not obscured | AA | 3px terra-dark outline, 3px offset. No sticky elements cover focus. |
| 2.5.8 Target size | AA | Main controls 44px tall; small buttons 36px; inline links have 4px padding and spacing. |
| 3.3.2 Labels or instructions | A | Search has a label and example text. |
| 4.1.2 Name, role, value | A | Exam buttons and done buttons use aria-pressed. Competency toggles use aria-expanded and aria-controls. Done buttons include the date in a visually hidden span. |
| 4.1.3 Status messages | AA | Filter and search results are announced through a role="status" aria-live region. "Coming up" is aria-live polite. |
| Motion | AAA (2.3.3) | prefers-reduced-motion turns off card lift and smooth scroll. |

## 3. Color contrast audit

PRIMARY palette only. No sage, no cream.

| Text / background | Ratio | Result |
|---|---|---|
| Navy #0B1530 on white #FFFFFF | 18.04:1 | AAA |
| Navy #0B1530 on off-white #FAFAF9 | 17.27:1 | AAA |
| Navy #0B1530 on navy-tint #ECEFF4 (done days) | 15.65:1 | AAA |
| White on navy #0B1530 (exam tags, pressed buttons) | 18.04:1 | AAA |
| Terra-dark #A0522D on white (h2, h3 at 19 to 24px semibold, links) | 5.62:1 | AAA for large text, AA for normal text |
| Terra-dark #A0522D on off-white (eyebrow, 12px) | 5.38:1 | AA |
| Terra-dark #A0522D on navy-tint (labels on done days) | 4.87:1 | AA |
| Gray #4A5A63 on white (notes, status text) | 7.16:1 | AAA |
| Gray #4A5A63 on navy-tint | 6.21:1 | AA (AAA large) |
| Brushed gold #B8924A | 2.90:1 on white | Used only as a border, never for text |
| Terra cotta #C2734D | 3.59:1 on white | Used only as the left rule in "How this course runs", never for text |

PDFs: navy text on white (18.04:1) and terra-dark headings (5.62:1).

## 4. Keyboard navigation flow (verified in Chromium with Playwright)

Tab 1 skip link, then the ten exam buttons in date order, the search box, the "Show" filter, the "Hide days I marked done" checkbox, "Show everything again" (only when a filter is on), then inside each day card: competency toggle, study material links, lab toggle, structure list link, "Mark this day done". Enter and Space work on every button. After marking a day done, focus returns to that day's button. No keyboard traps.

## 5. Screen reader testing

Not yet tested with a screen reader. Verified in code and in the browser: landmarks, heading outline (h1, h2, h3), list semantics, aria-pressed and aria-expanded values update on use, and the status region text changes after each search or filter ("7 days shown for Midterm Exam II."). Recommended check before posting: VoiceOver on Safari (Mac or iPhone) and NVDA on Firefox, reading the first two weeks and using the search.

## 6. Known limitations and plan

- Study material links point to the Fall 2026 new build PDFs on GitHub Pages. Those PDFs were not re-audited here. Some may still use the older design system (which includes cream). Plan: re-export them on the PRIMARY palette as each module is revised for Spring.
- PDFs are generated with WeasyPrint and are not tagged PDFs. For students who use a screen reader, point them to the web page, which carries the same content. Plan: produce tagged PDFs if the college requires them.
- "Done" marks are stored only in the student's browser (localStorage). If storage is blocked, the page still works but marks are not kept.
- Fonts load from Google Fonts. If blocked, the page falls back to system fonts with the same layout.

## 7. Reviewer

Prepared by Claude for Dr. Sharilyn Rennie. Pending her review.

## Addendum, November 27, 2026: redesign

`index.html` was rebuilt on the Fall 2026 "Your week, every week" layout in the PRIMARY palette: a navy-deep cover and pattern band, Monday and Wednesday pattern cards, and a lecture and lab chart with "Before class" and "In class" columns. The separate L01 walkthrough page was removed; walkthroughs now link to the existing Fall 2026 HTML slides and worksheets.

New contrast pairs:

| Text / background | Ratio | Result |
|---|---|---|
| White on navy-deep #060A18 | 19.73:1 | AAA |
| Brushed gold #B8924A on navy-deep (eyebrows, accent word, 54px heading) | 6.81:1 | AA normal, AAA large |
| Navy-deep on brushed gold (M and W tiles, brain dump chips) | 6.81:1 | AA normal, AAA large |
| White on terra-dark #A0522D (Wednesday card, lab header, quiz chip) | 5.62:1 | AA normal, AAA large |

- The chart is a real table with column groups and scoped headers. Under 860px each row becomes a stacked card and every cell shows its column name.
- Focus ring switches to gold inside dark bands.
- Reflow verified at 390px with no horizontal scroll. No console errors.
- Still not tested with a screen reader.

Palette note: navy tokens are the dark navy #0B1530 and #060A18 (per Dr. Rennie, Nov 27, 2026), replacing #1E3D4C, which read as teal.

## Addendum: minimalist restyle (November 27, 2026)

`index.html` restyled after Dr. Rennie's minimalist reference: centered hero, thin navy, terra-dark and gold rules over three pattern columns, no dark bands or filled cards, underlined inputs. Text pairs now used: navy #0B1530 on off-white (17.27:1, AAA), gray #4A5A63 on off-white (about 6.9:1, AA normal, AAA large), terra-dark on off-white (5.38:1, AA) for small uppercase labels, white on navy (18.04:1) for pressed buttons. Gold appears only as rules and underlines, never as text. Reflow at 390px verified, no console errors.
Buttons: white on dark maroon terra cotta #8B3A2E (7.66:1, AAA), hover #6E2D24 (10.18:1). Pressed state is navy with a gold underline, so state is shown by more than color alone (aria-pressed for screen readers).

## Addendum, Nov 27, 2026: this-week-only course map

- The page now shows only the current week (picked from today's date) and "Coming up". The full-semester chart, search, exam filters and "done" marks were removed, so the page no longer uses localStorage.
- Day-type circles: TBL (white on navy #0B1530, 17.9:1), Walkthrough "WT" (white on terra-dark #A0522D, 5.6:1), Exam (white on maroon #8B3A2E, 8.0:1), No class (gray #4A5A63 text in a dashed gray ring on off-white, 7.0:1). Circles are aria-hidden; every circle sits next to a written label ("Mon Jan 25: TBL 1"), so meaning never depends on color.
- Each day is an article with an h3; competency lists use buttons with aria-expanded and aria-controls. Skip link goes to #week. Verified at 390px with no horizontal scroll and no console errors.

## Addendum, Nov 27, 2026: Learning Guide (learning-guide.html)

- Same tokens and fonts as the course map. Text pairs: navy #0B1530 on off-white (17.9:1), gray #4A5A63 (7.0:1), terra-dark #A0522D labels (5.9:1), maroon #8B3A2E current-module marker and CTA (white on maroon 8.0:1).
- Landmarks: skip link to main, six sections each with an h2, footer columns with h2. External links say "(opens in a new tab)" to screen readers; same-domain links use target="_top".
- Module pickers are labeled groups; the current module has aria-current and a visible underline, not color alone.
- Verified at 1200px and 390px (no horizontal scroll, no console errors). Iframe height-sender id bio004-learning-guide-sp27.

## Addendum, Nov 28, 2026: Practical Exam lab packets

Files: lab-packets/practical-i.html to practical-v.html and BIO004-Practical-I-Lab-Packet.pdf to BIO004-Practical-V-Lab-Packet.pdf.

- Semantic landmarks: skip link, main, one h1, h2 per part, h3 per lab day, h4 per structure group. Chart tables keep scope="col" and scope="row" headers and aria-labelledby captions from the Fall packets.
- Text #0B1530 on #FAFAF9 (about 17:1) and on white; gray #4A5A63 on #FAFAF9 (about 6.8:1); terra-dark #A0522D labels on #FAFAF9 (about 5.6:1, AA; used only for small uppercase labels at 11.5px bold, which is below AAA).
- Maroon #8B3A2E button with white text (about 7.6:1), hover #6E2D24.
- Visible focus ring (3px maroon), reduced motion respected, no horizontal scroll at 390px.
- Iframe height-sender before the closing body tag; internal links use target="_top".
- PDFs: tagged PDF/UA-1, language en-US, document title shown.
- Known limitation: tick boxes are decorative (aria-hidden) on the web page, not checkboxes, so progress is not saved. Remediation: make them real checkboxes if she wants tracking.
- Reviewer: pending, Dr. Sharilyn Rennie.

## Addendum, Nov 28, 2026: print packets in the Fall paper layout

- Lab packets (lab-packets/) and the compact all-practicals structure list print in black and gray only: thin boxed structure groups, a checkbox for each structure, no filled backgrounds. The web pages keep the dark navy and maroon.
- Units 3 to 5 lecture notes packets (packets/) now use the Fall written notes by competency, with worked questions and a contents page with page numbers. Black and gray ink, DM Sans and light Plus Jakarta Sans.
- Known limitation: the merged lecture notes packets are not tagged PDFs, because the pages are printed by Chromium and joined. Each written notes page is also online as HTML, which is the accessible version. Remediation: tag the merged PDF if a student needs a screen-reader copy.

---

# Compliance notes: plain student pass (December 1, 2026)

## 1. Project, files, date

- Project: BIO 004 Spring 2027, plain student redesign (all company logos and labels removed; course named BIO 004 Human Anatomy throughout) of the student pages and a rebuilt Learning Guide as the one place for every study tool
- Files covered: `learning-guide.html` (rebuilt), `s27-student.css` (new shared layer), and 136 student pages that now load it: course map and home, walkthrough decks, concept video pages, lecture slide pages, pre-work worksheets, walkthrough pages, note sheet packets, structure lists, practical lab packets, lecture sheets
- Not changed: lecture note sheets and keys, the lecture desk, chalkcast pages, week-in-anatomy, and anything on the Fall 2026 site
- Date: December 1, 2026

## 2. WCAG version and level by criterion

Target: WCAG 2.2 AA floor, AAA where achievable.

| Criterion | Level reached | How |
|---|---|---|
| 1.3.1 Info and relationships | A | Course bar is a `nav` with an accessible name. Learning Guide: one h1, h2 per group, lists for every set of tools, unit pickers in labeled groups. |
| 1.4.1 Use of color | A | The current unit or practical in the Learning Guide pickers is marked with `aria-current` and screen reader text, not only the dark fill. |
| 1.4.3 / 1.4.6 Contrast | AAA for all new text | See section 3. |
| 1.4.10 Reflow | AA | Learning Guide, worksheets and lecture slides checked at 390px: single column, no sideways scroll. |
| 2.1.1 Keyboard | A | Every tool is a native link. No new custom controls. |
| 2.4.1 Bypass blocks | A | The course bar sits after each page's skip link, so the skip link is still the first focusable element. |
| 2.4.4 Link purpose | A | Each Learning Guide card has a name and one line on what it is for. Outside sites say "opens a new tab". |
| 2.4.7 Focus visible | AA | 3px maroon outline, 3px offset, on bar links and cards. |
| 2.5.8 Target size | AA | Cards are full-width blocks; picker buttons are 44 by 36px; bar links 32px tall. |
| 2.3.3 Animation | AAA | Card lift is turned off under prefers-reduced-motion. |

## 3. Color contrast audit (new text and backgrounds)

| Text | Background | Ratio | Result |
|---|---|---|---|
| Gray #44525A (descriptions, labels) | Off-white #FAFAF9 | 7.73:1 | AAA |
| Gray #44525A | White #FFFFFF | 8.1:1 | AAA |
| Navy #0B1530 | Off-white #FAFAF9 | 17.27:1 | AAA |
| Navy #0B1530 | White #FFFFFF | 18.04:1 | AAA |
| White | Navy #0B1530 (current picker) | 18.04:1 | AAA |
| Maroon #8B3A2E ("New" tag, focus ring) | White #FFFFFF | 7.66:1 | AAA |

## 4. Keyboard navigation flow verified

Skip link, course bar (course name, This week, All study tools), page content. On the Learning Guide: skip link, bar, glance links, This week cards, then each tool group in reading order, then the picker buttons row by row.

## 5. Screen reader testing

Checked in Chromium's accessibility tree: the bar reads as a navigation landmark named "Course"; each card reads as one link with its name and description; current pickers read "Unit 1, current". Not yet run through VoiceOver or NVDA by hand.

## 5b. Automated scan

axe-core 4 (WCAG 2.0, 2.1 and 2.2 A and AA rules) run on all 139 changed pages after the fixes below: 0 violations.
Fixed during this pass: 20 answer blanks given role="note" so their labels are valid; button and Digital Atlas labels now match their visible text; faded eyebrow, caption and "coming soon" text darkened to pass contrast; monitor unit labels on the cardiac conduction slides made readable on the dark display.

## 6. Known limitations and remediation plan

- An automated scan finds about a third to half of real problems. A hand test with VoiceOver or NVDA on the Learning Guide, one worksheet and one slide deck is still needed.
- Several PDFs are not tagged for screen readers (the unit lecture notes packets and the lecture sheet PDFs; the lab packets are tagged). Students using a screen reader should be pointed to the matching web page, which carries the same content.
- The drawing canvases on the slide pages are visual by nature. The written prompts beside them are readable, and students can draw on paper instead.
- Videos are Loom embeds. Check that captions are turned on and corrected for each one.
- Images missing from the repo on 13 pages (Module 5 walkthrough decks, `slides-blood.html`, `slides-muscular-system.html`, `slides-cardiac-conduction.html`). These were missing before this pass and are not on the Fall site either. Upload the image folders to fix.
- Many tool pages the Learning Guide links to live on the Fall site and still carry their own older header until they are copied over for Spring.
- Pages still labeled Fall 2026 keep that label on purpose until the Fall term ends.

## 7. Reviewer

Built and checked by Claude for Dr. Sharilyn Rennie. Needs her review before posting.

---

# Compliance notes: Unit 1 Study Guide (December 1, 2026)

- Files: `study-guide-unit-1.html`, `study-guide-unit-1.pdf`, `tools/build_study_guide.py`, `tools/study-guide.css`
- Automated scan: axe-core 4, WCAG 2.0 to 2.2 A and AA rules, 0 violations on the web page.
- Structure: one h1, h2 for each part, h3 for each step, h4 for each competency and question set. The checklist is a table with row headers and a caption; every checkbox has its own label. Charts are tables with column and row headers and a caption; empty cells read "Fill in". Blanks in fill-in questions read "blank".
- Contrast: same palette as the rest of the site, all text AAA (see the section above).
- Keyboard: skip link, course bar, buttons, the competency checkboxes in order, part links. No custom controls.
- Checkbox state is saved in the browser only (localStorage, wrapped so it fails quietly).
- PDF: the study guide pages are printed from the web page with Chrome; the note sheets are inserted from the Unit 1 note sheet packet. After merging, the PDF is not reliably tagged, so screen reader users should use the web page, which has the same content except the drawing boxes.

## Addendum: compact study guide and the answer key (December 1, 2026)

- The study guide PDF is now one continuous Chrome print of the web page (43 pages), tagged, with the drawing box under each competency. It no longer merges in the note sheet packet.
- New: `study-guide-unit-1-answers.html` and `.pdf`. Each drawing checklist is a fieldset with a legend ("If you drew Prompt A"), every checkbox has its own label, and the running count ("3 of 7 checked") is in an aria-live region. Completed charts are tables with row and column headers and a caption.
- axe-core scan of both pages: 0 violations.

## Addendum: Spring notes copies (December 1, 2026)

- `m1-cavities-notes.html`, `m1-tissues-notes.html`, `m1-integumentary-notes.html`, `m2-bone-notes.html`: new sections use the page's own structure (h2 and h3 headings, tables with captions, column and row headers, lists). New sidebar links added for the new sections.
- axe-core scan of all four: 0 violations. Phone width (390px): no sideways scrolling after a grid fix in `s27-student.css`.
- `packets/BIO004-Unit1-Lecture-Notes-Packet.pdf`: the four rebuilt sections are Chrome prints of the web pages in a compact two-column layout; they are not tagged as thoroughly as the WeasyPrint sections. The web pages carry the same content.
