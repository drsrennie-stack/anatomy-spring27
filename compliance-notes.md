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

## Addendum, Nov 29, 2026: course home page (index.html, the main address)

- File: `index.html` (the course map moved to `course-map.html`), a cinematic, minimal landing page whose main button opens the Course Map (`course-map.html`), with the Learning Guide (`learning-guide.html`) and the all-practicals lab structure list PDF. White background; color comes from dark navy, maroon, terra cotta and brushed gold. No sage, no cream.
- WCAG 2.2 AA met; AAA reached for all body text and headings (7:1 or better).
- Landmarks and structure: skip link (first Tab stop, "Skip to main content"), header, main, footer; one h1, an h2 per scene, h3 per unit, weekday card and door. The unit road map is an ordered list; the current unit carries aria-current="step" plus a visible "You are here" text tag, so the glow is never the only cue (1.4.1).
- Color contrast on white (#FFFFFF): navy #0B1530 18.04:1 (AAA); maroon #8B3A2E 7.66:1 (AAA); white on maroon buttons 7.66:1 (AAA); maroon hover #6E2D24 10.18:1; gray #4A5A63 7.16:1 (AAA); terra-dark #A0522D 5.62:1 (AA, used only for 12px bold uppercase labels and large display text). Brushed gold #B8924A (2.90:1) and terra cotta #C2734D (3.59:1) are used only for decorative rings, rules and dots, never for text.
- Non-text content: the opening ring graphic and the cell sketch are SVGs with role="img" and a title that describes them. Icons inside links are aria-hidden; link text carries the meaning. The PDF link says "(PDF)" to screen readers.
- Motion (2.2.2, 2.3.3): the opening sequence plays once in about 3 seconds. The systems ticker and the ring rotation loop, so a "Pause motion" button (aria-pressed) stops them and shows all content at once. With prefers-reduced-motion: reduce, every animation and transition is off, the ticker becomes a static wrapped list, and all content is visible on load. Without JavaScript, nothing is hidden.
- Daily reminder (affirmation): a different encouraging line from a bank of 40 each time the page opens (never the same one twice in a row). "Show me another" is a real button; the quote is an aria-live polite region. "Stop showing reminders" is a labeled checkbox; the choice is saved in this browser (localStorage, no personal data, nothing sent anywhere), and a "Turn daily reminders back on" button appears in the footer. Focus moves to that button when reminders are turned off, and back to "Show me another" when turned on.
- Live status: "Next exam" with a day count is an aria-live polite region, computed from the published exam dates (preview any date with `?today=YYYY-MM-DD`).
- Keyboard flow (verified in Chromium with Playwright): skip link, Pause motion, Show me another, Stop showing reminders, Open the course map, Learning Guide, the three doors, then the footer. A focused element inside a not-yet-revealed scene is revealed at once, so focus never lands on something invisible (2.4.11). Visible 3px terra-dark focus ring.
- Target size: buttons and links 36px or taller (main actions 44 to 52px).
- Reflow: no horizontal scroll at 390px (scrollWidth 390); the road map turns into a vertical timeline below 900px.
- Iframe: height-sender before the closing body tag (id `bio004-home-sp27`, ResizeObserver, load and resize); internal links use target="_top". Scroll reveals use IntersectionObserver, which works inside an iframe.
- Screen reader testing: structure checked through the accessibility tree in Chromium. Not yet tested with NVDA or VoiceOver. Remediation: run a VoiceOver pass on the published page.
- Known limitation: the reminder opt-out is saved per browser, so a student who switches devices sees reminders again until they opt out there too.
- Reviewer: pending, Dr. Sharilyn Rennie.
- Update Nov 29, 2026 (her feedback): the rings are now solid color bands (navy, terra cotta, gold, maroon) around a round white nucleus. Ring labels: white on navy 18.04:1, navy on terra cotta 5.03:1, navy on gold 6.23:1, white on maroon 7.66:1 (all AA; the SVG title also carries the meaning). No pill shapes: the main button is a 150px circle ("Open the Learning Guide", white on maroon 7.66:1) with a gold outer ring; the course map is the second link. The Pause motion control is a 44px round icon button whose name ("Pause motion" or "Play motion") is in visually hidden text, with aria-pressed. The affirmation is larger, Plus Jakarta Sans light, navy (18.04:1). The Monday and Wednesday cards were removed because both sections meet on the same days and cover the same material.
- Update Nov 29, 2026 (her feedback "too long"): the home page is now a single entry screen (about 1040px tall at 1440px wide). The stats, systems strip, unit timeline, drawing scene and three doors were removed; that content lives in the Learning Guide. What remains: the daily reminder, the rings, the title, the round "Open the Learning Guide" button, the next exam line, and a nav landmark ("Course pages") of three round buttons in the right margin (Learning Guide, Course Map, Lab List PDF). Each round button is a 64px circle with a visible text label under it (target size well above 24px), an aria-hidden icon, and a 3px focus ring on the circle. Below 1100px the round buttons move into a centered row under the main button. The hero is now the main landmark; the skip link jumps to the course links. Keyboard order: skip link, pause, reminder controls, main button, course map link, the three round buttons.
