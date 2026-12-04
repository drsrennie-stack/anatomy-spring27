# BIO 004 Spring 2027: Canvas modules

`BIO004-Spring2027-Canvas-Modules.imscc` builds the Spring 2027 modules in Canvas in one import.

## What it creates (everything arrives UNPUBLISHED)

- **Start Here**: Welcome (home page embed), Course map, Learning Guide, Syllabus, How each week works, Exam dates, Office hours and contact
- **Week 1 to Week 18**: one page per class day (Monday TBL, Wednesday walkthrough, exam days), plus text headers for MLK Day and Presidents' Day
- **Spring break** (text header)
- **Study materials**: notes and note sheet packets, lab packets, study guides, videos

21 modules, 45 pages. No assignments, quizzes or grade items are created, so nothing touches the gradebook. No answer keys are linked.

## Import

1. Open the Spring 2027 BIO 004 course shell in Canvas.
2. **Settings** > **Import Course Content** (right side).
3. Content Type: **Canvas Course Export Package**.
4. Choose `BIO004-Spring2027-Canvas-Modules.imscc`.
5. Content: **All Content** (or "Select specific content" to pick modules).
6. Leave "Adjust events and due dates" unchecked. **Import**.
7. Open **Modules**, review, then publish module by module.

Importing twice makes duplicate pages, so delete the first import before importing a new version.

## Before students see it

- Fill in the `[TO CONFIRM]` items on **Office hours and contact** (office hours, rooms, times, CRN, contact).
- Turn on GitHub Pages for `anatomy-spring27` (Settings > Pages > deploy from main) so the embedded pages load.
- Push the new home page (`index.html` from the home page zip). Until then, the Welcome page shows the course map.
- The embeds use a fixed height because Canvas removes scripts from pages. Every embed also has an "Open in a new tab" button.

## Rebuild

`python3 canvas/build_canvas_package.py` from the repo root. Day pages are built from the data inside `course-map.html`, so a change to the course map flows into Canvas on the next build. Spring copies of Fall pages are used when this repo has the same file name; otherwise the link goes to the Fall site. `canvas/preview/index.html` shows every page outside Canvas.
