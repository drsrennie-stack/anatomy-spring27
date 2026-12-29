# Compliance notes: Learning Guide (Spring 2027), minimal restyle

1. Project: BIO 004 Human Anatomy, Spring 2027. File: learning-guide.html. Date: Dec 6, 2026.
2. WCAG 2.2 AA met. AAA met for body text, hints, labels and buttons (7:1 or more). Eyebrow labels are AA only (see 6).
3. Contrast (on #FAFAF9 page unless noted)
   | Pair | Ratio | Result |
   |---|---|---|
   | Navy #0B1530 text | 17.3:1 | AAA |
   | Hint gray #3F4D56 | 8.4:1 | AAA |
   | Maroon #8B3A2E (step numbers, NEW, timing) | 7.3:1 | AAA |
   | White on maroon button | 7.7:1 | AAA |
   | Terra-dark #A0522D eyebrows (12px bold caps) | 5.4:1 | AA |
   | Icons: white on navy 18.0, navy on gold 6.2, white on olive 6.3, white on lab blue 6.5, white on plum 10.0, gray on white 10.3 | | pass |
   | Gold circle #B8924A against page (non-text) | 2.8:1 | see 6 |
4. Keyboard: skip link, then course-map button, glance link, 4 path links (jump to steps), each step's numbered items then choices, pickers, Anytime columns. All reachable with Tab, visible 3px focus ring, no traps. Path links move focus target into view; smooth scroll is off under prefers-reduced-motion.
5. Screen reader: checked by DOM and accessibility tree in Chromium (not by a live reader). Landmarks: main, nav (study path), footer. Headings: h1, h2 per step and section, h3 per Anytime column. Icons are aria-hidden; each link's name is its text. External links say "opens in a new tab". Glance row is aria-live. A live NVDA or VoiceOver pass is still to do.
6. Known limits: the gold class-page circle is 2.8:1 against the page; it is decorative because the link is identified by its text and the navy icon (6.2:1). Eyebrow labels are AA, not AAA. Fonts load from Google Fonts; system fonts are the fallback.
7. Reviewer: Claude (automated checks), for review by Dr. Sharilyn Rennie.

## Module 1 topic pages (December 29, 2026)

- Files: week1-, cell-, tissues-, muscle-tissue-, nervous-tissue-, integumentary-concept-videos.html, built by tools/build_topic_videos.py.
- axe-core, WCAG 2.0 to 2.2 A and AA rules, at 1280 and 360 pixels: no violations. No sideways scrolling at 360 pixels.
- The Muscle and nervous walkthrough video has captions (walkthroughs/video/walk-l04-muscle-nervous.vtt), made by speech recognition and corrected for anatomy terms.
- Known limits: the Loom lectures were not loaded in this check. No screen reader test has been done yet.
