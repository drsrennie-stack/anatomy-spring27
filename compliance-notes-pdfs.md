# Compliance notes: note sheets, walkthrough packets and syllabus (web pages and PDFs)

Date: December 28, 2026. Reviewer: Claude (build check), pending Dr. Rennie's review.

## Files

- note-sheets-module-1.html to note-sheets-module-5.html, and BIO004-Unit1..5-Note-Sheet-Packet.pdf (root and packets/)
- walkthroughs/walk-l01 to walk-l05 packet pages, and the matching packet PDFs
- BIO004-Course-Map-Student.pdf (web version course-map.html) and BIO004-Instructor-Guide.pdf (web version instructor-sequence.html)
- syllabus.html and BIO004-Spring2027-Syllabus.pdf

The web page is the main version for students. The PDF is the print version.

## Target and result

| Check | Result |
|---|---|
| PDF/UA-1, checked with the veraPDF library 1.30.4 (tags, title, language, alt text present, list and table structure, bookmarks, fonts) | All 13 PDFs pass |
| WCAG 2.0 to 2.2 A and AA rules, axe-core, at 1280 and 360 px wide | 0 violations on the note sheet, packet and syllabus pages |
| Sideways scroll at 360 px | None on the note sheet and syllabus pages. The L05 packet page is 2 px wider than the screen |

Before this pass, the note sheet and packet PDFs had no tags at all, and the syllabus PDF had one picture without a description.

## Color contrast (note sheet pages, on white)

| Text | Ratio | Level |
|---|---|---|
| Charcoal #1B1B1D | 17.2:1 | AAA |
| Gray #4A4A4F | 8.8:1 | AAA |
| Dark oxblood #6F2D23 | 10.1:1 | AAA |

## Keyboard

The note sheet pages use plain links only: skip link, print link, contents list, key links. All show a 3 px focus outline.

## What an automated check cannot confirm

- No live screen reader test yet (NVDA, JAWS or VoiceOver).
- A checker confirms that alt text exists, not that it is the best description.
- The packet and note sheet blanks are for pen and paper. A student who cannot write or draw by hand needs another way to respond, set with the student or DSP.

## How to keep them accessible

Change the HTML and print again with tools/print_pdf.py. Editing or merging a finished PDF drops the tags.

## Addendum, December 28, 2026: Bone walkthrough (L06)

- Files: walkthroughs/walk-l06-bone.html, walk-l06-bone-packet.html and walk-l06-bone-packet.pdf (20 pages). Target: WCAG 2.2 AA.
- axe-core (WCAG 2.0 to 2.2 A and AA rules): 0 violations on both pages at 1280 and 360 px, no sideways scroll.
- Packet PDF: tagged, passes veraPDF PDF/UA-1.
- Every photo and drawing (26) has alt text that describes what is shown without giving the answer to a numbered box.
- Number circles: white on oxblood #8B3A2E, 7.6:1. Drawings use color plus line and shape, so they still read in grayscale print.
- Keyboard and reader behavior come from the same builder as L01 to L05 and were not changed. Not tested: a live screen reader.
- Reviewer: Claude, for Dr. Sharilyn Rennie.
